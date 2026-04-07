import pandas as pd


FEATURE_COLS = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_4w_avg",
    "rolling_4w_std",
    "is_exam_week",
    "is_break_week",
    "is_holiday",
    "had_promo",
    "marketing_reach",
    "week_of_year",
    "month",
]


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy().sort_values("week_start_date").reset_index(drop=True)

    out["lag_1"] = out["attendance"].shift(1)
    out["lag_2"] = out["attendance"].shift(2)
    out["lag_4"] = out["attendance"].shift(4)
    out["rolling_4w_avg"] = out["attendance"].shift(1).rolling(4).mean()
    out["rolling_4w_std"] = out["attendance"].shift(1).rolling(4).std()

    out = out.dropna().reset_index(drop=True)
    return out
