import numpy as np
import pytest

from dmgsa_svm import stats
from dmgsa_svm.metrics import ids_metrics


def test_ids_metrics():
    y = np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0])
    p = np.array([1, 1, 1, 0, 1, 0, 0, 0, 0, 0])
    m = ids_metrics(y, p)
    assert m["accuracy"] == pytest.approx(0.8)
    assert m["dr"] == pytest.approx(0.75)
    assert m["fpr"] == pytest.approx(1 / 6)
    assert m["precision"] == pytest.approx(0.75)
    assert (m["tp"], m["tn"], m["fp"], m["fn"]) == (3, 5, 1, 1)


def test_holm():
    adj = stats.holm([0.01, 0.04, 0.03])
    assert np.allclose(adj, [0.03, 0.06, 0.06])


def test_a12():
    assert stats.a12([3, 4], [1, 2]) == 1.0
    assert stats.a12([1, 2], [1, 2]) == 0.5


def test_bayesian_signed_rank_sums_to_one():
    rng = np.random.default_rng(0)
    x = rng.normal(2, 0.2, 14)
    probs = stats.bayesian_signed_rank(x, np.zeros(14), rope=0.5)
    assert sum(probs) == pytest.approx(1.0)
    assert probs[0] > 0.95                     # x is clearly better


def test_corrected_ttest():
    d, p = stats.corrected_resampled_ttest([1.0, 1.1, 0.9, 1.0], [0.0, 0.0, 0.0, 0.0], 1 / 9)
    assert d == pytest.approx(1.0) and p < 0.05


def test_nemenyi_cd_paper_value():
    assert stats.nemenyi_cd(14, 7) == pytest.approx(7.50, abs=0.01)
