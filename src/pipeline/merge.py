import pandas as pd

from src.pipeline.clean import fill_missing_flags, validate_attendance
from src.pipeline.ingest import load_attendance, load_calendar, load_marketing
from src.pipeline.weather import merge_weather


def build_base_table() -> pd.DataFrame:
    attendance = validate_attendance(load_attendance())
    calendar = load_calendar()
    marketing = load_marketing()

    df = attendance.merge(calendar, on="week_start_date", how="left")
    df = df.merge(marketing, on="week_start_date", how="left")
    df = merge_weather(df)
    df = fill_missing_flags(df)

    df["week_of_year"] = df["week_start_date"].dt.isocalendar().week.astype(int)
    df["month"] = df["week_start_date"].dt.month

    return df.sort_values("week_start_date").reset_index(drop=True)
