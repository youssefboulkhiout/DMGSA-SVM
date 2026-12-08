"""Sensitivity of DMGSA to w (accuracy weight), c (memory coefficient) and beta (MI init. bias).

Three runs per setting (seeds 42-44) on NSL-KDD, CIC-IDS2017 and Edge-IIoTset. The default
setting is taken from the ablation control ``results/ablation/abl_full_<dataset>`` (seeds 42-44).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .common import ABLATION, AX, GRID, INK, INK2, SENSITIVITY, ensure_dirs, mpl, runlevel

DSN = {"nsl_kdd": "NSL-KDD", "cicids2017": "CIC-IDS2017", "ML-EdgeIIoT": "Edge-IIoTset"}
PAR = [("$w$ (accuracy weight)", [("w090", "0.90"), ("default", "0.95"), ("w099", "0.99")]),
       ("$c$ (memory coefficient)", [("c05", "0.5"), ("default", "1.0"), ("c20", "2.0")]),
       ("$\\beta$ (MI initialisation bias)", [("b04", "0.4"), ("default", "0.8"), ("b10", "1.0")])]
#: command-line switches of each setting (see scripts/run_paper_experiments.sh)
SETTINGS = {"w090": "optim.w_acc=0.90", "w099": "optim.w_acc=0.99", "c05": "optim.mgsa_c_mem=0.5",
            "c20": "optim.mgsa_c_mem=2.0", "b04": "optim.mgsa_init_bias=0.4", "b10": "optim.mgsa_init_bias=1.0"}
COL = ["#257de0", "#f47230", "#2a9d6f"]


def sens_table(results: Path) -> pd.DataFrame:
    rows = []
    for ds in DSN:
        full_dir = results / ABLATION / f"abl_full_{ds}"
        if not (full_dir / ds / "folds.csv").exists():
            continue
        full = runlevel(full_dir, ds, 42, ["DMGSA"])
        full = full[full.seed <= 44].copy()
        full["setting"] = "default"
        rows.append(full)
        for key in SETTINGS:
            d = results / SENSITIVITY / f"sens_{key}_{ds}"
            if not (d / ds / "folds.csv").exists():
                continue
            r = runlevel(d, ds, 42).copy()
            r["setting"] = key
            rows.append(r)
    return pd.concat(rows)


def build(results: Path, out: Path) -> list[Path]:
    tables, figs, summary = ensure_dirs(out)
    S = sens_table(results)
    S = S[S.kernel == "rbf"]
    S.to_csv(summary / "runlevel_sensitivity.csv", index=False)
    M = S.groupby(["dataset", "setting"])[["cv_accuracy", "test_accuracy", "n_selected", "runtime"]].mean()
    L = [r"\begin{table*}[!t]\centering\caption{Sensitivity of DMGSA to three parameters (SVM-RBF, mean of three runs, seeds 42--44). One parameter is changed at a time; the default value is underlined. CV = cross-validated accuracy (\%), Test = held-out accuracy (\%), $|s|$ = selected columns.}\label{tab:sens}",
         r"\resizebox{\textwidth}{!}{\begin{tabular}{llccccccccc}\toprule",
         r" & & \multicolumn{3}{c}{NSL-KDD} & \multicolumn{3}{c}{CIC-IDS2017} & \multicolumn{3}{c}{Edge-IIoTset} \\ \cmidrule(lr){3-5}\cmidrule(lr){6-8}\cmidrule(lr){9-11}",
         r"Parameter & Value & CV & Test & $|s|$ & CV & Test & $|s|$ & CV & Test & $|s|$ \\ \midrule"]
    for pname, sets in PAR:
        for i, (key, val) in enumerate(sets):
            v = r"\underline{%s}" % val if key == "default" else val
            cells = []
            for ds in DSN:
                if (ds, key) in M.index:
                    m = M.loc[(ds, key)]
                    cells += ["%.2f" % m.cv_accuracy, "%.2f" % m.test_accuracy, "%.1f" % m.n_selected]
                else:
                    cells += ["--"] * 3
            L.append((pname if i == 0 else "") + " & " + v + " & " + " & ".join(cells) + r" \\")
        L.append(r"\midrule" if pname != PAR[-1][0] else r"\bottomrule")
    L += [r"\end{tabular}}\end{table*}"]
    (tables / "sensitivity.tex").write_text("\n".join(L) + "\n")

    plt = mpl()
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.3), sharey=False)
    for ax, (pname, sets) in zip(axs, PAR):
        for c, ds in zip(COL, DSN):
            ys = [M.loc[(ds, k)].cv_accuracy - M.loc[(ds, "default")].cv_accuracy if (ds, k) in M.index else np.nan
                  for k, _ in sets]
            ax.plot(range(3), ys, marker="o", ms=4, lw=2, color=c, label=DSN[ds])
        ax.axhline(0, color=AX, lw=0.8)
        ax.set_xticks(range(3))
        ax.set_xticklabels([v for _, v in sets])
        ax.set_xlabel(pname, color=INK)
        ax.grid(axis="y", color=GRID, lw=0.6)
        for s in ["top", "right"]:
            ax.spines[s].set_visible(False)
        for s in ["left", "bottom"]:
            ax.spines[s].set_color(AX)
        ax.tick_params(colors=INK2, labelsize=7.5)
    axs[0].set_ylabel("CV accuracy change vs default (points)", color=INK, fontsize=7.5)
    axs[2].legend(frameon=False, fontsize=7, loc="best")
    fig.tight_layout()
    fig.savefig(figs / "sensitivity.pdf")
    plt.close(fig)
    return [summary / "runlevel_sensitivity.csv", tables / "sensitivity.tex", figs / "sensitivity.pdf"]
