import datetime

import pandas as pd
import requests


DEFAULT_LATITUDE = 42.9999
DEFAULT_LONGITUDE = -78.7875
DEFAULT_TIMEZONE = "UTC"
DEFAULT_WEATHER_FIELDS = [
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
]


def _build_weather_url(latitude: float, longitude: float) -> str:
    return "https://archive-api.open-meteo.com/v1/era5"


def fetch_historical_weather(start_date: str, end_date: str, latitude: float = DEFAULT_LATITUDE, longitude: float = DEFAULT_LONGITUDE, timezone: str = DEFAULT_TIMEZONE) -> pd.DataFrame:
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": ",".join(DEFAULT_WEATHER_FIELDS),
        "timezone": timezone,
    }

    response = requests.get(_build_weather_url(latitude, longitude), params=params, timeout=30)
    response.raise_for_status()

    payload = response.json()
    daily = payload.get("daily", {})
    df = pd.DataFrame(daily)
    if df.empty:
        return df

    df["date"] = pd.to_datetime(df["time"])
    df["week_start_date"] = df["date"] - pd.to_timedelta(df["date"].dt.weekday, unit="D")
    return df[["week_start_date"] + DEFAULT_WEATHER_FIELDS]


def load_weekly_weather(week_start_dates: pd.Series) -> pd.DataFrame:
    if week_start_dates.empty:
        return pd.DataFrame(columns=["week_start_date", "avg_temp_max", "avg_temp_min", "total_precipitation"])

    week_start_dates = pd.to_datetime(week_start_dates).dt.normalize()
    start_date = week_start_dates.min().strftime("%Y-%m-%d")
    end_date = (week_start_dates.max() + datetime.timedelta(days=6)).strftime("%Y-%m-%d")

    daily_weather = fetch_historical_weather(start_date, end_date)
    if daily_weather.empty:
        return pd.DataFrame(
            columns=["week_start_date", "avg_temp_max", "avg_temp_min", "total_precipitation"]
        )

    weekly = (
        daily_weather.groupby("week_start_date")[DEFAULT_WEATHER_FIELDS]
        .agg(
            avg_temp_max=("temperature_2m_max", "mean"),
            avg_temp_min=("temperature_2m_min", "mean"),
            total_precipitation=("precipitation_sum", "sum"),
        )
        .reset_index()
    )
    return weekly


def merge_weather(df: pd.DataFrame) -> pd.DataFrame:
    weather_df = load_weekly_weather(df["week_start_date"])
    merged = df.merge(weather_df, on="week_start_date", how="left")
    return merged
