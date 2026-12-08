"""Ablation study: eight DMGSA variants, five runs each (seeds 42-46), all seven datasets.

Reads ``results/ablation/abl_<variant>_<dataset>``; ``abl_full_<dataset>`` is the matched
full-model control. Produces Tables ablation / ablation-ds, ``ablation_summary.csv`` and the
ablation figure.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from .. import stats
from .common import ABLATION, BLUE, DN, DS, GRID, INK, INK2, ORANGE, AX, ensure_dirs, mpl, runlevel

VARIANTS = [("full", "DMGSA (full)"), ("views:PcMGSA", "w/o raw view (kPCA only)"),
            ("views:MGSA", "w/o kPCA view (raw only)"), ("noprior", "w/o MI prior"),
            ("noobl", "w/o opposition init."), ("nomem", "w/o memory term ($c=0$)"),
            ("sigmoid", "S-shaped transfer"), ("nols", "w/o local search"), ("norestart", "w/o restart")]

#: command-line switches of each variant (see scripts/run_paper_experiments.sh)
VARIANT_SETTINGS = {
    "full": "--methods DMGSA",
    "views": "--methods PcMGSA MGSA",
    "noprior": "--methods DMGSA --set optim.mgsa_use_prior=false",
    "noobl": "--methods DMGSA --set optim.mgsa_obl=false",
    "nomem": "--methods DMGSA --set optim.mgsa_c_mem=0",
    "sigmoid": "--methods DMGSA --set optim.mgsa_transfer=sigmoid",
    "nols": "--methods DMGSA --set optim.mgsa_ls_every=100000",
    "norestart": "--methods DMGSA --set optim.mgsa_restart=100000",
}


def ablation_table(results: Path) -> pd.DataFrame:
    rows = []
    for ds in DS:
        full_dir = results / ABLATION / f"abl_full_{ds}"
        if not (full_dir / ds / "folds.csv").exists():
            continue
        full = runlevel(full_dir, ds, 42, ["DMGSA"])
        full = full[full.seed <= 46].copy()
        full["variant"] = "full"
        rows.append(full)
        for key in ["views", "noprior", "noobl", "nomem", "sigmoid", "nols", "norestart"]:
            d = results / ABLATION / f"abl_{key}_{ds}"
            if not (d / ds / "folds.csv").exists():
                continue
            r = runlevel(d, ds, 42)
            if key == "views":
                for m in ["PcMGSA", "MGSA"]:
                    x = r[r.method == m].copy()
                    x["variant"] = f"views:{m}"
                    rows.append(x)
            else:
                r = r.copy()
                r["variant"] = key
                rows.append(r)
    return pd.concat(rows)


def _star(p):
    return "$^{*}$" if (p == p and p < 0.05) else ""


def build(results: Path, out: Path) -> list[Path]:
    tables, figs, summary = ensure_dirs(out)
    A = ablation_table(results)
    A.to_csv(summary / "runlevel_ablation.csv", index=False)
    rb = A[A.kernel == "rbf"]
    vk = [v for v, _ in VARIANTS if (rb.variant == v).any()]
    lab = dict(VARIANTS)
    full = rb[rb.variant == "full"].set_index(["dataset", "seed"])
    rows = []
    for v in vk:
        x = rb[rb.variant == v].set_index(["dataset", "seed"])
        common = x.index.intersection(full.index)
        r = {"variant": v, "n": len(common)}
        for meas in ["cv_accuracy", "test_accuracy", "test_fpr", "test_auc", "n_selected", "runtime"]:
            r[meas] = x.loc[common, meas].mean()
            if v != "full":
                r["d_" + meas] = (x.loc[common, meas] - full.loc[common, meas]).mean()
                r["p_" + meas] = stats.wilcoxon(x.loc[common, meas], full.loc[common, meas], zero_method="zsplit")
        per = x.loc[common].groupby(level=0)["cv_accuracy"].mean()
        for ds in DS:
            if ds in per.index:
                r["cv_" + ds] = per[ds]
        rows.append(r)
    T = pd.DataFrame(rows).set_index("variant")
    for meas in ["cv_accuracy", "test_accuracy", "test_fpr"]:
        ps = T["p_" + meas].dropna()
        T.loc[ps.index, "ph_" + meas] = stats.holm(ps.values)
    T.to_csv(summary / "ablation_summary.csv")
    dsets = [d for d in DS if "cv_" + d in T.columns]
    rk = T[["cv_" + d for d in dsets]].rank(ascending=False).mean(axis=1)

    S, P = [], []
    for v in vk:
        r = T.loc[v]
        nm = ("\\textbf{" + lab[v] + "}") if v == "full" else lab[v]
        if v == "full":
            S.append(f"{nm} & {r.cv_accuracy:.2f} & -- & {r.test_accuracy:.2f} & -- & {r.test_fpr:.2f} & -- & "
                     f"{r.n_selected:.1f} & -- & {r.runtime:.1f} & -- \\\\ \\midrule")
        else:
            S.append(f"{nm} & {r.cv_accuracy:.2f} & {r.d_cv_accuracy:+.2f}{_star(r.ph_cv_accuracy)} & "
                     f"{r.test_accuracy:.2f} & {r.d_test_accuracy:+.2f}{_star(r.ph_test_accuracy)} & "
                     f"{r.test_fpr:.2f} & {r.d_test_fpr:+.2f}{_star(r.ph_test_fpr)} & {r.n_selected:.1f} & "
                     f"{r.d_n_selected:+.1f} & {r.runtime:.1f} & {r.d_runtime:+.1f} \\\\")
        P.append(nm + " & " + " & ".join(f"{r['cv_' + d]:.2f}" for d in dsets) + f" & {rk[v]:.2f} \\\\"
                 + (" \\midrule" if v == "full" else ""))
    (tables / "ablation.tex").write_text(
        r"""\begin{table*}[!t]\centering\caption{Ablation study (SVM-RBF, five runs per variant, seeds 42--46, all seven datasets). Means over the 35 (dataset, run) results of CV accuracy, held-out accuracy and held-out FPR (\%), number of selected columns $|s|$ and runtime (s), with the paired difference $\Delta$ from the full model. $^{*}$: significant under a Wilcoxon signed-rank test over the 35 pairs with Holm correction over the eight variants (accuracy and FPR only). Runtimes carry some machine noise. Per-dataset CV accuracies are given in Table~\ref{tab:ablation-ds}.}\label{tab:ablation}
