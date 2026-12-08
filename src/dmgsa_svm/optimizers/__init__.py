"""Binary population-based optimisers used as feature-selection wrappers.

Every optimiser maximises a fitness function over {0, 1}^D and returns an
:class:`~dmgsa_svm.optimizers.base.OptimResult`.
"""
from __future__ import annotations

from .base import BinaryOptimizer, FitnessFn, OptimResult
from .bba import BinaryBat
from .continuous import BinaryCS, BinaryDE, BinaryFA, BinaryHHO, BinarySCA, BinarySSA, BinaryWOA
from .ga import GeneticAlgorithm
from .gsa import BinaryGSA
from .gwo import BinaryGWO
from .mgsa import MemeticGSA
from .pso import BinaryPSO
from .transfer import binarize, sigmoid, v_arctan, v_tanh

OPTIMIZERS: dict[str, type[BinaryOptimizer]] = {
    # wrappers compared in the PcGSA-SVM study
    "GSA": BinaryGSA,
    "PSO": BinaryPSO,
    "BBA": BinaryBat,
    "GWO": BinaryGWO,
    "GA": GeneticAlgorithm,
    # additional wrappers
    "WOA": BinaryWOA,
    "HHO": BinaryHHO,
    "SCA": BinarySCA,
    "SSA": BinarySSA,
    "DE": BinaryDE,
    "CS": BinaryCS,
    "FA": BinaryFA,
    # memetic MI-guided hybrid GSA (the search engine of DMGSA on the dual view)
    "MGSA": MemeticGSA,
}
#: Method names accepted by :func:`dmgsa_svm.models.build_method` (plus "Pc<optimiser>").
ALL_METHODS = ["DMGSA", "PcGSA", *OPTIMIZERS]

__all__ = ["ALL_METHODS", "OPTIMIZERS", "BinaryOptimizer", "FitnessFn", "OptimResult", "BinaryGSA",
           "BinaryPSO", "BinaryGWO", "BinaryBat", "GeneticAlgorithm", "BinaryWOA", "BinaryHHO", "BinarySCA",
           "BinarySSA", "BinaryDE", "BinaryCS", "BinaryFA", "MemeticGSA", "binarize", "sigmoid", "v_tanh",
           "v_arctan"]
