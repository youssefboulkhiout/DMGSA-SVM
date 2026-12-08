"""Scikit-learn style estimators for the wrapper pipelines.

``DMGSASVM``  : [standardised X | kernel-PCA components] -> memetic GSA wrapper -> SVM (proposed)
``PcGSASVM``  : standardised X -> kernel PCA (all d components) -> binary GSA wrapper -> SVM
``WrapperSVM``: standardised X -> <any optimiser> wrapper on the raw attributes -> SVM

All of them expect already preprocessed (encoded + standardised) input,
see :class:`dmgsa_svm.data.Preprocessor`.
"""
from __future__ import annotations

import time

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.svm import SVC

from .config import KPCAConfig, OptimConfig, SVMConfig
from .data.preprocessing import stratified_subsample
from .features import KernelPCAExtractor
from .fitness import WrapperFitness
from .optimizers import ALL_METHODS, OPTIMIZERS
from .optimizers.base import OptimResult


def make_svc(cfg: SVMConfig, kernel: str | None = None) -> SVC:
    return SVC(kernel=kernel or cfg.fitness_kernel, C=cfg.C, gamma=cfg.gamma, degree=cfg.degree,
               coef0=cfg.coef0, max_iter=cfg.max_iter, cache_size=500)


def svc_params(cfg: SVMConfig, kernel: str | None = None) -> dict:
    return make_svc(cfg, kernel).get_params()


class WrapperSVM(BaseEstimator, ClassifierMixin):
    """Feature-selection wrapper + SVM.

    Parameters
    ----------
    method : any key of ``dmgsa_svm.optimizers.OPTIMIZERS`` (GSA, PSO, BBA, GWO, GA, WOA, ..., MGSA)
    use_kpca : run the kernel-PCA extraction stage first (True = PcGSA when method='GSA')
    kernel : kernel of the *final* SVM (the wrapper always uses ``svm.fitness_kernel``)
    """

    def __init__(self, method: str = "GSA", use_kpca: bool = False, kernel: str = "rbf",
                 optim: OptimConfig | None = None, svm: SVMConfig | None = None,
                 kpca: KPCAConfig | None = None, n_jobs: int = 1, random_state: int = 0,
                 verbose: bool = False):
        self.method = method
        self.use_kpca = use_kpca
        self.kernel = kernel
        self.optim = optim
        self.svm = svm
        self.kpca = kpca
        self.n_jobs = n_jobs
        self.random_state = random_state
        self.verbose = verbose

    # -- stages ------------------------------------------------------------
    def _extract(self, X: np.ndarray) -> np.ndarray:
        return self.extractor_.transform(X) if self.use_kpca else X

    def select(self, X: np.ndarray, y: np.ndarray) -> OptimResult:
        """Stages 1-2: (kPCA) + wrapper search. Sets ``mask_`` and ``search_``."""
        ocfg, scfg, kcfg = self.optim or OptimConfig(), self.svm or SVMConfig(), self.kpca or KPCAConfig()
        t0 = time.perf_counter()
        if self.use_kpca:
            self.extractor_ = KernelPCAExtractor(kcfg.kernel, kcfg.gamma, kcfg.n_components,
                                                 kcfg.fit_size, self.random_state).fit(X, y)
        Z = self._extract(X)
        Zo, yo = stratified_subsample(Z, y, ocfg.opt_size, self.random_state)
        fitness = WrapperFitness(Zo, yo, svc_params(scfg), ocfg.w_acc, ocfg.inner_folds,
                                 self.random_state, self.n_jobs)
        params = {k: v for k, v in vars(ocfg).items()
                  if k not in {"pop_size", "max_iter", "patience", "w_acc", "inner_folds", "opt_size"}}
        if self.method == "MGSA":   # filter prior: mutual information, rank-normalised to [0, 1]
            from sklearn.feature_selection import mutual_info_classif
            mi = mutual_info_classif(Zo, yo, random_state=self.random_state)
            params["prior"] = (np.argsort(np.argsort(mi)) / max(1, len(mi) - 1)).astype(float)
        opt = OPTIMIZERS[self.method](fitness, Z.shape[1], ocfg.pop_size, ocfg.max_iter, ocfg.patience,
                                      seed=self.random_state, verbose=self.verbose, **params)
        self.search_ = opt.run()
        self.mask_ = self.search_.best_mask
        self.search_accuracy_ = fitness.accuracy(self.mask_)
        self.n_fitness_evals_ = fitness.n_evals
        self.select_time_ = time.perf_counter() - t0
        return self.search_

    def transform(self, X: np.ndarray) -> np.ndarray:
        """Project X into the selected feature space."""
        return self._extract(X)[:, self.mask_]

    def fit(self, X: np.ndarray, y: np.ndarray, reuse_selection: bool = False) -> "WrapperSVM":
        if not (reuse_selection and hasattr(self, "mask_")):
            self.select(X, y)
        t0 = time.perf_counter()
        self.clf_ = make_svc(self.svm or SVMConfig(), self.kernel).fit(self.transform(X), y)
        self.train_time_ = time.perf_counter() - t0
        self.classes_ = self.clf_.classes_
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        return self.clf_.predict(self.transform(X))

    def decision_function(self, X: np.ndarray) -> np.ndarray:
        return self.clf_.decision_function(self.transform(X))

    @property
    def n_selected_(self) -> int:
        return int(self.mask_.sum())


