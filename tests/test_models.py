import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split

from dmgsa_svm import DMGSASVM, PcGSASVM, build_method
from dmgsa_svm.config import OptimConfig
from dmgsa_svm.data import Preprocessor, stratified_subsample

OPT = OptimConfig(pop_size=6, max_iter=5, opt_size=300)


def _data():
    X, y = make_classification(n_samples=400, n_features=12, n_informative=4, n_redundant=2,
                               class_sep=1.5, random_state=0)
    return train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)


def test_dmgsa_svm_dual_view():
    Xtr, Xte, ytr, yte = _data()
    est = DMGSASVM(optim=OPT, random_state=0).fit(Xtr, ytr)
    assert len(est.mask_) == 2 * Xtr.shape[1]
    raw, comp = est.selected_views_
    assert raw + comp == est.n_selected_ > 0
    assert (est.predict(Xte) == yte).mean() > 0.8


def test_pcgsa_svm():
    Xtr, Xte, ytr, yte = _data()
    est = PcGSASVM(optim=OPT, random_state=0).fit(Xtr, ytr)
    assert (est.predict(Xte) == yte).mean() > 0.8


def test_build_method_names():
    assert type(build_method("DMGSA")).__name__ == "DMGSASVM"
    assert type(build_method("PcGSA")).__name__ == "PcGSASVM"
    w = build_method("PcWOA")
    assert w.method == "WOA" and w.use_kpca
    assert not build_method("GWO").use_kpca


def test_preprocessor_and_subsample():
    import pandas as pd
    X = pd.DataFrame({"a": [1.0, 2.0, np.inf, 4.0] * 5, "proto": ["tcp", "udp", "icmp", "tcp"] * 5})
    y = np.array([0, 1] * 10)
    Z = Preprocessor(["proto"]).fit(X).transform(X)
    assert Z.shape == (20, 2) and np.isfinite(Z).all()
    Xs, ys = stratified_subsample(X, y, 10, seed=0)
    assert len(Xs) == 10 and ys.mean() == 0.5
