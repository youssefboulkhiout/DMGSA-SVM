"""Binary Bat Algorithm (Mirjalili, Mirjalili & Yang 2014).

Frequency-tuned velocities are mapped with the V-shaped arctan transfer function;
loudness A and pulse rate r follow Yang's annealing schedule.
"""
from __future__ import annotations

import numpy as np

from .base import BinaryOptimizer
from .transfer import v_arctan


class BinaryBat(BinaryOptimizer):
    name = "BBA"

    def setup(self, X, fit):
        p = self.params
        self.V = np.zeros_like(X)
        self.A = np.full(len(X), p.get("bba_loudness", 0.9))
        self.r0 = p.get("bba_pulse_rate", 0.5)
        self.r = np.zeros(len(X))

    def _step(self, X, fit, t):
        p = self.params
        qmin, qmax = p.get("bba_qmin", 0.0), p.get("bba_qmax", 2.0)
        N, D = X.shape
        Q = qmin + (qmax - qmin) * self.rng.random((N, 1))
        self.V = self.V + (X - self.best_x[None, :]) * Q
        flip = self.rng.random(X.shape) < v_arctan(self.V)
        Xn = np.where(flip, 1.0 - X, X)
        local = self.rng.random(N) > self.r            # local random walk around the best bat
        if local.any():
            walk = self.rng.random((int(local.sum()), D)) < 1.0 / D
            Xn[local] = np.where(walk, 1.0 - self.best_x[None, :], self.best_x[None, :])
        self._repair(Xn)
        fn = self._evaluate(Xn)
        accept = (fn >= fit) & (self.rng.random(N) < self.A)
        X, fit = X.copy(), fit.copy()
        X[accept], fit[accept] = Xn[accept], fn[accept]
        self.A[accept] *= p.get("bba_alpha", 0.9)
        self.r[accept] = self.r0 * (1 - np.exp(-p.get("bba_gamma", 0.9) * t))
        # the global best also sees rejected candidates
        b = int(np.argmax(fn))
        if fn[b] > self.best_f:
            self.best_x, self.best_f = Xn[b].copy(), float(fn[b])
        return X, fit
