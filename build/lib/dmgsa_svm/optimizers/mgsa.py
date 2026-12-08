"""Memetic, MI-guided hybrid binary GSA: the search engine of DMGSA-SVM."""
from __future__ import annotations

import numpy as np

from .gsa import BinaryGSA
from .transfer import binarize


class MemeticGSA(BinaryGSA):
    """Memetic, MI-guided hybrid binary GSA.

    Differences from the binary GSA used by PcGSA:
    1. Filter-informed, opposition-based initialisation: half the agents draw bits with a
       probability that follows the mutual-information rank of each feature, the rest are
       uniform; their opposites are also evaluated and the best N of the 2N are kept.
    2. Elitist Kbest attraction (Rashedi): only the Kbest heaviest agents attract, Kbest
       shrinking linearly from N to 1.
    3. Global-best memory term (PSOGSA, Mirjalili & Hashim 2010): v <- r*v + a + c*r'*(g - x),
       so the swarm keeps moving after the gravitational constant has decayed.
    4. V-shaped |tanh(v)| transfer: bits stop flipping when v -> 0, so the search converges
       instead of becoming a random walk (sigmoid(0) = 0.5).
    5. MI-guided local search on the best agent every ``mgsa_ls_every`` iterations: drop the
       least-informative selected feature, add the most-informative unselected one, plus
       random add/drop moves; an improving mask replaces the worst agent.
    6. Stagnation restart: after ``mgsa_restart`` iterations without improvement, the worst
       half of the population is re-seeded around the global best (mutation p = 0.1).
    """
    name = "MGSA"

    def _prior(self) -> np.ndarray:
        prior = self.params.get("prior")
        if prior is None or not self.params.get("mgsa_use_prior", True):   # ablation: no MI prior
            return np.full(self.dim, 0.5)
        return np.asarray(prior, dtype=float)

    def _init_population(self) -> np.ndarray:
        N, D = self.pop_size, self.dim
        bias = self.params.get("mgsa_init_bias", 0.8)
        p = 0.5 + bias * (self._prior() - 0.5)           # in [0.1, 0.9] for bias = 0.8
        half = N // 2
        X = np.vstack([(self.rng.random((half, D)) < p).astype(float),
                       (self.rng.random((N - half, D)) < 0.5).astype(float)])
        self._repair(X)
        if not self.params.get("mgsa_obl", True):        # ablation: no opposition-based init
            return X
        both = np.vstack([X, self._repair(1.0 - X)])     # opposition-based learning
        f = self._evaluate(both)
        return both[np.argsort(-f)[:N]]

    def setup(self, X, fit):
        super().setup(X, fit)
        self._stall_count, self._last_best = 0, self.best_f

    def _local_search(self, X, fit):
        prior = self._prior()
        g = self.best_x.astype(bool)
        on, off = np.flatnonzero(g), np.flatnonzero(~g)
        cands = []
        guided = self.params.get("mgsa_use_prior", True) and self.params.get("prior") is not None
        if len(on) > 1:
            cands.append(on[np.argmin(prior[on])] if guided else self.rng.choice(on))   # drop least informative
            cands.append(self.rng.choice(on))                    # random drop
        if len(off):
            cands.append(off[np.argmax(prior[off])] if guided else self.rng.choice(off))  # add most informative
            cands.append(self.rng.choice(off))                   # random add
        cands = cands[: self.params.get("mgsa_ls_trials", 4)]
        if not cands:
            return X, fit
        trials = np.repeat(self.best_x[None, :], len(cands), axis=0)
        for r, j in enumerate(cands):
            trials[r, j] = 1.0 - trials[r, j]
        self._repair(trials)
        ft = self._evaluate(trials)
        b = int(np.argmax(ft))
        if ft[b] > self.best_f:
            w = int(np.argmin(fit))
            X, fit = X.copy(), fit.copy()
            X[w], fit[w] = trials[b], ft[b]
        return X, fit

    def _step(self, X, fit, t):
        p = self.params
        G0, alpha, vmax = p.get("G0", 100.0), p.get("alpha", 20.0), p.get("vmax", 6.0)
        eps, N = 1e-12, len(X)
        M = self._masses(fit)
        G = G0 * np.exp(-alpha * (t - 1) / self.max_iter)
        k = max(1, int(round(N - (N - 1) * (t - 1) / max(1, self.max_iter - 1))))
        att = np.argsort(-fit)[:k]
        diff = X[None, att, :] - X[:, None, :]
        R = np.sqrt((diff ** 2).sum(axis=2))
        coef = G * M[att][None, :] / (R + eps)
        coef[att[None, :] == np.arange(N)[:, None]] = 0.0
        A = np.einsum("ik,ikd->id", self.rng.random(coef.shape) * coef, diff)
        mem = p.get("mgsa_c_mem", 1.0) * self.rng.random(X.shape) * (self.best_x[None, :] - X)
        self.V = np.clip(self.rng.random(X.shape) * self.V + A + mem, -vmax, vmax)
        Xn = self._repair(binarize(self.V, X, self.rng, p.get("mgsa_transfer", "tanh")))
        fn = self._evaluate(Xn)
        # keep the incumbent best inside the population (elitism)
        bi = int(np.argmax(fn))
        if fn[bi] < self.best_f:
            w = int(np.argmin(fn))
            Xn[w], fn[w] = self.best_x, self.best_f
        if t % max(1, p.get("mgsa_ls_every", 5)) == 0:
            Xn, fn = self._local_search(Xn, fn)
        # stagnation restart
        if fn.max() > self._last_best + 1e-12:
            self._last_best, self._stall_count = fn.max(), 0
        else:
            self._stall_count += 1
        if self._stall_count >= p.get("mgsa_restart", 15):
            worst = np.argsort(fn)[: N // 2]
            flips = self.rng.random((len(worst), self.dim)) < 0.1
            Xn[worst] = np.where(flips, 1.0 - self.best_x[None, :], self.best_x[None, :])
            self._repair(Xn)
            self.V[worst] = 0.0
            fn[worst] = self._evaluate(Xn[worst])
            self._stall_count = 0
        return Xn, fn
