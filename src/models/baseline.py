import numpy as np
import pandas as pd


class RollingMeanBaseline:
    def __init__(self, window: int = 4):
        self.window = window
        self.history = []

    def fit(self, y: pd.Series):
        self.history = list(y.iloc[-self.window:])
        return self

    def predict(self, n: int):
        preds = []
        history = self.history.copy()
        for _ in range(n):
            pred = float(np.mean(history[-self.window:]))
            preds.append(pred)
            history.append(pred)
        return preds
