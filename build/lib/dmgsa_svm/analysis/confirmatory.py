"""Confirmatory study: ten runs (seeds 42-51) of DMGSA, PcGSA, GWO and GA.

Seeds 42-43 come from the screening study, seeds 44-51 from ``results/confirmatory/main_<dataset>``.
Produces Tables tenruns / wilcoxon10 / friedman10 / kernels10 and the ten-run box plots.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .. import stats
from .common import (BLUE, CONFIRMATORY, DN, DS, GRID, INK, INK2, M4, ORANGE, PURPLE, SCREENING, AQUA,
                     ensure_dirs, mpl, runlevel)

COL = {"DMGSA": BLUE, "PcGSA": ORANGE, "GWO": AQUA, "GA": PURPLE}


def main_table(results: Path) -> pd.DataFrame:
    """Run-level records of the four methods over the ten seeds."""
    rows = []
    for ds in DS:
        if (results / SCREENING / ds).is_dir():
            rows.append(runlevel(results / SCREENING, ds, 42, M4))
        extra = results / CONFIRMATORY / f"main_{ds}"
        if (extra / ds / "folds.csv").exists():
            rows.append(runlevel(extra, ds, 44, M4))
    return pd.concat(rows)


def _fmt(m, s, bold):
    t = f"{m:.2f} $\\pm$ {s:.2f}"
    return f"\\textbf{{{t}}}" if bold else t


def build(results: Path, out: Path) -> list[Path]:
    tables, figs, summary = ensure_dirs(out)
    R = main_table(results)
    R.to_csv(summary / "runlevel_main.csv", index=False)
    rb = R[R.kernel == "rbf"]
    dsets = [d for d in DS if (rb.dataset == d).any()]
    written = [summary / "runlevel_main.csv"]

    # mean +- sd over runs, four methods, four measures
    lines = []
    for meas, lab, low in [("cv_accuracy", "CV accuracy", False), ("test_accuracy", "Held-out accuracy", False),
                           ("test_fpr", "Held-out FPR", True), ("test_auc", "Held-out AUC", False)]:
        lines.append(f"\\multicolumn{{5}}{{l}}{{\\textit{{{lab} (\\%)}}}} \\\\")
        for ds in dsets:
            g = rb[rb.dataset == ds].groupby("method")[meas]
            mu, sd = g.mean(), g.std(ddof=1)
            best = mu.min() if low else mu.max()
            lines.append(DN[ds] + " & " + " & ".join(_fmt(mu[m], sd[m], abs(mu[m] - best) < 1e-9) for m in M4) + r" \\")
        lines.append(r"\midrule")
    lines = lines[:-1]
    tex = (r"\begin{table*}[!t]\centering\caption{Results over ten independent runs (seeds 42--51) for DMGSA and the three strongest competitors of the screening study, SVM-RBF. Mean $\pm$ standard deviation; best mean per row in bold.}\label{tab:tenruns}"
           "\n\\resizebox{\\textwidth}{!}{\\begin{tabular}{lcccc}\n\\toprule\nDataset & " + " & ".join(M4) + r" \\ \midrule" + "\n"
           + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}}\n\\end{table*}\n")
    (tables / "tenruns.tex").write_text(tex)
    written.append(tables / "tenruns.tex")

    # Wilcoxon (run-level, paired by seed) + Holm + A12
    rows = []
    for meas, low in [("cv_accuracy", False), ("test_accuracy", False), ("test_fpr", True), ("test_auc", False)]:
        for ds in dsets:
            P = rb[rb.dataset == ds].pivot(index="seed", columns="method", values=meas)
            for m in ["PcGSA", "GWO", "GA"]:
                x, y = P["DMGSA"].values, P[m].values
                p = stats.wilcoxon(x, y, zero_method="zsplit")
                a = stats.a12(y, x) if low else stats.a12(x, y)   # A > 0.5 favours DMGSA
                rows.append(dict(meas=meas, ds=ds, comp=m, delta=(x - y).mean(), p=p, a12=a))
    W = pd.DataFrame(rows)
    W["p_holm"] = W.groupby("meas")["p"].transform(lambda s: stats.holm(s.values))
    W.to_csv(summary / "wilcoxon_tenruns.csv", index=False)
    written.append(summary / "wilcoxon_tenruns.csv")

    def cell(r, low):
        sig = r.p_holm < 0.05
        fav = (r.delta < 0) if low else (r.delta > 0)
        mark = ("$\\blacktriangle$" if fav else "$\\blacktriangledown$") if sig else "$\\circ$"
        return f"{r.delta:+.2f} & {r.a12:.2f} & {mark}"

    lines = []
    for meas, lab, low in [("cv_accuracy", "CV accuracy", False), ("test_accuracy", "Held-out accuracy", False),
                           ("test_fpr", "Held-out FPR", True)]:
        lines.append(f"\\multicolumn{{10}}{{l}}{{\\textit{{{lab}}}}} \\\\")
        for ds in dsets:
            s = W[(W.meas == meas) & (W.ds == ds)].set_index("comp")
            lines.append(DN[ds] + " & " + " & ".join(cell(s.loc[m], low) for m in ["PcGSA", "GWO", "GA"]) + r" \\")
        wins = W[(W.meas == meas) & (W.p_holm < 0.05)]
        fav = (wins.delta < 0) if low else (wins.delta > 0)
        lines.append(f"\\multicolumn{{10}}{{r}}{{\\footnotesize significant wins / losses of DMGSA: {int(fav.sum())} / "
                     f"{int((~fav).sum())} out of {len(W[W.meas == meas])}}} \\\\")
        lines.append(r"\midrule")
    lines = lines[:-1]
    tex = (r"\begin{table*}[!t]\centering\caption{Pairwise comparison of DMGSA with each competitor over ten runs (SVM-RBF). $\Delta$: mean paired difference in percentage points (DMGSA minus competitor); $A_{12}$: Vargha--Delaney effect size, the probability that a DMGSA run is better than a competitor run (0.5 = no effect, $\geq$0.71 large); symbols give the outcome of the two-sided Wilcoxon signed-rank test after Holm correction over the 21 tests of each measure: $\blacktriangle$ DMGSA significantly better, $\blacktriangledown$ significantly worse, $\circ$ no significant difference ($\alpha=0.05$).}\label{tab:wilcoxon10}"
           "\n\\resizebox{\\textwidth}{!}{\\begin{tabular}{l" + "rcc" * 3 + "}\n\\toprule\n & \\multicolumn{3}{c}{vs PcGSA} & \\multicolumn{3}{c}{vs GWO} & \\multicolumn{3}{c}{vs GA} \\\\\n\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}\nDataset"
           + " & $\\Delta$ & $A_{12}$ & " * 3 + r" \\ \midrule" + "\n" + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}}\n\\end{table*}\n")
    (tables / "wilcoxon10.tex").write_text(tex)
    written.append(tables / "wilcoxon10.tex")

    # Friedman over datasets (k = 4) on ten-run means
    fr_lines = []
    for meas, lab, low in [("cv_accuracy", "CV accuracy", False), ("test_accuracy", "Held-out accuracy", False),
                           ("test_fpr", "Held-out FPR", True), ("test_auc", "Held-out AUC", False),
                           ("runtime", "Runtime", True)]:
        T = rb.groupby(["dataset", "method"])[meas].mean().unstack().loc[dsets, M4]
        rk = T.rank(axis=1, ascending=low).mean()
        chi, p = stats.friedman(T.values)
        fr_lines.append((lab, rk, chi, p))
    cd4 = stats.nemenyi_cd(4, len(dsets))
    lines = [f"{lab} & " + " & ".join(f"{rk[m]:.2f}" for m in M4) + f" & {chi:.2f} & {p:.3g} \\\\"
             for lab, rk, chi, p in fr_lines]
    tex = (r"\begin{table}[!t]\centering\caption{Average ranks over the seven datasets of the ten-run means (1 = best) and Friedman test ($k=4$). The Nemenyi critical difference is "
           + f"{cd4:.2f}" + r" ranks.}\label{tab:friedman10}"
           "\n\\small\\begin{tabular}{lccccrr}\n\\toprule\nMeasure & " + " & ".join(M4) + r" & $\chi^2_F$ & $p$ \\ \midrule"
           + "\n" + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n")
    (tables / "friedman10.tex").write_text(tex)
    written.append(tables / "friedman10.tex")

    # CV accuracy per kernel over ten runs
    lines = []
    for k, kn in [("rbf", "SVM-RBF"), ("poly", "SVM-Poly"), ("linear", "SVM-Linear")]:
        T = R[R.kernel == k].groupby(["dataset", "method"])["cv_accuracy"].mean().unstack().loc[dsets, M4]
        mu, rk = T.mean(), T.rank(axis=1, ascending=False).mean()
        bm = mu.max()
        lines.append(kn + " & " + " & ".join((f"\\textbf{{{mu[m]:.2f}}} ({rk[m]:.2f})" if abs(mu[m] - bm) < 1e-9
                                             else f"{mu[m]:.2f} ({rk[m]:.2f})") for m in M4) + r" \\")
    tex = (r"\begin{table}[!t]\centering\caption{Cross-validated accuracy (\%) over ten runs, averaged over the seven datasets, for each SVM kernel (average rank in parentheses). Subsets are always selected with the RBF-based fitness.}\label{tab:kernels10}"
           "\n\\small\\begin{tabular}{lcccc}\n\\toprule\nKernel & " + " & ".join(M4) + r" \\ \midrule" + "\n"
           + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n")
    (tables / "kernels10.tex").write_text(tex)
    written.append(tables / "kernels10.tex")

    # Figure: box plots of the ten-run CV and held-out accuracy
    plt = mpl()
    fig, axes = plt.subplots(2, len(dsets), figsize=(12, 4.6), squeeze=False)
    for j, ds in enumerate(dsets):
        for i, (meas, lab) in enumerate([("cv_accuracy", "CV acc. (%)"), ("test_accuracy", "Held-out acc. (%)")]):
            ax = axes[i][j]
            data = [rb[(rb.dataset == ds) & (rb.method == m)][meas].values for m in M4]
            bp = ax.boxplot(data, patch_artist=True, widths=0.6, medianprops={"color": INK, "lw": 1.4},
                            flierprops={"markersize": 3})
            for patch, m in zip(bp["boxes"], M4):
                patch.set_facecolor(COL[m])
                patch.set_edgecolor("white")
            ax.set_xticks(range(1, 5))
            ax.set_xticklabels(M4 if i == 1 else ["", "", "", ""], rotation=45, fontsize=7)
            if i == 0:
                ax.set_title(DN[ds].replace("\\_", "_"), fontsize=8.5, color=INK)
            if j == 0:
                ax.set_ylabel(lab, color=INK2)
            ax.grid(axis="y", color=GRID, lw=0.6)
            ax.set_axisbelow(True)
            for sp in ["top", "right"]:
                ax.spines[sp].set_visible(False)
            ax.tick_params(labelsize=7, colors=INK2)
    plt.tight_layout()
    plt.savefig(figs / "tenruns_boxplots.pdf", bbox_inches="tight")
    plt.close(fig)
    written.append(figs / "tenruns_boxplots.pdf")
    return written
