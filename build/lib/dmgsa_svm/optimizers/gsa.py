"""Binary Gravitational Search Algorithm (Rashedi et al. 2009, 2010).

Implementation notes:

* The force on agent i points from i to j, so the difference (x_j - x_i) is used.
* The wrapper *maximises* the fitness, so best = max fitness and worst = min fitness
  in the mass computation.
* The passive mass M_i cancels between the force and the acceleration, so the
  acceleration is computed directly (this also avoids 0/0 for the worst agent,
  whose mass is 0).
"""
from __future__ import annotations

import numpy as np

from .base import BinaryOptimizer
from .transfer import binarize


class BinaryGSA(BinaryOptimizer):
    name = "GSA"

    def setup(self, X, fit):
        self.V = np.zeros_like(X)

    def _masses(self, fit: np.ndarray) -> np.ndarray:
        best, worst = fit.max(), fit.min()
        m = np.ones_like(fit) if best - worst < 1e-12 else (fit - worst) / (best - worst)  # normalised mass
        return m / m.sum()                                                              

    def _step(self, X, fit, t):
        p = self.params
        G0, alpha, vmax = p.get("G0", 100.0), p.get("alpha", 20.0), p.get("vmax", 6.0)
        eps = 1e-12
        N = len(X)
        M = self._masses(fit)
        G = G0 * np.exp(-alpha * (t - 1) / self.max_iter)                                   # G(t) = G0 exp(-alpha t / T)
        if p.get("kbest", False):  # Rashedi's elitist variant: Kbest shrinks linearly from N to 1
            k = max(1, int(round(N - (N - 1) * (t - 1) / max(1, self.max_iter - 1))))
            attractors = np.argsort(-fit)[:k]
        else:                      # every other agent attracts
            attractors = np.arange(N)
        diff = X[None, attractors, :] - X[:, None, :]                 # (N, K, D): x_j - x_i
        R = np.sqrt((diff ** 2).sum(axis=2))                          # Euclidean distance R_ij
        coef = G * M[attractors][None, :] / (R + eps)                 # G * M_j / (R_ij + eps)
        coef[attractors[None, :] == np.arange(N)[:, None]] = 0.0      # j != i
        rand_j = self.rng.random(coef.shape)                          # random weights
        A = np.einsum("ik,ikd->id", rand_j * coef, diff)              # acceleration
        self.V = np.clip(self.rng.random(X.shape) * self.V + A, -vmax, vmax)  # velocity update
        Xn = binarize(self.V, X, self.rng, p.get("transfer", "sigmoid"))       # position update via the transfer function
        self._repair(Xn)
        return Xn, self._evaluate(Xn)
