"""Binary Grey Wolf Optimizer (Mirjalili 2014; binary form of Emary et al. 2016, approach 2)."""
from __future__ import annotations

import numpy as np

from .base import BinaryOptimizer
from .transfer import sigmoid


class BinaryGWO(BinaryOptimizer):
    name = "GWO"

    def setup(self, X, fit):
        self.leaders = self._top3(X, fit)

    @staticmethod
    def _top3(X, fit):
        order = np.argsort(-fit)[:3]
        return [(X[i].copy(), fit[i]) for i in order]

    def _step(self, X, fit, t):
        a = 2.0 - 2.0 * (t - 1) / self.max_iter          # decreases linearly 2 -> 0
        moves = []
        for leader, _ in self.leaders:                   # alpha, beta, delta
            A = 2 * a * self.rng.random(X.shape) - a
            C = 2 * self.rng.random(X.shape)
            moves.append(leader[None, :] - A * np.abs(C * leader[None, :] - X))
        Xc = sum(moves) / 3.0
        Xn = (self.rng.random(X.shape) < sigmoid(10 * (Xc - 0.5))).astype(np.float64)
        self._repair(Xn)
        fn = self._evaluate(Xn)
        pool_X = np.vstack([np.array([l for l, _ in self.leaders]), Xn])
        pool_f = np.concatenate([[f for _, f in self.leaders], fn])
        self.leaders = self._top3(pool_X, pool_f)
        return Xn, fn
