import json
import pandas as pd
from src.config import FORECAST_PATH, MODEL_PATH
from src.models.xgboost_model import FarmStandXGB
from src.features.engineer import FEATURE_COLS


def predict_next_week(latest_feature_row: pd.DataFrame) -> dict:
    model = FarmStandXGB.load(MODEL_PATH)
    pred = float(model.predict(latest_feature_row)[0])

    lower_ci = max(0, round(pred - 30))
    upper_ci = round(pred + 30)

    result = {
        "predicted": round(pred),
        "lower_ci": lower_ci,
        "upper_ci": upper_ci,
    }

    FORECAST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(FORECAST_PATH, "w") as f:
        json.dump(result, f, indent=2)

    return result


def get_latest_feature_row(feature_df: pd.DataFrame) -> pd.DataFrame:
    latest = feature_df.iloc[[-1]].copy()
    return latest[FEATURE_COLS]
