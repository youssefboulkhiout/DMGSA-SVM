"""Statistical tests used in the paper.

* :func:`holm` - Holm step-down adjustment of a family of p-values.
* :func:`wilcoxon` - two-sided Wilcoxon signed-rank test (paired observations).
* :func:`a12` - Vargha-Delaney A12 effect size.
* :func:`bayesian_signed_rank` - Bayesian signed-rank test with a region of practical
  equivalence (Benavoli et al., JMLR 2017).
* :func:`corrected_resampled_ttest` - Nadeau-Bengio corrected resampled t-test for
  fold-level cross-validation results.
* :func:`friedman` and :func:`nemenyi_cd` - Friedman test across datasets and the
  Nemenyi critical difference (Demsar, JMLR 2006).
"""
from __future__ import annotations

import numpy as np
from scipy import stats

# Nemenyi critical values q_0.05 for k = 2..20 compared methods (Demsar 2006, Table 5)
NEMENYI_Q05 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102, 10: 3.164,
               11: 3.219, 12: 3.268, 13: 3.313, 14: 3.354, 15: 3.391, 16: 3.426, 17: 3.458, 18: 3.489,
               19: 3.517, 20: 3.544}


def holm(p) -> np.ndarray:
    """Holm-adjusted p-values (same order as the input)."""
    p = np.asarray(p, dtype=float)
    order = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    running = 0.0
    for k, i in enumerate(order):
        running = max(running, (m - k) * p[i])
        adj[i] = min(1.0, running)
    return adj


def wilcoxon(x, y, zero_method: str = "pratt") -> float:
    """p-value of the two-sided Wilcoxon signed-rank test; 1.0 when all differences are zero."""
    try:
        return float(stats.wilcoxon(x, y, zero_method=zero_method).pvalue)
    except ValueError:
        return 1.0


def a12(x, y) -> float:
    """Vargha-Delaney A12 = P(X > Y) + 0.5 P(X = Y)."""
    x, y = np.asarray(x), np.asarray(y)
    gt = (x[:, None] > y[None, :]).mean()
    eq = (x[:, None] == y[None, :]).mean()
    return float(gt + 0.5 * eq)


def bayesian_signed_rank(x, y, rope: float = 0.5, prior: float = 1.0, n_samples: int = 50_000,
                         seed: int = 0) -> tuple[float, float, float]:
    """Bayesian signed-rank test (Benavoli et al. 2017).

    Returns the posterior probabilities that ``x`` is practically better than ``y``
    (x - y > rope), practically equivalent (|x - y| <= rope), and practically worse.
    The posterior is a Dirichlet process with a pseudo-observation at 0 of weight
    ``prior``; the probabilities are Monte Carlo estimates from ``n_samples`` draws.
    """
    diff = np.hstack(([0.0], np.asarray(y, float) - np.asarray(x, float)))
    sums = diff[:, None] + diff[None, :]
    above = (sums > 2 * rope) + 0.5 * (sums == 2 * rope)      # y better
    below = (-sums > 2 * rope) + 0.5 * (-sums == 2 * rope)    # x better
    rng = np.random.default_rng(seed)
    w = rng.dirichlet(np.hstack(([prior], np.ones(len(diff) - 1))), n_samples)
    p_x = np.einsum("ni,ij,nj->n", w, below, w)
    p_y = np.einsum("ni,ij,nj->n", w, above, w)
    winner = np.stack([p_x, 1.0 - p_x - p_y, p_y], axis=1).argmax(axis=1)
    return tuple(float((winner == k).mean()) for k in range(3))  # type: ignore[return-value]


def corrected_resampled_ttest(x, y, test_train_ratio: float = 1 / 9) -> tuple[float, float]:
    """Nadeau-Bengio corrected resampled t-test on paired fold-level scores.

    ``test_train_ratio`` is n_test / n_train of one fold (1/9 for 10-fold CV).
    Returns (mean difference x - y, two-sided p-value).
    """
    d = np.asarray(x, float) - np.asarray(y, float)
    n = len(d)
    mean, var = d.mean(), d.var(ddof=1)
    if var == 0:
        return float(mean), 1.0 if mean == 0 else 0.0
    t = mean / np.sqrt((1.0 / n + test_train_ratio) * var)
    return float(mean), float(2 * stats.t.sf(abs(t), n - 1))


def friedman(table) -> tuple[float, float]:
    """Friedman chi-square test; ``table`` is (datasets x methods)."""
    arr = np.asarray(table, float)
    res = stats.friedmanchisquare(*[arr[:, j] for j in range(arr.shape[1])])
    return float(res.statistic), float(res.pvalue)


def nemenyi_cd(k: int, n: int) -> float:
    """Nemenyi critical difference at alpha = 0.05 for k methods on n datasets."""
    return float(NEMENYI_Q05[k] * np.sqrt(k * (k + 1) / (6 * n)))
