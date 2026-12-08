"""Experiment configuration.

Defaults follow the parameter table of the paper (30 agents, 100 iterations,
w = 0.95, RBF SVM with C = 1 and gamma = 'scale'). Every choice is a named field,
so it can be overridden from a YAML file or from the command line
(``--set optim.max_iter=50``).
"""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field, fields, is_dataclass
from pathlib import Path
from typing import Any

try:  # YAML config files are optional: the built-in presets work without PyYAML
    import yaml
except ImportError:  # pragma: no cover
    yaml = None


# The seven datasets of the paper, in the order used in every table.
PAPER_DATASETS = ("nsl_kdd", "kdd99", "cicids2017", "RT-IoT2022", "TON_IoT_network",
                  "ASEADOS_SDN_IoT", "ML-EdgeIIoT")


@dataclass
class DataConfig:
    root: str = "data"                # folder holding the dataset files (see docs/DATASETS.md)
    # Stratified subsample sizes, drawn without replacement (the paper uses the
    # "medium" preset: 6000 training and 5000 test records).
    n_train: int = 10_000
    n_test: int = 5_000
    cic_test_fraction: float = 0.2    # CIC-IDS2017 has no official split (stratified 80/20)
    cic_attack_labels: list[str] = field(default_factory=lambda: ["DoS"])  # Wednesday = DoS day
    # Generic CSV datasets (any name other than nsl_kdd, kdd99, cicids2017):
    test_fraction: float = 0.2        # stratified hold-out split, as for CIC-IDS2017
    label_column: str | None = None   # None -> auto-detect (see GENERIC_HINTS / LABEL_CANDIDATES)
    normal_labels: list[str] | None = None  # values meaning "normal"; None -> auto-detect
    drop_columns: list[str] = field(default_factory=list)  # extra columns to remove
    max_categories: int = 256         # text columns with more distinct values are dropped (IPs, URIs...)


@dataclass
class KPCAConfig:
    kernel: str = "rbf"               # RBF kernel PCA
    gamma: float | None = None        # None -> 1 / n_features (sklearn default)
    n_components: int | None = None   # None -> d (all d components are kept)
    fit_size: int = 3_000             # Gram matrix is n x n: fit on a stratified subset


@dataclass
class SVMConfig:
    C: float = 1.0
    gamma: str | float = "scale"
    degree: int = 3                   # polynomial kernel degree
    coef0: float = 1.0                # constant term of the polynomial kernel
    fitness_kernel: str = "rbf"       # SVM-RBF inside the wrapper fitness
    eval_kernels: list[str] = field(default_factory=lambda: ["rbf", "poly", "linear"])
    max_iter: int = 200_000           # safety cap for libsvm on hard subsets


@dataclass
class OptimConfig:
    pop_size: int = 30          
    max_iter: int = 100         
    w_acc: float = 0.95               # weight of accuracy in the fitness
    inner_folds: int = 3              # CV folds used inside the fitness (Acc(s) "on the training folds")
    opt_size: int = 2_000             # records used for fitness evaluation
    patience: int | None = None       # optional early stop after this many non-improving iterations
    transfer: str = "sigmoid"         # sigmoid transfer function (GSA, PSO, PcGSA)
    # GSA
    G0: float = 100.0
    alpha: float = 20.0
    kbest: bool = False               # False: every agent attracts; True: Rashedi's shrinking Kbest
    vmax: float = 6.0
    # PSO
    pso_w_max: float = 0.9
    pso_w_min: float = 0.4
    pso_c1: float = 2.0
    pso_c2: float = 2.0
    # BBA (Mirjalili et al. 2014)
    bba_qmin: float = 0.0
    bba_qmax: float = 2.0
    bba_loudness: float = 0.9
    bba_pulse_rate: float = 0.5
    bba_alpha: float = 0.9
    bba_gamma: float = 0.9
    # GA
    ga_crossover: float = 0.8
    ga_mutation: float | None = None  # None -> 1/D
    ga_tournament: int = 3
    ga_elite: int = 2
    # Additional optimisers (defaults from their original papers)
    woa_b: float = 1.0                # WOA spiral constant
    sca_a: float = 2.0                # SCA r1 starts at a and decreases linearly to 0
    de_F: float = 0.5                 # DE/rand/1/bin scale factor
    de_CR: float = 0.9                # DE crossover rate
    cs_pa: float = 0.25               # Cuckoo Search discovery probability
    cs_beta: float = 1.5              # Levy exponent
    fa_alpha: float = 0.5             # Firefly randomisation
    fa_beta0: float = 1.0             # Firefly attractiveness at r = 0
    fa_gamma: float = 1.0             # Firefly light absorption
    # DMGSA (proposed): memetic, MI-guided hybrid GSA on a dual feature view
    mgsa_c_mem: float = 1.0           # weight of the global-best memory term in the velocity
    mgsa_ls_every: int = 5            # run the MI-guided local search every k iterations
    mgsa_ls_trials: int = 4           # candidate masks tried per local search
    mgsa_restart: int = 15            # iterations without improvement before re-seeding the worst half
    mgsa_init_bias: float = 0.8       # how strongly the MI prior shapes the initial population
    mgsa_use_prior: bool = True       # ablation switch: MI prior for init and local search
    mgsa_obl: bool = True             # ablation switch: opposition-based initialisation
    mgsa_transfer: str = "tanh"       # ablation switch: 'tanh' (V-shaped flip) or 'sigmoid'


