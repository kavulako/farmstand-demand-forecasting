import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

from src.models.baseline import RollingMeanBaseline
from src.models.xgboost_model import FarmStandXGB
from src.features.engineer import build_features


def mape(actual, predicted):
    actual = np.array(actual)
    predicted = np.array(predicted)
    mask = actual != 0
    return float(np.mean(np.abs((actual[mask] - predicted[mask]) / actual[mask])) * 100)


def evaluate(actual, predicted):
    return {
        "MAE": round(mean_absolute_error(actual, predicted), 2),
        "RMSE": round(np.sqrt(mean_squared_error(actual, predicted)), 2),
        "MAPE": round(mape(actual, predicted), 2),
    }


def train_models(base_df):
    feat_df = build_features(base_df)

    train_df = feat_df.iloc[:-4]
    test_df = feat_df.iloc[-4:]
    actual = test_df["attendance"].values

    baseline = RollingMeanBaseline(window=4).fit(train_df["attendance"])
    baseline_preds = baseline.predict(len(test_df))

    xgb = FarmStandXGB().fit(train_df)
    xgb_preds = xgb.predict(test_df)

    return {
        "feature_df": feat_df,
        "baseline": {
            "model": baseline,
            "metrics": evaluate(actual, baseline_preds),
            "preds": baseline_preds,
        },
        "xgboost": {
            "model": xgb,
            "metrics": evaluate(actual, xgb_preds),
            "preds": xgb_preds.tolist(),
        },
    }
