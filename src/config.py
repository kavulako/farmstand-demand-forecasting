from pathlib import Path

"""Project configuration constants for farmstand-forecast."""

# Project root and directories
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
ARTIFACTS_DIR = ROOT_DIR / "artifacts"
MODELS_DIR = ARTIFACTS_DIR / "models"
FORECASTS_DIR = ARTIFACTS_DIR / "forecasts"
MODEL_PATH = MODELS_DIR / "farmstand_xgb.pkl"
FORECAST_PATH = FORECASTS_DIR / "latest_forecast.json"

# Raw file paths
ATTENDANCE_PATH = RAW_DATA_DIR / "attendance.csv"
CALENDAR_PATH = RAW_DATA_DIR / "events.csv"
MARKETING_PATH = RAW_DATA_DIR / "marketing.csv"

# Staffing thresholds
STAFFING_THRESHOLDS = {
    "low_demand": 30,
    "medium_demand": 70,
    "high_demand": 120,
}

VOLUNTEER_MAP = {
    "low_demand": {"volunteers": 2, "leads": 1},
    "medium_demand": {"volunteers": 4, "leads": 1},
    "high_demand": {"volunteers": 6, "leads": 2},
}

SPEND_PER_STUDENT = 12.50
SUPPLY_BUFFER = 1.2
AVERAGE_SPEND_PER_STUDENT = SPEND_PER_STUDENT

# XGBoost training parameters
XGBOOST_PARAMS = {
    "objective": "reg:squarederror",
    "eval_metric": "rmse",
    "learning_rate": 0.05,
    "max_depth": 6,
    "subsample": 0.8,
    "colsample_bytree": 0.8,
    "n_estimators": 500,
    "random_state": 42,
}
