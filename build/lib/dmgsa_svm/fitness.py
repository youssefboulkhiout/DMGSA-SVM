"""Wrapper fitness:  f(s) = w_acc * Acc(s) + (1 - w_acc) * (1 - |s| / D).

Acc(s) is the mean stratified-CV accuracy of an SVM trained on the training folds
restricted to the columns selected by the binary mask s. Fold splits are fixed for
the whole search, so every agent is scored on the same folds, and results are cached
by mask, so revisited subsets cost nothing.
"""
from __future__ import annotations

import numpy as np
from joblib import Parallel, delayed
from sklearn.model_selection import StratifiedKFold
from sklearn.svm import SVC


def _cv_accuracy(X: np.ndarray, y: np.ndarray, cols: np.ndarray, splits, svm_params: dict) -> float:
    Xs = X[:, cols]
    accs = []
    for tr, va in splits:
        clf = SVC(**svm_params).fit(Xs[tr], y[tr])
        accs.append(float((clf.predict(Xs[va]) == y[va]).mean()))
    return float(np.mean(accs))


class WrapperFitness:
    def __init__(self, X: np.ndarray, y: np.ndarray, svm_params: dict, w_acc: float = 0.95,
                 folds: int = 3, seed: int = 0, n_jobs: int = 1):
        self.X = np.ascontiguousarray(X, dtype=np.float64)
        self.y = np.asarray(y)
        self.D = X.shape[1]
        self.svm_params = svm_params
        self.w_acc = w_acc
        self.n_jobs = n_jobs
        self.splits = list(StratifiedKFold(folds, shuffle=True, random_state=seed).split(self.X, self.y))
        self.cache: dict[bytes, tuple[float, float]] = {}
        self.n_evals = 0  # distinct SVM evaluations actually run

    def combine(self, acc: float, n_selected: int) -> float:
        return self.w_acc * acc + (1.0 - self.w_acc) * (1.0 - n_selected / self.D)

    def __call__(self, population: np.ndarray) -> np.ndarray:
        """Score a (N, D) binary population; returns an (N,) fitness array."""
        pop = np.asarray(population, dtype=bool)
        keys = [row.tobytes() for row in pop]
        todo = {k: row for k, row in zip(keys, pop) if k not in self.cache and row.any()}
        if todo:
            items = list(todo.items())
            if self.n_jobs == 1 or len(items) == 1:
                accs = [_cv_accuracy(self.X, self.y, np.flatnonzero(r), self.splits, self.svm_params)
                        for _, r in items]
            else:
                accs = Parallel(n_jobs=self.n_jobs)(
                    delayed(_cv_accuracy)(self.X, self.y, np.flatnonzero(r), self.splits, self.svm_params)
                    for _, r in items)
            for (k, r), acc in zip(items, accs):
                self.cache[k] = (self.combine(acc, int(r.sum())), acc)
            self.n_evals += len(items)
        return np.array([self.cache[k][0] if row.any() else 0.0 for k, row in zip(keys, pop)])

    def accuracy(self, mask: np.ndarray) -> float:
        mask = np.asarray(mask, dtype=bool)
        self(mask[None, :])
        return self.cache[mask.tobytes()][1] if mask.any() else 0.0
