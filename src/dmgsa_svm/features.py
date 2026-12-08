"""Kernel-PCA feature extraction.

The centred Gram matrix of an RBF kernel is eigendecomposed and all d components
are kept, ordered by explained variance: kernel PCA changes the representation and
the wrapper does the reduction. Because the Gram matrix is n x n, the eigenproblem is
solved on a stratified subset of ``fit_size`` training records; every record is then
projected onto the components.
"""
from __future__ import annotations

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.decomposition import KernelPCA

from .data.preprocessing import stratified_subsample


class KernelPCAExtractor(BaseEstimator, TransformerMixin):
    def __init__(self, kernel: str = "rbf", gamma: float | None = None,
                 n_components: int | None = None, fit_size: int = 3000, random_state: int = 0):
        self.kernel = kernel
        self.gamma = gamma
        self.n_components = n_components
        self.fit_size = fit_size
        self.random_state = random_state

    def fit(self, X: np.ndarray, y: np.ndarray | None = None) -> "KernelPCAExtractor":
        if y is not None:
            Xf, _ = stratified_subsample(X, y, self.fit_size, self.random_state)
        else:
            rng = np.random.default_rng(self.random_state)
            Xf = X[rng.choice(len(X), min(self.fit_size, len(X)), replace=False)]
        n_comp = min(self.n_components or X.shape[1], len(Xf) - 1)
        self.kpca_ = KernelPCA(n_components=n_comp, kernel=self.kernel, gamma=self.gamma,
                               eigen_solver="dense", random_state=self.random_state)
        self.kpca_.fit(Xf)
        # drop numerically-null components (eigenvalue ~ 0) that carry no information
        eig = self.kpca_.eigenvalues_
        self.keep_ = np.flatnonzero(eig > eig.max() * 1e-10)
        self.explained_variance_ratio_ = eig[self.keep_] / eig.sum()
        # unit-variance components, so the SVM's gamma='scale' weighs them evenly
        self.scale_ = self.kpca_.transform(Xf)[:, self.keep_].std(axis=0)
        self.scale_[self.scale_ == 0] = 1.0
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        return self.kpca_.transform(X)[:, self.keep_] / self.scale_
