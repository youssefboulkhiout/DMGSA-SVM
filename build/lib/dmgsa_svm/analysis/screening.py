"""Screening study: fourteen methods, seven datasets, two runs (seeds 42-43).

Reads ``results/screening/<dataset>/`` and writes

* ``summary/per_run.csv``       run-level records of every method, kernel and run
* ``summary/summary.json``      mean over datasets and average rank per measure (+ Nemenyi CD)
* ``summary/dmgsa_composition.csv``  raw / kPCA columns kept by DMGSA in each run
* ``tables/screening_<measure>.csv``  per-dataset mean and std over the two runs, mean over
  datasets and average rank (Tables cvacc, cvdetail, testacc, testfpr, testauc, S1-S4)
* ``tables/kernels.csv``, ``views.csv``, ``stagnation.csv``, ``overall.csv``
* ``tables/wilcoxon.tex``, ``bayes.tex``, ``nbtest.tex`` (and the same as CSV)

``per_run.csv``, ``summary.json`` and ``dmgsa_composition.csv`` are the inputs of
``scripts/make_tikz_figures.py``, which draws the screening figures of the paper.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from .. import stats
from .common import DN, DS, METHODS14, SCREENING, ensure_dirs, runlevel

# (column, key in summary.json, label, higher is better)
MEASURES = [("cv_accuracy", "cv_acc", "CV acc.", True), ("test_accuracy", "ho_acc", "Test acc.", True),
            ("test_dr", "ho_dr", "Test DR", True), ("test_fpr", "ho_fpr", "Test FPR", False),
            ("test_f1", "ho_f1", "Test F1", True), ("test_auc", "ho_auc", "Test AUC", True)]
EXTRA = [("n_selected", "size", "Size", False), ("runtime", "rt", "Time", False)]
# cross-validated detail measures (Table cvdetail)
CV_DETAIL = [("cv_dr", "cv_dr", "CV DR", True), ("cv_fpr", "cv_fpr", "CV FPR", False),
             ("cv_f1", "cv_f1", "CV F1", True), ("cv_auc", "cv_auc", "CV AUC", True)]
COMPETITORS = METHODS14[1:]


def per_run(results: Path) -> pd.DataFrame:
    rows = [runlevel(results / SCREENING, ds, 42) for ds in DS if (results / SCREENING / ds).is_dir()]
    return pd.concat(rows, ignore_index=True)


def _pivot(R: pd.DataFrame, col: str, kernel: str = "rbf") -> pd.DataFrame:
    # rounded to 1e-8 so that exact ties (equal accuracies) share the mean rank despite float noise
    t = R[R.kernel == kernel].groupby(["dataset", "method"])[col].mean().unstack().round(8)
    return t.loc[[d for d in DS if d in t.index], [m for m in METHODS14 if m in t.columns]]


def _search_dynamics(results: Path) -> pd.DataFrame:
    """Scale-free statistics of the best-so-far curves: number of improvements, iteration of
    the last improvement, and share (%) of the total gain obtained after iteration 25."""
    rows = []
    for ds in DS:
        f = results / SCREENING / ds / "curves.csv"
        if not f.exists():
            continue
        C = pd.read_csv(f)
        for (m, run), g in C.groupby(["method", "run"]):
            c = g.sort_values("iteration").best_fitness.to_numpy()
            up = np.flatnonzero(np.diff(c) > 1e-12) + 1
            total = c[-1] - c[0]
            late = (c[-1] - c[min(25, len(c) - 1)]) / total * 100 if total > 0 else 0.0
            rows.append({"dataset": ds, "method": m, "run": run, "gains": len(up),
                         "last_gain": int(up[-1]) if len(up) else 0, "late_share": late})
    return pd.DataFrame(rows)


def build(results: Path, out: Path) -> list[Path]:
    tables, _, summary = ensure_dirs(out)
    written = []
    R = per_run(results)
    R.to_csv(summary / "per_run.csv", index=False)
    written.append(summary / "per_run.csv")
    n_ds = R.dataset.nunique()

    # per-dataset tables: mean and std over runs, mean over datasets and average rank (SVM-RBF)
    summ: dict = {}
    for col, key, label, higher in MEASURES + EXTRA + CV_DETAIL:
        t = _pivot(R, col)
        sd = R[R.kernel == "rbf"].groupby(["dataset", "method"])[col].std(ddof=1).unstack().reindex_like(t)
        rk = t.rank(axis=1, ascending=not higher, method="average").mean()
        summ[key] = {"mean": t.mean().to_dict(), "rank": rk.to_dict()}
        tab = pd.DataFrame({m: [f"{t.loc[d, m]:.2f} ± {sd.loc[d, m]:.2f}" for d in t.index] for m in t.columns},
                           index=t.index).T
        tab["Mean"] = t.mean().map("{:.2f}".format)
        tab["Avg. rank"] = rk.map("{:.2f}".format)
        tab.index.name = "method"
        tab.to_csv(tables / f"screening_{col}.csv")
        written.append(tables / f"screening_{col}.csv")
    summ["CD"] = stats.nemenyi_cd(len(COMPETITORS) + 1, n_ds)
    (summary / "summary.json").write_text(json.dumps(summ, indent=1))
    written.append(summary / "summary.json")

    # overall ranking (mean of the six quality-measure ranks)
    ov = pd.DataFrame({label: pd.Series(summ[key]["rank"]) for _, key, label, _ in MEASURES + EXTRA})
    ov.insert(0, "Overall", ov[[label for _, _, label, _ in MEASURES]].mean(axis=1))
    ov = ov.sort_values("Overall").round(2)
    ov.insert(0, "Place", range(1, len(ov) + 1))
    ov.index.name = "method"
    ov.to_csv(tables / "overall.csv")
    written.append(tables / "overall.csv")

    # CV accuracy per kernel: mean over datasets (average rank)
    kt = {}
    for k, name in [("rbf", "SVM-RBF"), ("poly", "SVM-Poly"), ("linear", "SVM-Linear")]:
        t = _pivot(R, "cv_accuracy", k)
        rk = t.rank(axis=1, ascending=False).mean()
        kt[name] = [f"{t[m].mean():.2f} ({rk[m]:.1f})" for m in t.columns]
    pd.DataFrame(kt, index=pd.Index(_pivot(R, "cv_accuracy").columns, name="method")).to_csv(tables / "kernels.csv")
    written.append(tables / "kernels.csv")

    # composition of the DMGSA subsets (raw attributes | kPCA components)
    comp = []
    for ds in DS:
        f = results / SCREENING / ds / "selections.json"
        if not f.exists():
            continue
        for s in json.loads(f.read_text()):
            if s["method"] == "DMGSA":
                d = s["dim"] // 2
                sel = np.asarray(s["selected"])
                comp.append({"dataset": ds, "run": s["run"], "raw": int((sel < d).sum()),
                             "kpca": int((sel >= d).sum()), "D": s["dim"]})
    C = pd.DataFrame(comp)
    C.to_csv(summary / "dmgsa_composition.csv", index=False)
    C.pivot(index="dataset", columns="run", values=["raw", "kpca"]).loc[[d for d in DS if d in set(C.dataset)]] \
        .to_csv(tables / "views.csv")
    written += [summary / "dmgsa_composition.csv", tables / "views.csv"]

    # search dynamics
    dyn = _search_dynamics(results)
    st = dyn.groupby("method").agg(last_gain_mean=("last_gain", "mean"), last_gain_median=("last_gain", "median"),
                                   gains_mean=("gains", "mean"), gains_median=("gains", "median"),
                                   late_share_mean=("late_share", "mean"),
                                   late_share_median=("late_share", "median")).reindex(METHODS14).round(1)
    P = dyn.pivot_table(index=["dataset", "run"], columns="method", values=["last_gain", "late_share"])
    st["p_last_gain_vs_DMGSA"] = [np.nan if m == "DMGSA" else stats.wilcoxon(P["last_gain"]["DMGSA"], P["last_gain"][m])
                                  for m in st.index]
    st["p_late_share_vs_DMGSA"] = [np.nan if m == "DMGSA" else stats.wilcoxon(P["late_share"]["DMGSA"], P["late_share"][m])
                                   for m in st.index]
    st.to_csv(tables / "stagnation.csv")
    written.append(tables / "stagnation.csv")

    # Holm-corrected Wilcoxon tests of DMGSA against every competitor (14 paired run-level observations)
    rb = R[R.kernel == "rbf"]
    wrows = []
    for col, _, label, higher in [MEASURES[0], MEASURES[1], MEASURES[5], MEASURES[3]]:
        P = rb.pivot_table(index=["dataset", "run"], columns="method", values=col)
        ps = []
        for m in COMPETITORS:
            d = (P["DMGSA"] - P[m]) * (1 if higher else -1)
            ps.append(stats.wilcoxon(P["DMGSA"], P[m], zero_method="pratt"))
            wrows.append({"measure": col, "vs": m, "wins": int((d > 0).sum()), "losses": int((d < 0).sum()),
                          "delta": d.mean(), "p": ps[-1]})
        for r, ph in zip(wrows[-len(COMPETITORS):], stats.holm(ps)):
            r["p_holm"] = ph
    W = pd.DataFrame(wrows)
    W.to_csv(tables / "wilcoxon.csv", index=False)
    lines = []
    for m in COMPETITORS:
        cells = []
        for col in ["cv_accuracy", "test_accuracy", "test_auc", "test_fpr"]:
            r = W[(W.measure == col) & (W.vs == m)].iloc[0]
            p = f"\\textbf{{{r.p_holm:.3f}}}" if r.p_holm < 0.05 else f"{r.p_holm:.3f}"
            cells.append(f"{r.wins}/{r.losses} & {r.delta:+.2f} & {p}")
        lines.append(f"{m} & " + " & ".join(cells) + "\\\\")
    (tables / "wilcoxon.tex").write_text(
        "\\begin{tabular}{lrrrrrrrrrrrr}\n\\toprule\n"
        "& \\multicolumn{3}{c}{CV accuracy} & \\multicolumn{3}{c}{Held-out accuracy} & \\multicolumn{3}{c}{Held-out AUC} & \\multicolumn{3}{c}{Held-out FPR}\\\\\n"
        "\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}\\cmidrule(lr){8-10}\\cmidrule(lr){11-13}\n"
        "vs. " + "& W/L & $\\bar\\Delta$ & $p_{H}$ " * 4 + "\\\\\n\\midrule\n" + "\n".join(lines)
        + "\n\\bottomrule\n\\end{tabular}\n")
    written += [tables / "wilcoxon.csv", tables / "wilcoxon.tex"]

    # Bayesian signed-rank test, ROPE +-0.5 points
    brows, lines = [], []
    for m in COMPETITORS:
        cells = []
        for col, higher in [("cv_accuracy", True), ("test_accuracy", True), ("test_auc", True), ("test_fpr", False)]:
            P = rb.pivot_table(index=["dataset", "run"], columns="method", values=col)
            x, y = (P["DMGSA"], P[m]) if higher else (P[m], P["DMGSA"])
            pb, pe, pw = stats.bayesian_signed_rank(x.values, y.values, rope=0.5)
            brows.append({"measure": col, "vs": m, "p_better": pb, "p_equivalent": pe, "p_worse": pw})
            cells.append(" / ".join(f"\\textbf{{{v:.3f}}}" if v >= 0.95 else f"{v:.3f}" for v in (pb, pe, pw)))
        lines.append(f"{m} & " + " & ".join(cells) + "\\\\")
    pd.DataFrame(brows).to_csv(tables / "bayes.csv", index=False)
    (tables / "bayes.tex").write_text(
        "\\begin{tabular}{lcccc}\n\\toprule\nvs. & CV accuracy & Held-out accuracy & Held-out AUC & Held-out FPR\\\\\n"
        "\\midrule\n" + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n")
    written += [tables / "bayes.csv", tables / "bayes.tex"]

    # Nadeau-Bengio corrected resampled t-test on the 20 fold-level CV accuracies per dataset
    nrows, lines = [], []
    for ds in DS:
        f = results / SCREENING / ds / "folds.csv"
        if not f.exists():
            continue
        F = pd.read_csv(f)
        P = F[F.kernel == "rbf"].pivot_table(index=["run", "fold"], columns="method", values="accuracy") * 100
        k = F.fold.nunique()
        cells = []
        for m in ["PcGSA", "GWO", "GA", "PSO"]:
            delta, p = stats.corrected_resampled_ttest(P["DMGSA"], P[m], 1 / (k - 1))
            nrows.append({"dataset": ds, "vs": m, "delta": delta, "p": p})
            cells.append(f"{delta:+.2f} & " + (f"\\textbf{{{p:.3f}}}" if p < 0.05 else f"{p:.3f}"))
        lines.append(f"{DN[ds]} & " + " & ".join(cells) + " \\\\")
    pd.DataFrame(nrows).to_csv(tables / "nbtest.csv", index=False)
    (tables / "nbtest.tex").write_text(
        "\\begin{tabular}{lrrrrrrrr}\n\\toprule\n& \\multicolumn{2}{c}{vs PcGSA} & \\multicolumn{2}{c}{vs GWO} & "
        "\\multicolumn{2}{c}{vs GA} & \\multicolumn{2}{c}{vs PSO} \\\\\n"
        "\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}\\cmidrule(lr){8-9}\n"
        "Dataset & $\\Delta$ & $p$ & $\\Delta$ & $p$ & $\\Delta$ & $p$ & $\\Delta$ & $p$ \\\\ \\midrule\n"
        + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n")
    written += [tables / "nbtest.csv", tables / "nbtest.tex"]
    return written
