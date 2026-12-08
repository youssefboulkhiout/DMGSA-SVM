"""Binary PSO (Kennedy & Eberhart 1997) with linearly decreasing inertia."""
from __future__ import annotations

import numpy as np

from .base import BinaryOptimizer
from .transfer import binarize


class BinaryPSO(BinaryOptimizer):
    name = "PSO"

    def setup(self, X, fit):
        self.V = np.zeros_like(X)
        self.pbest, self.pbest_f = X.copy(), fit.copy()

    def _step(self, X, fit, t):
        p = self.params
        w = p.get("pso_w_max", 0.9) - (p.get("pso_w_max", 0.9) - p.get("pso_w_min", 0.4)) * t / self.max_iter
        c1, c2, vmax = p.get("pso_c1", 2.0), p.get("pso_c2", 2.0), p.get("vmax", 6.0)
        r1, r2 = self.rng.random(X.shape), self.rng.random(X.shape)
        self.V = np.clip(w * self.V + c1 * r1 * (self.pbest - X) + c2 * r2 * (self.best_x - X), -vmax, vmax)
        Xn = self._repair(binarize(self.V, X, self.rng, p.get("transfer", "sigmoid")))
        fn = self._evaluate(Xn)
        improved = fn > self.pbest_f
        self.pbest[improved], self.pbest_f[improved] = Xn[improved], fn[improved]
        return Xn, fn
