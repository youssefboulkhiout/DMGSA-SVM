"""Experiment runner.

For every dataset and independent run r (seed = cfg.seed + r):

1. draw stratified train / test subsets without replacement,
2. fit the preprocessing on the training subset (encode, clean, standardise),
3. for every method, run the wrapper search with an SVM-RBF fitness,
4. with the selected subset fixed, and for every SVM kernel:
   a. 10-fold stratified CV on the training subset,
   b. fit on the whole training subset and score the held-out test subset,
5. record the best-so-far fitness curve of the search.

Raw per-fold and per-run records are written as CSV/JSON, so every table can be rebuilt.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.metrics import roc_curve
from sklearn.model_selection import StratifiedKFold

from .config import ExperimentConfig
from .data import Preprocessor, dataset_kwargs, load_dataset, stratified_subsample
from .metrics import ids_metrics
from .models import build_method, make_svc
from .report import write_report


def _fold_eval(Z, y, tr, te, svm_cfg, kernel):
    clf = make_svc(svm_cfg, kernel).fit(Z[tr], y[tr])
    return ids_metrics(y[te], clf.predict(Z[te]), clf.decision_function(Z[te]))


@dataclass
class DatasetResult:
    folds: pd.DataFrame
    holdout: pd.DataFrame
    curves: pd.DataFrame
    selections: list[dict]
    roc: dict


def _log(*args) -> None:
    print(*args, flush=True)


def run_dataset(cfg: ExperimentConfig, name: str, log=_log) -> DatasetResult:
    ds = load_dataset(name, cfg.data.root, **dataset_kwargs(cfg))
    log(ds.summary())
    fold_rows, hold_rows, curve_rows, selections, roc = [], [], [], [], {}
    for run in range(cfg.n_runs):
        seed = cfg.seed + run
        Xtr_raw, ytr = stratified_subsample(ds.X_train, ds.y_train, cfg.data.n_train, seed)
        Xte_raw, yte = stratified_subsample(ds.X_test, ds.y_test, cfg.data.n_test, seed)
        prep = Preprocessor(ds.categorical).fit(Xtr_raw)
        Xtr, Xte = prep.transform(Xtr_raw), prep.transform(Xte_raw)
        cv = list(StratifiedKFold(cfg.cv_folds, shuffle=True, random_state=seed).split(Xtr, ytr))
        for method in cfg.methods:
            est = build_method(method, optim=cfg.optim, svm=cfg.svm, kpca=cfg.kpca,
                               n_jobs=cfg.n_jobs, random_state=seed)
            res = est.select(Xtr, ytr)
            Ztr, Zte = est.transform(Xtr), est.transform(Xte)
            log(f"  run {run + 1}/{cfg.n_runs} {method:6s} fitness={res.best_fitness:.4f} "
                f"k={res.n_selected}/{len(res.best_mask)} search={est.select_time_:.1f}s "
                f"evals={est.n_fitness_evals_}")
            selections.append({"run": run, "method": method, "dim": int(len(res.best_mask)),
                               "selected": np.flatnonzero(res.best_mask).tolist(),
                               "fitness": res.best_fitness, "search_accuracy": est.search_accuracy_})
            curve_rows += [{"run": run, "method": method, "iteration": i, "best_fitness": f}
                           for i, f in enumerate(res.curve)]
            for kernel in cfg.svm.eval_kernels:
                per_fold = Parallel(n_jobs=cfg.n_jobs)(
                    delayed(_fold_eval)(Ztr, ytr, tr, te, cfg.svm, kernel) for tr, te in cv)
                for k, m in enumerate(per_fold):
                    fold_rows.append({"run": run, "method": method, "kernel": kernel, "fold": k + 1, **m})
                t0 = time.perf_counter()
                clf = make_svc(cfg.svm, kernel).fit(Ztr, ytr)
                train_time = time.perf_counter() - t0
                scores = clf.decision_function(Zte)
                test = ids_metrics(yte, clf.predict(Zte), scores)
                hold_rows.append({
                    "run": run, "method": method, "kernel": kernel,
                    "n_selected": res.n_selected, "dim": len(res.best_mask),
                    "search_fitness": res.best_fitness,
                    "train_acc": float((clf.predict(Ztr) == ytr).mean()),
                    **{f"test_{k}": v for k, v in test.items()},
                    "search_time": est.select_time_, "train_time": train_time,
                    "runtime": est.select_time_ + train_time,
                })
                if run == 0:
                    fpr, tpr, _ = roc_curve(yte, scores)
                    roc[f"{method}|{kernel}"] = {"fpr": fpr.tolist(), "tpr": tpr.tolist()}
    return DatasetResult(pd.DataFrame(fold_rows), pd.DataFrame(hold_rows),
                         pd.DataFrame(curve_rows), selections, roc)


def save_result(res: DatasetResult, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    res.folds.to_csv(out / "folds.csv", index=False)
    res.holdout.to_csv(out / "holdout.csv", index=False)
    res.curves.to_csv(out / "curves.csv", index=False)
    (out / "selections.json").write_text(json.dumps(res.selections, indent=1))
    (out / "roc_run0.json").write_text(json.dumps(res.roc))


def load_result(out: Path) -> DatasetResult:
    return DatasetResult(pd.read_csv(out / "folds.csv"), pd.read_csv(out / "holdout.csv"),
                         pd.read_csv(out / "curves.csv"),
                         json.loads((out / "selections.json").read_text()),
                         json.loads((out / "roc_run0.json").read_text()))


def run_experiment(cfg: ExperimentConfig, run_dir: Path, log=_log) -> dict[str, DatasetResult]:

    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "config.json").write_text(json.dumps(cfg.to_dict(), indent=2))
    results = {}
    for name in cfg.datasets:
        t0 = time.perf_counter()
        results[name] = run_dataset(cfg, name, log)
        save_result(results[name], run_dir / name)
        log(f"{name} finished in {time.perf_counter() - t0:.0f}s")
    write_report(run_dir, results, cfg)
    return results
