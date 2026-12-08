"""DMGSA-SVM: a dual-view memetic gravitational search wrapper for intrusion detection.

Quick use::

    from dmgsa_svm import DMGSASVM, Preprocessor, load_dataset

    ds = load_dataset("nsl_kdd", "data")
    prep = Preprocessor(ds.categorical).fit(ds.X_train)
    model = DMGSASVM(random_state=42).fit(prep.transform(ds.X_train), ds.y_train)
"""
from .config import PAPER_DATASETS, PRESETS, ExperimentConfig, load_config
from .data import Dataset, Preprocessor, load_dataset, stratified_subsample
from .features import KernelPCAExtractor
from .fitness import WrapperFitness
from .metrics import ids_metrics
from .models import DMGSASVM, PcGSASVM, WrapperSVM, build_method
from .optimizers import ALL_METHODS, OPTIMIZERS, MemeticGSA

__version__ = "1.0.0"

__all__ = ["__version__", "PAPER_DATASETS", "PRESETS", "ExperimentConfig", "load_config", "Dataset",
           "Preprocessor", "load_dataset", "stratified_subsample", "KernelPCAExtractor", "WrapperFitness",
           "ids_metrics", "DMGSASVM", "PcGSASVM", "WrapperSVM", "build_method", "ALL_METHODS",
           "OPTIMIZERS", "MemeticGSA"]
