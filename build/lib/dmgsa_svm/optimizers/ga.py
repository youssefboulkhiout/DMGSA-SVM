"""Genetic Algorithm (Holland 1992): tournament selection, single-point crossover,
bit-flip mutation and elitism."""
from __future__ import annotations

import numpy as np

from .base import BinaryOptimizer


class GeneticAlgorithm(BinaryOptimizer):
    name = "GA"

    def _tournament(self, fit: np.ndarray, k: int) -> int:
        cand = self.rng.integers(len(fit), size=k)
        return int(cand[np.argmax(fit[cand])])

    def _step(self, X, fit, t):
        p = self.params
        N, D = X.shape
        pc, k = p.get("ga_crossover", 0.8), p.get("ga_tournament", 3)
        pm = p.get("ga_mutation") or 1.0 / D
        n_elite = min(p.get("ga_elite", 2), N)
        elite = np.argsort(-fit)[:n_elite]
        children = [X[i].copy() for i in elite]
        while len(children) < N:
            a, b = X[self._tournament(fit, k)].copy(), X[self._tournament(fit, k)].copy()
            if self.rng.random() < pc and D > 1:
                cut = int(self.rng.integers(1, D))
                a[cut:], b[cut:] = b[cut:].copy(), a[cut:].copy()
            for c in (a, b):
                m = self.rng.random(D) < pm
                c[m] = 1.0 - c[m]
                children.append(c)
        Xn = self._repair(np.array(children[:N]))
        return Xn, self._evaluate(Xn)
