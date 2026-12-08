"""Turn the raw records of a run directory into ``report.md``, CSV summaries and figures."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .config import ExperimentConfig


PCT = ["accuracy", "dr", "fpr", "fnr", "precision", "f1", "auc"]
LABEL = {"accuracy": "Acc", "dr": "DR", "fpr": "FPR", "fnr": "FNR", "precision": "Prec", "f1": "F1", "auc": "AUC"}
KERNEL = {"rbf": "SVM-R", "poly": "SVM-P", "linear": "SVM-L"}
DS_NAME = {"nsl_kdd": "NSL-KDD", "kdd99": "KDD CUP 99", "cicids2017": "CIC-IDS2017"}
# Fixed categorical order (validated default palette): identity never depends on rank.
PALETTE = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
ORDER = ["DMGSA", "PcGSA", "GSA", "PSO", "BBA", "GWO", "GA", "WOA", "HHO", "SCA", "SSA", "DE", "CS", "FA"]


def _style(method: str) -> dict:
    """Fixed colour per method (never by rank); methods past the 8 palette slots reuse a hue
    with a dashed line, so identity is never carried by colour alone."""
    if method not in ORDER and method.startswith("Pc") and method[2:] in ORDER:
        base = _style(method[2:])            # kPCA variant: its optimiser's colour, dotted
        return {"color": base["color"], "ls": ":"}
    k = ORDER.index(method) if method in ORDER else 0
    return {"color": PALETTE[k % 8], "ls": "-" if k < 8 else "--"}


def cv_summary(folds: pd.DataFrame) -> pd.DataFrame:
    """Mean over folds per run, then mean and std over runs (in %)."""
    cols = [c for c in PCT if c in folds]
    per_run = folds.groupby(["method", "kernel", "run"])[cols].mean() * 100
    agg = per_run.groupby(["method", "kernel"]).agg(["mean", "std"])
    return agg


def _cell(mean: float, std: float | None = None) -> str:
    s = f"{mean:.2f}"
    if std is not None and std == std and std > 0:
        s += f" ±{std:.2f}"
    return s


def dataset_section(name: str, res, cfg: ExperimentConfig) -> list[str]:
    lines = [f"## {DS_NAME.get(name, name)}", ""]
    methods = [m for m in cfg.methods if m in set(res.folds["method"])]
    agg = cv_summary(res.folds)
    lines += [f"### {cfg.cv_folds}-fold CV on the training subset, mean ±std over {cfg.n_runs} run(s)", ""]
    header = "| Kernel | Method | " + " | ".join(LABEL[m] for m in PCT) + " |"
    lines += [header, "|" + "---|" * (len(PCT) + 2)]
    for kernel in cfg.svm.eval_kernels:
        for m in methods:
            if (m, kernel) not in agg.index:
                continue
            row = agg.loc[(m, kernel)]
            cells = []
            for met in PCT:
                if (met, "mean") not in row:
                    cells.append("–")
                    continue
                cells.append(_cell(row[(met, "mean")], row[(met, "std")]))
            lines.append(f"| {KERNEL.get(kernel, kernel)} | {m} | " + " | ".join(cells) + " |")
    lines.append("")

    h = res.holdout
    g = h.groupby(["method", "kernel"])
    tab = pd.DataFrame({
        "n_selected": g["n_selected"].mean(), "dim": g["dim"].first(),
        "train_acc": g["train_acc"].mean() * 100, "test_acc": g["test_accuracy"].mean() * 100,
        "test_dr": g["test_dr"].mean() * 100, "test_fpr": g["test_fpr"].mean() * 100,
        "test_f1": g["test_f1"].mean() * 100, "test_auc": g["test_auc"].mean() * 100,
        "runtime": g["runtime"].mean(),
    })
    lines += ["### Held-out test subset (fit on the training subset)", "",
              "| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for kernel in cfg.svm.eval_kernels:
        for m in methods:
            if (m, kernel) not in tab.index:
                continue
            r = tab.loc[(m, kernel)]
            lines.append(
                f"| {KERNEL.get(kernel, kernel)} | {m} | {r.n_selected:.1f}/{int(r.dim)} | "
                f"{_cell(r.train_acc)} | {_cell(r.test_acc)} | "
                f"{r.test_dr:.2f} | {r.test_fpr:.2f} | {r.test_f1:.2f} | {r.test_auc:.2f} | "
                f"{_cell(r.runtime)} |")
    lines.append("")

    rbf = res.folds[res.folds.kernel == "rbf"]
    if len(rbf):
        fw = rbf.groupby(["method", "fold"])[["dr", "fpr", "fnr"]].mean().mul(100)
        folds = sorted(rbf.fold.unique())
        lines += ["### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)", "",
                  "| Method | Metric | " + " | ".join(f"F{f}" for f in folds) + " |",
                  "|---|---|" + "---|" * len(folds)]
        for m in methods:
            for met in ("dr", "fpr", "fnr"):
                vals = [fw.loc[(m, f), met] for f in folds]
                lines.append(f"| {m} | {met.upper()} | " + " | ".join(f"{v:.2f}" for v in vals) + " |")
        lines.append("")
    lines += [f"![convergence]({name}/convergence.png)", f"![dr boxplot]({name}/dr_boxplot.png)",
              f"![roc]({name}/roc.png)", ""]
    return lines


def plot_dataset(name: str, res, out: Path) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:  # plots are optional
        return
    methods = list(dict.fromkeys(res.curves["method"]))
    title = DS_NAME.get(name, name)
    style = {"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666",
             "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666",
             "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.8, "font.size": 10}
    with plt.rc_context(style):
        fig, ax = plt.subplots(figsize=(8, 4.8))
        mean_curve = res.curves.groupby(["method", "iteration"])["best_fitness"].mean()
        for m in methods:
            c = mean_curve.loc[m]
            st = _style(m)
            ax.plot(c.index, c.values, lw=2, color=st["color"], ls=st["ls"], label=m)
        ax.set(xlabel="Iteration", ylabel="Best-so-far fitness",
               title=f"Convergence on {title} (mean over runs)")
        ax.legend(frameon=False, ncol=7, fontsize=8, loc="upper center", bbox_to_anchor=(0.5, -0.16))
        fig.tight_layout()
        fig.savefig(out / "convergence.png", dpi=150)
        plt.close(fig)

        rbf = res.folds[res.folds.kernel == "rbf"]
        fig, ax = plt.subplots(figsize=(7, 4.2))
        data = [rbf[rbf.method == m]["dr"].values * 100 for m in methods]
        bp = ax.boxplot(data, patch_artist=True, widths=0.55, medianprops={"color": "#191919", "lw": 2})
        ax.set_xticks(range(1, len(methods) + 1), methods)
        for patch, m in zip(bp["boxes"], methods):
            st = _style(m)
            patch.set(facecolor=st["color"], alpha=0.85, edgecolor="#ffffff", linewidth=2,
                      hatch={"-": None, "--": "//", ":": ".."}[st["ls"]])
        ax.set(ylabel="Detection rate (%)", title=f"Per-fold detection rate, SVM-RBF, {title}")
        fig.tight_layout()
        fig.savefig(out / "dr_boxplot.png", dpi=150)
        plt.close(fig)

        fig, ax = plt.subplots(figsize=(5.5, 5))
        for m in methods:
            r = res.roc.get(f"{m}|rbf")
            if r:
                st = _style(m)
                ax.plot(r["fpr"], r["tpr"], lw=2, color=st["color"], ls=st["ls"], label=m)
        ax.plot([0, 1], [0, 1], ls="--", lw=1, color="#9c9c9c")
        ax.set(xlabel="False-positive rate", ylabel="Detection rate (TPR)",
               title=f"ROC on held-out test, SVM-RBF, {title}")
        ax.legend(frameon=False, loc="lower right")
        fig.tight_layout()
        fig.savefig(out / "roc.png", dpi=150)
        plt.close(fig)


# --- cross-dataset summary ------------------------------------------------------------------
# (column in holdout.csv or CV metric, label, True = higher is better)
SUMMARY_METRICS = [("cv_accuracy", "CV accuracy (%)", True), ("test_accuracy", "Held-out accuracy (%)", True),
                   ("test_dr", "Held-out detection rate (%)", True), ("test_fpr", "Held-out FPR (%)", False),
                   ("test_f1", "Held-out F1 (%)", True), ("test_auc", "Held-out AUC (%)", True),
                   ("n_selected", "Features kept", False), ("runtime", "Runtime (s)", False)]


def summary_frame(results: dict, kernels=("rbf", "poly", "linear")) -> pd.DataFrame:
    """One row per dataset x method x kernel: mean over runs of the CV and held-out metrics."""
    rows = []
    for name, res in results.items():
        cv = res.folds.groupby(["method", "kernel", "run"])[[c for c in PCT if c in res.folds]].mean()
        cv = cv.groupby(["method", "kernel"]).mean()
        h = res.holdout.groupby(["method", "kernel"])
        hm = h[["test_accuracy", "test_dr", "test_fpr", "test_f1", "test_auc"]].mean()
        for (m, k), r in hm.iterrows():
            if k not in kernels:
                continue
            row = {"dataset": DS_NAME.get(name, name), "method": m, "kernel": k,
                   "n_selected": h["n_selected"].mean()[(m, k)], "dim": h["dim"].first()[(m, k)],
                   "runtime": h["runtime"].mean()[(m, k)]}
            row.update({c: 100 * r[c] for c in hm.columns})
            if (m, k) in cv.index:
                row.update({f"cv_{c}": 100 * cv.loc[(m, k), c] for c in cv.columns})
            rows.append(row)
    return pd.DataFrame(rows)


def _pivot(df: pd.DataFrame, metric: str, kernel: str, methods: list[str]) -> pd.DataFrame:
    t = df[df.kernel == kernel].pivot_table(index="dataset", columns="method", values=metric)
    t = t.reindex([d for d in dict.fromkeys(df.dataset) if d in t.index])   # keep run order
    return t[[m for m in methods if m in t.columns]]


# Nemenyi critical values q_0.05 for k = 2..20 compared methods (Demsar 2006, Table 5)
NEMENYI_Q05 = {2: 1.960, 3: 2.343, 4: 2.569, 5: 2.728, 6: 2.850, 7: 2.949, 8: 3.031, 9: 3.102, 10: 3.164,
               11: 3.219, 12: 3.268, 13: 3.313, 14: 3.354, 15: 3.391, 16: 3.426, 17: 3.458, 18: 3.489,
               19: 3.517, 20: 3.544}


def _ranks(t: pd.DataFrame, higher: bool) -> pd.DataFrame:
    return t.rank(axis=1, ascending=not higher, method="average")


def combined_section(results: dict, cfg: ExperimentConfig, run_dir: Path) -> list[str]:
    """Tables across all datasets: per-dataset values, mean, average rank, wins, Friedman test."""
    df = summary_frame(results, cfg.svm.eval_kernels)
    if df.empty:
        return []
    df.round(4).to_csv(run_dir / "summary_all_datasets.csv", index=False)
    methods = [m for m in cfg.methods if m in set(df.method)]
    lines = ["## All datasets together", "",
             f"{len(results)} datasets, {len(methods)} methods, {cfg.n_runs} run(s) each. "
             "Each cell is the mean over runs. **Bold** = best on that dataset. "
             "Average rank: 1 = best (ties share the mean rank). Raw numbers: `summary_all_datasets.csv`."]
    if any(d in results for d in ("nsl_kdd", "kdd99")):
        lines.append("Held-out values for NSL-KDD and KDD CUP 99 come from their official test files, which "
                     "contain attack types absent from training, so they are much lower than CV values.")
    lines.append("")
    rank_tab = {}
    for metric, label, higher in SUMMARY_METRICS:
        t = _pivot(df, metric, "rbf", methods)
        if t.empty:
            continue
        r = _ranks(t, higher)
        rank_tab[label] = r.mean()
        best = t.max(axis=1) if higher else t.min(axis=1)
        fmt = (lambda v: f"{v:.1f}") if metric in ("runtime", "n_selected") else (lambda v: f"{v:.2f}")
        lines += [f"### {label}, SVM-RBF", "", "| Dataset | " + " | ".join(t.columns) + " |",
                  "|---|" + "---|" * len(t.columns)]
        for ds, row in t.iterrows():
            cells = [("**" + fmt(v) + "**") if np.isclose(v, best[ds]) else fmt(v) for v in row.values]
            lines.append(f"| {ds} | " + " | ".join(cells) + " |")
        lines.append("| *Mean* | " + " | ".join(fmt(v) for v in t.mean().values) + " |")
        lines.append("| *Average rank* | " + " | ".join(f"{v:.2f}" for v in r.mean().values) + " |")
        lines.append("| *Wins* | " + " | ".join(str(int(v)) for v in (r == 1).sum().values) + " |")
        if len(t) >= 2 and t.shape[1] >= 3:
            try:
                from scipy.stats import friedmanchisquare
                stat, p = friedmanchisquare(*[t[c].values for c in t.columns])
                lines.append("")
                lines.append(f"Friedman test across datasets: chi2 = {stat:.2f}, p = {p:.3g}"
                             + (" (differences are significant at 5 %)." if p < 0.05 else
                                " (differences are not significant at 5 %)."))
                k, n = t.shape[1], t.shape[0]
                if p < 0.05 and k in NEMENYI_Q05:
                    cd = NEMENYI_Q05[k] * np.sqrt(k * (k + 1) / (6 * n))
                    ar = r.mean()
                    top = ar.idxmin()
                    worse = [m for m in ar.index if ar[m] - ar[top] > cd]
                    lines.append(f"Nemenyi post-hoc: critical difference = {cd:.2f} ranks. "
                                 f"{top} (rank {ar[top]:.2f}) is significantly better than "
                                 + (", ".join(worse) if worse else "no other method") + ".")
            except Exception:
                pass
        lines.append("")

    # CV accuracy for every kernel: mean over datasets and average rank
    lines += ["### CV accuracy per SVM kernel, mean over datasets (average rank)", "",
              "| Kernel | " + " | ".join(methods) + " |", "|---|" + "---|" * len(methods)]
    for k in cfg.svm.eval_kernels:
        t = _pivot(df, "cv_accuracy", k, methods)
        if t.empty:
            continue
        r = _ranks(t, True).mean()
        lines.append(f"| {KERNEL.get(k, k)} | " + " | ".join(
            f"{t[m].mean():.2f} ({r[m]:.1f})" if m in t else "–" for m in methods) + " |")
    lines.append("")

    if rank_tab:
        rk = pd.DataFrame(rank_tab).T[methods]
        overall = rk.loc[[l for _, l, _ in SUMMARY_METRICS[:6] if l in rk.index]].mean()
        order = overall.sort_values().index
        lines += ["### Overall ranking, SVM-RBF", "",
                  "Mean of the average ranks on the six quality measures (CV accuracy, held-out accuracy, "
                  "detection rate, FPR, F1 and AUC). Runtime and feature count are shown but not included.", "",
                  "| Place | Method | Overall rank | " + " | ".join(rk.index) + " |",
                  "|---|---|---|" + "---|" * len(rk.index)]
        for i, m in enumerate(order, 1):
            lines.append(f"| {i} | {m} | {overall[m]:.2f} | " + " | ".join(f"{rk.loc[l, m]:.2f}" for l in rk.index) + " |")
        lines.append("")
        rk.T.assign(overall=overall).round(3).to_csv(run_dir / "ranks_all_datasets.csv")
        plot_combined(df, methods, overall, run_dir)
        lines += ["![overall rank](overall_rank.png)", "![cv accuracy heatmap](heatmap_cv_accuracy.png)",
                  "![fpr heatmap](heatmap_test_fpr.png)", "![runtime](runtime_all_datasets.png)", ""]
    return lines


def plot_combined(df: pd.DataFrame, methods: list[str], overall: pd.Series, out: Path) -> None:
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.colors import LinearSegmentedColormap
    except ImportError:
        return
    style = {"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#666666",
             "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666",
             "font.size": 10}
    blues = LinearSegmentedColormap.from_list("seq", ["#eaf2fc", "#9cc3f0", "#257de0", "#0d3f7a"])
    with plt.rc_context(style):
        # overall rank, best first; colour = the method's fixed identity colour
        o = overall.sort_values()
        fig, ax = plt.subplots(figsize=(7, 0.38 * len(o) + 1.2))
        for i, (m, v) in enumerate(o.items()):
            st = _style(m)
            ax.barh(i, v, height=0.62, color=st["color"], edgecolor="#ffffff", linewidth=2,
                    hatch={"-": None, "--": "//", ":": ".."}[st["ls"]])
            ax.text(v + 0.08, i, f"{v:.2f}", va="center", fontsize=9, color="#191919")
        ax.set_yticks(range(len(o)), o.index)
        ax.invert_yaxis()
        ax.set(xlabel="Mean rank over datasets and quality measures (lower is better)",
               title="Overall ranking across all datasets, SVM-RBF")
        ax.grid(axis="x", color="#e6e6e6")
        ax.set_axisbelow(True)
        fig.tight_layout()
        fig.savefig(out / "overall_rank.png", dpi=150)
        plt.close(fig)

        for metric, title, fname, higher in [
                ("cv_accuracy", "10-fold CV accuracy (%), SVM-RBF", "heatmap_cv_accuracy.png", True),
                ("test_fpr", "Held-out false-positive rate (%), SVM-RBF", "heatmap_test_fpr.png", False)]:
            t = _pivot(df, metric, "rbf", methods)
            if t.empty:
                continue
            # colour each dataset row by its own rank so easy and hard datasets read on one scale
            r = _ranks(t, higher)
            score = (len(t.columns) - r) / max(len(t.columns) - 1, 1)
            fig, ax = plt.subplots(figsize=(0.72 * len(t.columns) + 2.6, 0.55 * len(t) + 1.6))
            ax.imshow(score.values, cmap=blues, vmin=0, vmax=1, aspect="auto")
            for i in range(t.shape[0]):
                for j in range(t.shape[1]):
                    s = score.values[i, j]
                    ax.text(j, i, f"{t.values[i, j]:.2f}", ha="center", va="center", fontsize=8,
                            color="#ffffff" if s > 0.55 else "#191919",
                            fontweight="bold" if r.values[i, j] == 1 else "normal")
            ax.set_xticks(range(t.shape[1]), t.columns, rotation=45, ha="right")
            ax.set_yticks(range(t.shape[0]), t.index)
            ax.tick_params(length=0)
            for sp in ax.spines.values():
                sp.set_visible(False)
            ax.set_xticks(np.arange(-0.5, t.shape[1]), minor=True)
            ax.set_yticks(np.arange(-0.5, t.shape[0]), minor=True)
            ax.grid(which="minor", color="#ffffff", linewidth=2)
            ax.tick_params(which="minor", length=0)
            ax.set_title(f"{title}\nshade = rank within each dataset (darker = better), bold = best")
            fig.tight_layout()
            fig.savefig(out / fname, dpi=150, bbox_inches="tight", pad_inches=0.15)
            plt.close(fig)

        # runtime per dataset (one panel per dataset avoids a dual scale)
        t = _pivot(df, "runtime", "rbf", methods)
        if not t.empty:
            n = len(t)
            cols = min(n, 4)
            rows = int(np.ceil(n / cols))
            fig, axes = plt.subplots(rows, cols, figsize=(3.6 * cols, 3.0 * rows), squeeze=False)
            for ax, (ds, row) in zip(axes.flat, t.iterrows()):
                for j, m in enumerate(t.columns):
                    st = _style(m)
                    ax.bar(j, row[m], width=0.75, color=st["color"], edgecolor="#ffffff", linewidth=1,
                           hatch={"-": None, "--": "//", ":": ".."}[st["ls"]])
                ax.set_xticks(range(len(t.columns)), t.columns, rotation=90, fontsize=7)
                ax.set_title(ds, fontsize=10)
                ax.grid(axis="y", color="#e6e6e6")
                ax.set_axisbelow(True)
            for ax in list(axes.flat)[n:]:
                ax.axis("off")
            axes[0, 0].set_ylabel("Runtime (s)")
            fig.suptitle("Runtime per method (selection + training), SVM-RBF")
            fig.tight_layout()
            fig.savefig(out / "runtime_all_datasets.png", dpi=150)
            plt.close(fig)


def write_report(run_dir: Path, results: dict, cfg: ExperimentConfig) -> Path:
    lines = ["# DMGSA-SVM results report", "",
             f"Config: pop={cfg.optim.pop_size}, iters={cfg.optim.max_iter}, runs={cfg.n_runs}, "
             f"train subset={cfg.data.n_train}, test subset={cfg.data.n_test}, "
             f"fitness subset={cfg.optim.opt_size} ({cfg.optim.inner_folds}-fold), "
             f"kPCA fit size={cfg.kpca.fit_size}, w_acc={cfg.optim.w_acc}.", "",
             "Cells read `mean ±std` over runs. All values in %, runtime in seconds.", ""]
    if len(results) >= 2:
        lines += combined_section(results, cfg, run_dir)
    for name, res in results.items():
        plot_dataset(name, res, run_dir / name)
        lines += dataset_section(name, res, cfg)
    path = run_dir / "report.md"
    path.write_text("\n".join(lines))
    return path