class PcGSASVM(WrapperSVM):
    """PcGSA-SVM (Shukla & Dwivedi): kernel PCA + binary GSA wrapper + SVM."""

    def __init__(self, kernel: str = "rbf", optim: OptimConfig | None = None,
                 svm: SVMConfig | None = None, kpca: KPCAConfig | None = None,
                 n_jobs: int = 1, random_state: int = 0, verbose: bool = False):
        super().__init__("GSA", True, kernel, optim, svm, kpca, n_jobs, random_state, verbose)

    def get_params(self, deep: bool = True) -> dict:  # hide fixed method/use_kpca from sklearn
        p = super().get_params(deep)
        p.pop("method", None)
        p.pop("use_kpca", None)
        return p


class DMGSASVM(WrapperSVM):
    """Proposed DMGSA-SVM: dual view [standardised attributes | kernel-PCA components]
    -> memetic MI-guided hybrid GSA wrapper -> SVM."""

    def __init__(self, kernel: str = "rbf", optim: OptimConfig | None = None,
                 svm: SVMConfig | None = None, kpca: KPCAConfig | None = None,
                 n_jobs: int = 1, random_state: int = 0, verbose: bool = False):
        super().__init__("MGSA", True, kernel, optim, svm, kpca, n_jobs, random_state, verbose)

    def _extract(self, X: np.ndarray) -> np.ndarray:
        return np.hstack([X, self.extractor_.transform(X)])

    get_params = PcGSASVM.get_params

    @property
    def selected_views_(self) -> tuple[int, int]:
        """(raw attributes kept, kPCA components kept)."""
        d = len(self.mask_) // 2
        return int(self.mask_[:d].sum()), int(self.mask_[d:].sum())


def build_method(name: str, **kwargs) -> WrapperSVM:
    """'PcGSA' -> PcGSASVM; 'GSA', 'WOA', ... -> wrapper on raw attributes;
    'Pc' + any optimiser (e.g. 'PcWOA') -> the same kernel-PCA front end with that optimiser."""
    if name == "PcGSA":
        return PcGSASVM(**kwargs)
    if name == "DMGSA":
        return DMGSASVM(**kwargs)
    if name.startswith("Pc") and name[2:] in OPTIMIZERS:
        return WrapperSVM(method=name[2:], use_kpca=True, **kwargs)
    if name not in OPTIMIZERS:
        raise KeyError(f"Unknown method '{name}'. Choose from {', '.join(ALL_METHODS)} or Pc<optimiser>")
    return WrapperSVM(method=name, use_kpca=False, **kwargs)
