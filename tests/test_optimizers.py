import numpy as np
import pytest

from dmgsa_svm.optimizers import OPTIMIZERS, binarize

D = 20
TARGET = np.zeros(D, bool)
TARGET[[1, 4, 7, 11, 15]] = True


def toy_fitness(pop):
    return (pop.astype(bool) == TARGET).mean(axis=1)


@pytest.mark.parametrize("name", sorted(OPTIMIZERS))
def test_optimizer_solves_toy_problem(name):
    res = OPTIMIZERS[name](toy_fitness, D, pop_size=20, max_iter=60, seed=3).run()
    assert res.best_fitness >= 0.85
    assert np.all(np.diff(res.curve) >= -1e-12)        # best-so-far curve never decreases
    assert len(res.curve) == 61 and res.best_mask.dtype == bool


@pytest.mark.parametrize("name", sorted(OPTIMIZERS))
def test_optimizer_is_deterministic(name):
    a = OPTIMIZERS[name](toy_fitness, D, pop_size=10, max_iter=10, seed=7).run()
    b = OPTIMIZERS[name](toy_fitness, D, pop_size=10, max_iter=10, seed=7).run()
    assert np.array_equal(a.best_mask, b.best_mask) and a.curve == b.curve


def test_v_shaped_transfer_keeps_bits_when_velocity_is_zero():
    x = np.array([[1.0, 0.0, 1.0]])
    assert np.array_equal(binarize(np.zeros_like(x), x, np.random.default_rng(0), "tanh"), x)


def test_mgsa_ablation_switches_run():
    prior = np.linspace(0, 1, D)
    for params in [{"mgsa_use_prior": False}, {"mgsa_obl": False}, {"mgsa_transfer": "sigmoid"},
                   {"mgsa_c_mem": 0.0}, {"mgsa_ls_every": 100000}, {"mgsa_restart": 100000}]:
        res = OPTIMIZERS["MGSA"](toy_fitness, D, pop_size=10, max_iter=10, seed=1, prior=prior, **params).run()
        assert 0 < res.best_fitness <= 1
