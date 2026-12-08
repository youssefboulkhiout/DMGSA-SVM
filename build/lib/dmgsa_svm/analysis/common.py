"""Shared helpers for rebuilding the paper's tables and figures from ``results/``."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

# Layout of the repository's results/ folder
SCREENING = "screening"          # 14 methods x 7 datasets, seeds 42-43
CONFIRMATORY = "confirmatory"    # main_<dataset>: DMGSA, PcGSA, GWO, GA, seeds 44-51
ABLATION = "ablation"            # abl_<variant>_<dataset>, seeds 42-46
SENSITIVITY = "sensitivity"      # sens_<setting>_<dataset>, seeds 42-44

DS = ["nsl_kdd", "kdd99", "cicids2017", "RT-IoT2022", "TON_IoT_network", "ASEADOS_SDN_IoT", "ML-EdgeIIoT"]
# LaTeX display names, as in the paper
DN = {"nsl_kdd": "NSL-KDD", "kdd99": "KDD CUP 99", "cicids2017": "CIC-IDS2017", "RT-IoT2022": "RT-IoT2022",
      "TON_IoT_network": "TON\\_IoT", "ASEADOS_SDN_IoT": "ASEADOS-SDN-IoT", "ML-EdgeIIoT": "Edge-IIoTset"}
METHODS14 = ["DMGSA", "PcGSA", "GSA", "PSO", "BBA", "GWO", "GA", "WOA", "HHO", "SCA", "SSA", "DE", "CS", "FA"]
M4 = ["DMGSA", "PcGSA", "GWO", "GA"]
PCT_COLS = ["cv_accuracy", "cv_dr", "cv_fpr", "cv_f1", "cv_auc",
            "test_accuracy", "test_dr", "test_fpr", "test_f1", "test_auc"]


def runlevel(folder: str | Path, ds: str, seed0: int, methods: list[str] | None = None,
             label: str | None = None) -> pd.DataFrame:
    """One row per (method, run, kernel): CV means over folds plus held-out metrics, in %.

    ``folder`` is a run directory (holding ``<ds>/folds.csv``) or the dataset folder itself.
    ``seed0`` is the ``seed`` of that run, so ``seed = seed0 + run``.
    """
    folder = Path(folder)
    d = folder / ds if (folder / ds).is_dir() else folder
    F = pd.read_csv(d / "folds.csv")
    H = pd.read_csv(d / "holdout.csv")
    cv = (F.groupby(["method", "kernel", "run"])[["accuracy", "dr", "fpr", "f1", "auc"]].mean()
          .add_prefix("cv_").reset_index())
    h = H[["method", "kernel", "run", "n_selected", "dim", "test_accuracy", "test_dr", "test_fpr", "test_f1",
           "test_auc", "runtime"]]
    r = cv.merge(h, on=["method", "kernel", "run"])
    r["seed"] = r["run"] + seed0
    r["dataset"] = ds
    if methods:
        r = r[r.method.isin(methods)]
    if label:
        r["method"] = label
    for c in PCT_COLS:
        r[c] = 100 * r[c]
    return r


def ensure_dirs(out: Path) -> tuple[Path, Path, Path]:
    """Create and return (tables, figures, summary) under ``out``."""
    dirs = tuple(out / n for n in ("tables", "figures", "summary"))
    for p in dirs:
        p.mkdir(parents=True, exist_ok=True)
    return dirs  # type: ignore[return-value]


def mpl():
    """Matplotlib with a non-interactive backend and the paper's font settings."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5})
    return plt


INK, INK2, GRID, AX = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BLUE, ORANGE, AQUA, PURPLE = "#257de0", "#f47230", "#00b894", "#6a4ce2"
