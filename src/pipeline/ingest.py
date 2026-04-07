import pandas as pd

from src.config import ATTENDANCE_PATH, CALENDAR_PATH, MARKETING_PATH


def load_attendance() -> pd.DataFrame:
    df = pd.read_csv(ATTENDANCE_PATH, parse_dates=["date"])
    df = df.rename(columns={"date": "week_start_date"})
    return df


def load_calendar() -> pd.DataFrame:
    df = pd.read_csv(CALENDAR_PATH, parse_dates=["date"])
    df = df.rename(columns={"date": "week_start_date"})
    df["is_exam_week"] = df["event_type"].str.contains("midterm|final", case=False, na=False).astype(int)
    df["is_break_week"] = df["event_type"].str.contains("break", case=False, na=False).astype(int)
    df["is_holiday"] = df["event_type"].str.contains("holiday", case=False, na=False).astype(int)
    return df.groupby("week_start_date")[["is_exam_week", "is_break_week", "is_holiday"]].max().reset_index()


def load_marketing() -> pd.DataFrame:
    df = pd.read_csv(MARKETING_PATH, parse_dates=["date"])
    df = df.rename(columns={"date": "week_start_date"})
    out = df.groupby("week_start_date").agg(
        marketing_reach=("reach_estimate", "sum")
    ).reset_index()
    out["had_promo"] = 1
    return out