@dataclass
class ExperimentConfig:
    datasets: list[str] = field(default_factory=lambda: list(PAPER_DATASETS))
    methods: list[str] = field(default_factory=lambda: [
        "DMGSA", "PcGSA", "GSA", "PSO", "BBA", "GWO", "GA", "WOA", "HHO", "SCA", "SSA", "DE", "CS", "FA"])
    n_runs: int = 10                  # independent runs
    cv_folds: int = 10                # stratified CV folds for the reported metrics
    seed: int = 42
    n_jobs: int = -1                  # parallel fitness evaluations
    output_dir: str = "results"
    data: DataConfig = field(default_factory=DataConfig)
    kpca: KPCAConfig = field(default_factory=KPCAConfig)
    svm: SVMConfig = field(default_factory=SVMConfig)
    optim: OptimConfig = field(default_factory=OptimConfig)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _merge(dc: Any, updates: dict[str, Any]) -> Any:
    known = {f.name: f for f in fields(dc)}
    for key, value in updates.items():
        if key not in known:
            raise KeyError(f"Unknown config key '{key}' for {type(dc).__name__}")
        current = getattr(dc, key)
        if is_dataclass(current) and isinstance(value, dict):
            _merge(current, value)
        else:
            setattr(dc, key, value)
    return dc


def load_config(path: str | Path | None = None, overrides: dict[str, Any] | None = None,
                preset: str | None = None) -> ExperimentConfig:
    """Build a config from defaults, an optional preset, an optional YAML file and dotted overrides."""
    cfg = ExperimentConfig()
    if preset is not None:
        _merge(cfg, json.loads(json.dumps(PRESETS[preset])))
    if path is not None:
        if yaml is None:
            raise ImportError("Reading a YAML config needs PyYAML: pip install pyyaml")
        with open(path, encoding="utf-8") as fh:
            _merge(cfg, yaml.safe_load(fh) or {})
    for dotted, value in (overrides or {}).items():
        nested: dict[str, Any] = {}
        cursor = nested
        parts = dotted.split(".")
        for part in parts[:-1]:
            cursor = cursor.setdefault(part, {})
        cursor[parts[-1]] = value
        _merge(cfg, nested)
    return cfg


# Built-in presets, identical to configs/paper.yaml, configs/medium.yaml and configs/quick.yaml.
# All results in the paper were produced with the "medium" preset.
PRESETS: dict[str, dict[str, Any]] = {
    "paper": {   # full budget with 10 runs (also the dataclass defaults)
        "n_runs": 10, "cv_folds": 10, "seed": 42, "n_jobs": -1,
        "data": {"n_train": 10000, "n_test": 5000},
        "kpca": {"kernel": "rbf", "fit_size": 3000},
        "svm": {"C": 1.0, "gamma": "scale", "eval_kernels": ["rbf", "poly", "linear"]},
        "optim": {"pop_size": 30, "max_iter": 100, "w_acc": 0.95, "inner_folds": 3, "opt_size": 2000,
                  "transfer": "sigmoid", "G0": 100.0, "alpha": 20.0},
    },
    "medium": {  # the setting used in the paper: 30 agents x 100 iterations, 6000/5000 records
        "n_runs": 3,
        "data": {"n_train": 6000, "n_test": 5000},
        "kpca": {"fit_size": 3000},
        "optim": {"pop_size": 30, "max_iter": 100, "opt_size": 2000},
    },
    "quick": {   # smoke-test budget
        "n_runs": 2, "cv_folds": 10,
        "data": {"n_train": 3000, "n_test": 3000},
        "kpca": {"fit_size": 2000},
        "optim": {"pop_size": 10, "max_iter": 15, "opt_size": 1000},
    },
}
