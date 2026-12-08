"""Uniform preprocessing.

1. symbolic attributes are label-encoded,
2. non-finite and missing values become 0,
3. every attribute is standardised to zero mean / unit variance,
4. labels are binary (normal vs attack) -- done by the loaders,
5. a stratified subset is drawn without replacement.

All statistics are fitted on the training partition only.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


class Preprocessor(BaseEstimator, TransformerMixin):
    def __init__(self, categorical: list[str] | None = None):
        self.categorical = categorical

    def fit(self, X: pd.DataFrame, y: np.ndarray | None = None) -> "Preprocessor":
        cats = list(self.categorical or [])
        self.columns_ = list(X.columns)
        # label encoding: category -> integer code, codes ordered alphabetically
        self.encoders_ = {c: {v: i for i, v in enumerate(sorted(X[c].astype(str).unique()))} for c in cats}
        self.scaler_ = StandardScaler().fit(self._encode(X))
        return self

    def _encode(self, X: pd.DataFrame) -> np.ndarray:
        X = X[self.columns_].copy()
        for c, mapping in self.encoders_.items():
            # categories never seen in training get -1
            X[c] = X[c].astype(str).map(mapping).fillna(-1)
        arr = X.apply(pd.to_numeric, errors="coerce").to_numpy(dtype=np.float64, copy=True)
        arr[~np.isfinite(arr)] = 0.0
        return arr

    def transform(self, X: pd.DataFrame) -> np.ndarray:
        out = self.scaler_.transform(self._encode(X))
        out[~np.isfinite(out)] = 0.0
        return out


def stratified_subsample(X, y: np.ndarray, n: int | None, seed: int):
    """Stratified subset of size ``n`` drawn without replacement (all rows if n is None or too big)."""
    if n is None or n >= len(y):
        return X, y
    idx = np.arange(len(y))
    keep, _ = train_test_split(idx, train_size=n, stratify=y, random_state=seed)
    keep = np.sort(keep)
    Xs = X.iloc[keep].reset_index(drop=True) if isinstance(X, pd.DataFrame) else X[keep]
    return Xs, y[keep]
