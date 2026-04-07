import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.pipeline.merge import build_base_table
from src.models.trainer import train_models
from src.config import MODEL_PATH
from src.forecast.service import get_latest_feature_row, predict_next_week


def main():
    base_df = build_base_table()
    results = train_models(base_df)

    print("Baseline metrics:", results["baseline"]["metrics"])
    print("XGBoost metrics:", results["xgboost"]["metrics"])

    model = results["xgboost"]["model"]
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    model.save(MODEL_PATH)

    feature_df = results["feature_df"]
    latest_row = get_latest_feature_row(feature_df)
    forecast = predict_next_week(latest_row)

    print("Next-week forecast:", forecast)


if __name__ == "__main__":
    main()
