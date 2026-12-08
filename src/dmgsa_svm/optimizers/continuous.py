"""Binary versions of WOA, HHO, SCA, SSA, DE, CS and FA.

All of them move positions in [0, 1]^D that are mapped to bits with the same S-shaped
rule as the binary GWO: bit = 1 with probability sigmoid(10 (x - 0.5)).
"""
from __future__ import annotations

import numpy as np

from .base import BinaryOptimizer
from .transfer import sigmoid


class _ContinuousBinary(BinaryOptimizer):
    """Shared machinery: a continuous population P in [0,1]^D, binarised for evaluation."""

    def _bits(self, P: np.ndarray) -> np.ndarray:
        return self._repair((self.rng.random(P.shape) < sigmoid(10 * (P - 0.5))).astype(np.float64))

    def setup(self, X, fit):
        # start the continuous positions on the initial bits, slightly jittered
        self.P = np.clip(X * 0.6 + 0.2 + 0.05 * self.rng.normal(size=X.shape), 0, 1)
        self.best_p = self.P[int(np.argmax(fit))].copy()

    def _accept_all(self, P_new: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        self.P = np.clip(P_new, 0, 1)
        Xn = self._bits(self.P)
        fn = self._evaluate(Xn)
        b = int(np.argmax(fn))
        if fn[b] > self.best_f:
            self.best_p = self.P[b].copy()
        return Xn, fn

    def _greedy(self, X, fit, P_new):
        """Keep each candidate only if it is at least as good (used by DE, CS)."""
        P_new = np.clip(P_new, 0, 1)
        Xn = self._bits(P_new)
        fn = self._evaluate(Xn)
        keep = fn >= fit
        X, fit = X.copy(), fit.copy()
        X[keep], fit[keep], self.P[keep] = Xn[keep], fn[keep], P_new[keep]
        b = int(np.argmax(fit))
        if fit[b] > self.best_f:
            self.best_p = self.P[b].copy()
        return X, fit


class BinaryWOA(_ContinuousBinary):
    """Whale Optimization Algorithm (Mirjalili & Lewis 2016)."""
    name = "WOA"

    def _step(self, X, fit, t):
        N, D = X.shape
        a = 2.0 - 2.0 * (t - 1) / self.max_iter
        b = self.params.get("woa_b", 1.0)
        P_new = np.empty_like(self.P)
        for i in range(N):
            A = 2 * a * self.rng.random(D) - a
            C = 2 * self.rng.random(D)
            if self.rng.random() < 0.5:
                ref = self.best_p if np.all(np.abs(A) < 1) else self.P[self.rng.integers(N)]
                P_new[i] = ref - A * np.abs(C * ref - self.P[i])               # encircle / explore
            else:
                l = self.rng.uniform(-1, 1, D)
                dist = np.abs(self.best_p - self.P[i])
                P_new[i] = dist * np.exp(b * l) * np.cos(2 * np.pi * l) + self.best_p   # spiral
        return self._accept_all(P_new)


class BinaryHHO(_ContinuousBinary):
    """Harris Hawks Optimization (Heidari et al. 2019), simplified without the Levy dives."""
    name = "HHO"

    def _step(self, X, fit, t):
        N, D = X.shape
        mean = self.P.mean(axis=0)
        P_new = np.empty_like(self.P)
        for i in range(N):
            E = 2 * (2 * self.rng.random() - 1) * (1 - (t - 1) / self.max_iter)   # escaping energy
            if abs(E) >= 1:                                                    # exploration
                if self.rng.random() >= 0.5:
                    r = self.P[self.rng.integers(N)]
                    P_new[i] = r - self.rng.random() * np.abs(r - 2 * self.rng.random() * self.P[i])
                else:
                    P_new[i] = (self.best_p - mean) - self.rng.random() * self.rng.random(D)
            else:                                                              # exploitation
                J = 2 * (1 - self.rng.random())
                if abs(E) >= 0.5:                                              # soft besiege
                    P_new[i] = (self.best_p - self.P[i]) - E * np.abs(J * self.best_p - self.P[i])
                else:                                                          # hard besiege
                    P_new[i] = self.best_p - E * np.abs(self.best_p - self.P[i])
        return self._accept_all(P_new)


class BinarySCA(_ContinuousBinary):
    """Sine Cosine Algorithm (Mirjalili 2016)."""
    name = "SCA"

    def _step(self, X, fit, t):
        a = self.params.get("sca_a", 2.0)
        r1 = a - a * (t - 1) / self.max_iter
        r2 = 2 * np.pi * self.rng.random(self.P.shape)
        r3 = 2 * self.rng.random(self.P.shape)
        r4 = self.rng.random(self.P.shape)
        step = np.abs(r3 * self.best_p - self.P)
        P_new = np.where(r4 < 0.5, self.P + r1 * np.sin(r2) * step, self.P + r1 * np.cos(r2) * step)
        return self._accept_all(P_new)


class BinarySSA(_ContinuousBinary):
    """Salp Swarm Algorithm (Mirjalili et al. 2017)."""
    name = "SSA"

    def _step(self, X, fit, t):
        N, D = X.shape
        c1 = 2 * np.exp(-(4 * t / self.max_iter) ** 2)
        P_new = self.P.copy()
        half = max(1, N // 2)
        for i in range(N):
            if i < half:                                                       # leaders follow food
                c2, c3 = self.rng.random(D), self.rng.random(D)
                move = c1 * c2                                                 # bounds are [0, 1]
                P_new[i] = np.where(c3 >= 0.5, self.best_p + move, self.best_p - move)
            else:                                                              # followers chain
                P_new[i] = 0.5 * (P_new[i] + P_new[i - 1])
        return self._accept_all(P_new)


class BinaryDE(_ContinuousBinary):
    """Differential Evolution, DE/rand/1/bin (Storn & Price 1997), greedy selection."""
    name = "DE"

    def _step(self, X, fit, t):
        N, D = X.shape
        F, CR = self.params.get("de_F", 0.5), self.params.get("de_CR", 0.9)
        trial = self.P.copy()
        for i in range(N):
            others = [j for j in range(N) if j != i]
            a, b, c = self.rng.choice(others, 3, replace=len(others) < 3)
            mutant = self.P[a] + F * (self.P[b] - self.P[c])
            cross = self.rng.random(D) < CR
            cross[self.rng.integers(D)] = True
            trial[i] = np.where(cross, mutant, self.P[i])
        return self._greedy(X, fit, trial)


class BinaryCS(_ContinuousBinary):
    """Cuckoo Search with Levy flights (Yang & Deb 2009)."""
    name = "CS"

    def _levy(self, shape):
        from math import gamma, pi, sin
        beta = self.params.get("cs_beta", 1.5)
        sigma = (gamma(1 + beta) * sin(pi * beta / 2)
                 / (gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))) ** (1 / beta)
        return self.rng.normal(0, sigma, shape) / np.abs(self.rng.normal(0, 1, shape)) ** (1 / beta)

    def _step(self, X, fit, t):
        pa = self.params.get("cs_pa", 0.25)
        # 1) new solutions by Levy flights around the best nest
        P_new = self.P + 0.01 * self._levy(self.P.shape) * (self.P - self.best_p)
        X, fit = self._greedy(X, fit, P_new)
        # 2) a fraction pa of nests is abandoned and rebuilt by biased random walks
        N = len(X)
        abandon = self.rng.random(self.P.shape) < pa
        i, j = self.rng.permutation(N), self.rng.permutation(N)
        P_new = self.P + self.rng.random() * (self.P[i] - self.P[j]) * abandon
        return self._greedy(X, fit, P_new)


class BinaryFA(_ContinuousBinary):
    """Firefly Algorithm (Yang 2009): every firefly moves towards every brighter one."""
    name = "FA"

    def _step(self, X, fit, t):
        N, D = X.shape
        alpha = self.params.get("fa_alpha", 0.5) * (0.97 ** t)
        beta0, gamma_ = self.params.get("fa_beta0", 1.0), self.params.get("fa_gamma", 1.0)
        P_new = self.P.copy()
        for i in range(N):
            for j in range(N):
                if fit[j] > fit[i]:
                    r2 = np.sum((self.P[j] - P_new[i]) ** 2) / D               # distance scaled by D
                    P_new[i] += beta0 * np.exp(-gamma_ * r2) * (self.P[j] - P_new[i])
            P_new[i] += alpha * (self.rng.random(D) - 0.5)
        return self._accept_all(P_new)
