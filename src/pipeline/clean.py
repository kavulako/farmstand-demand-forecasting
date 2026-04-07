import pandas as pd


def validate_attendance(df: pd.DataFrame) -> pd.DataFrame:
    df = df.dropna(subset=["week_start_date", "attendance"]).copy()
    df = df[df["attendance"].between(0, 600)]
    return df.sort_values("week_start_date").reset_index(drop=True)


def fill_missing_flags(df: pd.DataFrame) -> pd.DataFrame:
    flag_cols = ["is_exam_week", "is_break_week", "is_holiday", "had_promo"]
    for col in flag_cols:
        if col in df.columns:
            df[col] = df[col].fillna(0).astype(int)

    if "marketing_reach" in df.columns:
        df["marketing_reach"] = df["marketing_reach"].fillna(0)

    return df