\resizebox{\textwidth}{!}{\begin{tabular}{lcccccccccc}\toprule
 & \multicolumn{2}{c}{CV accuracy} & \multicolumn{2}{c}{Held-out accuracy} & \multicolumn{2}{c}{Held-out FPR} & \multicolumn{2}{c}{Columns $|s|$} & \multicolumn{2}{c}{Runtime (s)} \\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}\cmidrule(lr){8-9}\cmidrule(lr){10-11}
Variant & Mean & $\Delta$ & Mean & $\Delta$ & Mean & $\Delta$ & Mean & $\Delta$ & Mean & $\Delta$ \\ \midrule
""" + "\n".join(S) + "\n\\bottomrule\n\\end{tabular}}\n\\end{table*}\n")
    (tables / "ablation_ds.tex").write_text(
        r"""\begin{table*}[!t]\centering\caption{Ablation study: cross-validated accuracy (\%) of each variant per dataset (SVM-RBF, mean of five runs) and average rank across datasets (1 = best).}\label{tab:ablation-ds}
\resizebox{\textwidth}{!}{\begin{tabular}{l""" + "c" * len(dsets) + r"""c}\toprule
Variant & """ + " & ".join(DN[d] for d in dsets) + r""" & Rank \\ \midrule
""" + "\n".join(P) + "\n\\bottomrule\n\\end{tabular}}\n\\end{table*}\n")

    # Figure: change in CV accuracy per variant (bars: mean over datasets; dots: datasets)
    plt = mpl()
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    vv = [v for v in vk if v != "full"]
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    for i, v in enumerate(vv):
        x = rb[rb.variant == v].set_index(["dataset", "seed"])
        common = x.index.intersection(full.index)
        d = (x.loc[common, "cv_accuracy"] - full.loc[common, "cv_accuracy"]).groupby(level=0).mean()
        m = d.mean()
        ax.barh(i, m, color=BLUE if m >= 0 else ORANGE, height=0.6, edgecolor="white")
        ax.scatter(d.values, [i] * len(d), s=14, color=INK, zorder=3, alpha=0.75)
    ax.axvline(0, color=AX, lw=1)
    ax.set_yticks(range(len(vv)))
    ax.set_yticklabels([lab[v].replace("$c=0$", "c = 0").replace("$", "") for v in vv])
    ax.invert_yaxis()
    ax.set_xlabel("Change in CV accuracy vs full DMGSA (percentage points)", color=INK2)
    ax.grid(axis="x", color=GRID, lw=0.6)
    ax.set_axisbelow(True)
    for sp in ["top", "right", "left"]:
        ax.spines[sp].set_visible(False)
    ax.tick_params(length=0, colors=INK2)
    ax.legend(handles=[Patch(color=ORANGE, label="mean over datasets (worse)"),
                       Patch(color=BLUE, label="mean over datasets (better)"),
                       Line2D([], [], marker="o", ls="", color=INK, label="one dataset (5-run mean)")],
              frameon=False, fontsize=7.5, loc="lower left")
    plt.tight_layout()
    plt.savefig(figs / "ablation.pdf", bbox_inches="tight")
    plt.close(fig)
    return [summary / "runlevel_ablation.csv", summary / "ablation_summary.csv", tables / "ablation.tex",
            tables / "ablation_ds.tex", figs / "ablation.pdf"]
