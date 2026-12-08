"""Common machinery for the binary population-based wrappers."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Callable

import numpy as np


FitnessFn = Callable[[np.ndarray], np.ndarray]


@dataclass
class OptimResult:
    best_mask: np.ndarray
    best_fitness: float
    curve: list[float] = field(default_factory=list)   # best-so-far fitness, index 0 = initial population
    n_iter: int = 0
    runtime: float = 0.0

    @property
    def n_selected(self) -> int:
        return int(self.best_mask.sum())


class BinaryOptimizer:
    """Maximises ``fitness`` over {0,1}^D. Subclasses implement ``_step``."""

    name = "base"

    def __init__(self, fitness: FitnessFn, dim: int, pop_size: int = 30, max_iter: int = 100,
                 patience: int | None = None, seed: int | None = None, verbose: bool = False, **params):
        self.fitness = fitness
        self.dim = dim
        self.pop_size = pop_size
        self.max_iter = max_iter
        self.patience = patience
        self.rng = np.random.default_rng(seed)
        self.verbose = verbose
        self.params = params

    # -- helpers -----------------------------------------------------------
    def _init_population(self) -> np.ndarray:
        X = (self.rng.random((self.pop_size, self.dim)) < 0.5).astype(np.float64)
        self._repair(X)
        return X

    def _repair(self, X: np.ndarray) -> np.ndarray:
        """Every agent keeps at least one feature (an empty subset cannot train an SVM)."""
        empty = ~X.astype(bool).any(axis=1)
        for i in np.flatnonzero(empty):
            X[i, self.rng.integers(self.dim)] = 1.0
        return X

    def _evaluate(self, X: np.ndarray) -> np.ndarray:
        return np.asarray(self.fitness(X.astype(bool)), dtype=np.float64)

    # -- main loop ---------------------------------------------------------
    def setup(self, X: np.ndarray, fit: np.ndarray) -> None:  # pragma: no cover - optional hook
        pass

    def _step(self, X: np.ndarray, fit: np.ndarray, t: int) -> tuple[np.ndarray, np.ndarray]:
        raise NotImplementedError

    def run(self) -> OptimResult:
        start = time.perf_counter()
        X = self._init_population()
        fit = self._evaluate(X)
        b = int(np.argmax(fit))
        self.best_x, self.best_f = X[b].copy(), float(fit[b])
        self.setup(X, fit)
        curve = [self.best_f]
        stall, t = 0, 0
        for t in range(1, self.max_iter + 1):
            prev = self.best_f
            X, fit = self._step(X, fit, t)
            b = int(np.argmax(fit))
            if fit[b] > self.best_f:                  # keep the global best
                self.best_x, self.best_f = X[b].copy(), float(fit[b])
            stall = 0 if self.best_f > prev + 1e-12 else stall + 1
            curve.append(self.best_f)
            if self.verbose:
                print(f"[{self.name}] iter {t:3d}  best={self.best_f:.4f}  k={int(self.best_x.sum())}")
            if self.patience is not None and stall >= self.patience:  # optional early stop
                break
        return OptimResult(self.best_x.astype(bool), self.best_f, curve, t, time.perf_counter() - start)
