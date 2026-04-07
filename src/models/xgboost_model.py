import pickle
import pandas as pd
from xgboost import XGBRegressor

from src.config import XGBOOST_PARAMS
from src.features.engineer import FEATURE_COLS


class FarmStandXGB:
    def __init__(self):
        self.model = XGBRegressor(**XGBOOST_PARAMS)
        self.feature_cols = FEATURE_COLS

    def fit(self, df: pd.DataFrame):
        X = df[self.feature_cols]
        y = df["attendance"]
        self.model.fit(X, y)
        return self

    def predict(self, df: pd.DataFrame):
        return self.model.predict(df[self.feature_cols])

    def save(self, path):
        with open(path, "wb") as f:
            pickle.dump(self, f)

    @classmethod
    def load(cls, path):
        with open(path, "rb") as f:
            return pickle.load(f)
