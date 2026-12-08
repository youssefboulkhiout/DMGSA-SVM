"""Command-line interface (``dmgsa-svm`` or ``python -m dmgsa_svm``).

    dmgsa-svm info     --data data                               # check the datasets
    dmgsa-svm run      --preset medium --data data --name screening
    dmgsa-svm run      --config configs/paper.yaml --datasets nsl_kdd --set n_runs=3
    dmgsa-svm report   results/<run>                             # rebuild report from CSVs
    dmgsa-svm combine  results/run1 results/run2 --out results/all
    dmgsa-svm paper    --results results --out paper_outputs     # paper tables and figures
    dmgsa-svm train    --dataset nsl_kdd --method DMGSA --model model.joblib
    dmgsa-svm predict  --model model.joblib --input flows.csv --output preds.csv
    dmgsa-svm selftest
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

from . import __version__
from .config import PAPER_DATASETS, PRESETS, ExperimentConfig, OptimConfig, _merge, load_config, yaml
from .data import Preprocessor, dataset_kwargs, load_dataset, stratified_subsample
from .experiment import load_result, run_experiment
from .metrics import ids_metrics
from .models import DMGSASVM, PcGSASVM, build_method
from .optimizers import OPTIMIZERS
from .report import write_report


def _parse_value(value: str) -> Any:
    if yaml is not None:
        return yaml.safe_load(value)
    try:
        return json.loads(value)
    except ValueError:
        return {"none": None, "null": None, "true": True, "false": False}.get(value.lower(), value)


def _overrides(pairs: list[str]) -> dict:
    out = {}
    for pair in pairs or []:
        key, _, value = pair.partition("=")
        out[key] = _parse_value(value)
    return out


def _cfg(args):
    ov = _overrides(args.set)
    if getattr(args, "datasets", None):
        ov["datasets"] = args.datasets
    if getattr(args, "methods", None):
        ov["methods"] = args.methods
    if getattr(args, "data", None):
        ov["data.root"] = args.data
    return load_config(args.config, ov, getattr(args, "preset", None))


def cmd_info(args) -> int:
    """Load each dataset and show what was detected (label, normal values, features)."""
    cfg = _cfg(args)
    for name in cfg.datasets:
        try:
            print(load_dataset(name, cfg.data.root, **dataset_kwargs(cfg)).summary())
        except (FileNotFoundError, ValueError) as e:
            print(f"{name}: ERROR {e}")
    return 0


def cmd_run(args) -> int:
    cfg = _cfg(args)
    name = args.name or time.strftime("%Y%m%d-%H%M%S")
    run_dir = Path(cfg.output_dir) / name
    run_experiment(cfg, run_dir)
    print(f"\nReport: {run_dir / 'report.md'}")
    return 0


def cmd_report(args) -> int:
    run_dir = Path(args.run_dir)
    cfg = _merge(ExperimentConfig(), json.loads((run_dir / "config.json").read_text()))
    results = {d: load_result(run_dir / d) for d in cfg.datasets if (run_dir / d / "folds.csv").exists()}
    print(write_report(run_dir, results, cfg))
    return 0


def cmd_combine(args) -> int:
    """Join the results of several run directories into one folder with one report."""
    import shutil
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    merged, datasets = None, []
    for rd in map(Path, args.run_dirs):
        c = json.loads((rd / "config.json").read_text())
        if merged is None:
            merged = c
        elif c.get("methods") != merged.get("methods") or c.get("n_runs") != merged.get("n_runs"):
            print(f"warning: {rd} used other methods or n_runs; tables only compare what is common")
        for d in c["datasets"]:
            if not (rd / d / "folds.csv").exists():
                continue
            if d in datasets:
                print(f"warning: {d} appears twice, keeping the first ({rd} skipped)")
                continue
            if (out / d).resolve() != (rd / d).resolve():
                shutil.copytree(rd / d, out / d, dirs_exist_ok=True)
            datasets.append(d)
    if not datasets:
        print("no dataset results found")
        return 1
    merged["datasets"] = datasets
    merged["output_dir"] = str(out.parent)
    (out / "config.json").write_text(json.dumps(merged, indent=2))
    cfg = _merge(ExperimentConfig(), merged)
    results = {d: load_result(out / d) for d in datasets}
    print(f"joined {len(datasets)} datasets: {', '.join(datasets)}")
    print(write_report(out, results, cfg))
    return 0


def cmd_train(args) -> int:
    import joblib
    from sklearn.pipeline import make_pipeline
    cfg = _cfg(args)
    ds = load_dataset(args.dataset, cfg.data.root, **dataset_kwargs(cfg))
    Xtr, ytr = stratified_subsample(ds.X_train, ds.y_train, cfg.data.n_train, cfg.seed)
    Xte, yte = stratified_subsample(ds.X_test, ds.y_test, cfg.data.n_test, cfg.seed)
    model = make_pipeline(
        Preprocessor(ds.categorical),
        build_method(args.method, kernel=args.kernel, optim=cfg.optim, svm=cfg.svm, kpca=cfg.kpca,
                     n_jobs=cfg.n_jobs, random_state=cfg.seed, verbose=args.verbose))
    model.fit(Xtr, ytr)
    est = model[-1]
    m = ids_metrics(yte, model.predict(Xte), model.decision_function(Xte))
    print(f"{args.method} on {args.dataset}: kept {est.n_selected_}/{len(est.mask_)} features, "
          f"search {est.select_time_:.1f}s")
    print("held-out test: " + ", ".join(f"{k}={100 * m[k]:.2f}%" for k in ("accuracy", "dr", "fpr", "f1", "auc")))
    joblib.dump({"model": model, "dataset": args.dataset, "columns": list(ds.X_train.columns),
                 "header": args.dataset not in ("nsl_kdd", "kdd99")}, args.model)
    print(f"saved {args.model}")
    return 0


def cmd_predict(args) -> int:
    import joblib
    import pandas as pd

    bundle = joblib.load(args.model)
    header = args.header or bundle.get("header", False)
    df = pd.read_csv(args.input, header=0 if header else None, low_memory=False)
    if not header:
        df = df.iloc[:, : len(bundle["columns"])]
        df.columns = bundle["columns"]
    df.columns = [str(c).strip() for c in df.columns]
    model = bundle["model"]
    out = pd.DataFrame({"prediction": model.predict(df[bundle["columns"]]),
                        "score": model.decision_function(df[bundle["columns"]])})
    out["label"] = out["prediction"].map({0: "normal", 1: "attack"})
    out.to_csv(args.output, index=False)
    print(f"{len(out)} records -> {args.output} ({out.prediction.mean() * 100:.1f}% flagged as attack)")
    return 0


def cmd_selftest(args) -> int:
    """Fast sanity checks on synthetic data (no dataset needed)."""
    from sklearn.datasets import make_classification
    from sklearn.model_selection import train_test_split

    X, y = make_classification(n_samples=400, n_features=12, n_informative=4, n_redundant=2,
                               class_sep=1.5, random_state=0)
    m = ids_metrics(np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0]), np.array([1, 1, 1, 0, 1, 0, 0, 0, 0, 0]))
    assert abs(m["accuracy"] - 0.8) < 1e-12 and abs(m["fpr"] - 1 / 6) < 1e-12
    D, target = 20, np.zeros(20, bool)
    target[[1, 4, 7, 11, 15]] = True
    for name, cls in OPTIMIZERS.items():
        res = cls(lambda p: (p.astype(bool) == target).mean(axis=1), D, pop_size=20, max_iter=60, seed=3).run()
        assert res.best_fitness >= 0.85 and np.all(np.diff(res.curve) >= -1e-12), name
        print(f"  {name:4s} toy problem: best fitness {res.best_fitness:.3f}")
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
    est = PcGSASVM(optim=OptimConfig(pop_size=6, max_iter=5, opt_size=300), random_state=0).fit(Xtr, ytr)
    acc = float((est.predict(Xte) == yte).mean())
    assert acc > 0.8
    print(f"  PcGSA-SVM on synthetic data: kept {est.n_selected_}/{X.shape[1]} components, test acc {acc:.3f}")
    est = DMGSASVM(optim=OptimConfig(pop_size=6, max_iter=5, opt_size=300), random_state=0).fit(Xtr, ytr)
    acc = float((est.predict(Xte) == yte).mean())
    assert acc > 0.8 and len(est.mask_) == 2 * X.shape[1]
    raw, comp = est.selected_views_
    print(f"  DMGSA-SVM on synthetic data: kept {raw} raw + {comp} kPCA columns, test acc {acc:.3f}")
    print("selftest passed")
    return 0


def cmd_paper(args) -> int:
    """Recompute every table and figure of the paper from the stored raw results."""
    from .analysis import build_paper_outputs
    for path in build_paper_outputs(Path(args.results), Path(args.out), parts=args.only):
        print(path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="dmgsa-svm", description="DMGSA-SVM: dual-view memetic GSA wrapper "
                                "for intrusion detection")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    def common(sp):
        sp.add_argument("--preset", choices=sorted(PRESETS),
                        help="built-in configuration (default: full budget, 10 runs; the paper used 'medium')")
        sp.add_argument("--config", help="optional YAML config, applied after the preset")
        sp.add_argument("--data", help="folder with the dataset files (default: data)")
        sp.add_argument("--set", nargs="*", metavar="KEY=VALUE",
                        help="override config values, e.g. optim.max_iter=50 n_runs=3")

    sp = sub.add_parser("info", help="load the datasets and show what was detected")
    common(sp)
    sp.add_argument("--datasets", nargs="*")
    sp.set_defaults(func=cmd_info)

    sp = sub.add_parser("run", help="run the comparison experiment and write a report")
    common(sp)
    sp.add_argument("--datasets", nargs="*",
                    help="file names in the data folder (without .csv), or nsl_kdd / kdd99 / cicids2017")
    sp.add_argument("--methods", nargs="*",
                    help="any of DMGSA PcGSA GSA PSO BBA GWO GA WOA HHO SCA SSA DE CS FA, or Pc<optimiser> e.g. PcWOA")
    sp.add_argument("--name", help="run directory name under output_dir")
    sp.set_defaults(func=cmd_run)

    sp = sub.add_parser("report", help="rebuild report.md and figures from a run directory")
    sp.add_argument("run_dir")
    sp.set_defaults(func=cmd_report)

    sp = sub.add_parser("combine", help="join several run directories into one report across all datasets")
    sp.add_argument("run_dirs", nargs="+", help="run directories made by `run`")
    sp.add_argument("--out", required=True, help="new folder for the joined results")
    sp.set_defaults(func=cmd_combine)

    sp = sub.add_parser("train", help="fit one model and save it")
    common(sp)
    sp.add_argument("--dataset", required=True, help="e.g. nsl_kdd, or RT-IoT2022 (file data/RT-IoT2022.csv)")
    sp.add_argument("--method", default="DMGSA", help="DMGSA, PcGSA, any optimiser name, or Pc<optimiser>")
    sp.add_argument("--kernel", default="rbf", choices=["rbf", "poly", "linear"])
    sp.add_argument("--model", default="dmgsa_svm.joblib")
    sp.add_argument("--verbose", action="store_true")
    sp.set_defaults(func=cmd_train)

    sp = sub.add_parser("predict", help="score a CSV of raw records with a saved model")
    sp.add_argument("--model", required=True)
    sp.add_argument("--input", required=True)
    sp.add_argument("--output", default="predictions.csv")
    sp.add_argument("--header", action="store_true", help="input CSV has a header row (CIC-IDS2017)")
    sp.set_defaults(func=cmd_predict)

    sp = sub.add_parser("paper", help="rebuild the paper's tables and figures from the results folder")
    sp.add_argument("--results", default="results", help="the repository's results/ folder")
    sp.add_argument("--out", default="paper_outputs", help="where to write tables (.tex/.csv) and figures")
    sp.add_argument("--only", nargs="*", choices=["screening", "tenruns", "ablation", "sensitivity"],
                    help="build only these parts (default: all)")
    sp.set_defaults(func=cmd_paper)

    sp = sub.add_parser("selftest", help="quick checks on synthetic data")
    sp.set_defaults(func=cmd_selftest)
    return p


def main(argv: list[str] | None = None) -> int:
    import os
    import warnings
    try:  # print progress line by line (Spyder / IPython consoles buffer otherwise)
        sys.stdout.reconfigure(line_buffering=True)
    except (AttributeError, ValueError):
        pass
    # libsvm may stop at svm.max_iter on hard raw subsets; that is expected, keep the log readable
    os.environ.setdefault("PYTHONWARNINGS", "ignore::UserWarning")
    warnings.filterwarnings("ignore", message=".*Solver terminated early.*")
    args = build_parser().parse_args(argv)
    return args.func(args)


def argv_from_settings(settings: dict, base_dir: str | Path) -> list[str]:
    """Translate a Spyder-style ``RUN_SETTINGS`` dict into command-line arguments.

    Relative paths are resolved against ``base_dir`` (the folder of the calling script).
    """
    here = Path(base_dir).resolve()
    st = settings

    def resolve(p: str) -> str:
        return str(Path(p) if Path(p).is_absolute() else here / p)

    cmd = st.get("command", "run")
    if cmd == "selftest":
        return ["selftest"]
    if cmd == "paper":
        return ["paper", "--results", resolve(st.get("results_folder", "results")),
                "--out", resolve(st.get("paper_output", "paper_outputs"))]
    if cmd == "combine":
        dirs = [resolve(d) for d in st.get("combine_folders") or []]
        if not dirs:
            raise ValueError("Set RUN_SETTINGS['combine_folders'] to the result folders to join.")
        return ["combine", *dirs, "--out", resolve(st.get("combine_output") or "results/all_datasets")]
    data = resolve(st.get("datasets_folder", "data"))
    names = st.get("datasets")
    if not names:
        names = [d for d in PAPER_DATASETS if _dataset_present(Path(data), d)]
        exts = {".csv", ".xlsx", ".xls", ".parquet"}
        names += sorted(p.stem for p in Path(data).glob("*")
                        if p.suffix.lower() in exts and p.stem not in names)
        if not names:
            raise FileNotFoundError(f"No datasets found in {data}. See docs/DATASETS.md or edit "
                                    "RUN_SETTINGS['datasets_folder'].")
    argv = [cmd, "--data", data, "--datasets", *names, "--preset", st.get("preset", "medium")]
    sets = [f"output_dir={resolve(st.get('output_folder', 'results/my_runs'))}", f"n_jobs={st.get('n_jobs', -1)}"]
    if st.get("n_runs"):
        sets.append(f"n_runs={st['n_runs']}")
    if st.get("seed") is not None:
        sets.append(f"seed={st['seed']}")
    sets += [f"{k}={json.dumps(v)}" for k, v in (st.get("extra") or {}).items()]
    argv += ["--set", *sets]
    if cmd == "run":
        if st.get("methods"):
            argv += ["--methods", *st["methods"]]
        if st.get("run_name"):
            argv += ["--name", st["run_name"]]
    return argv


def _dataset_present(root: Path, name: str) -> bool:
    """True when a dedicated benchmark folder (nsl_kdd, kdd99, cicids2017) or <name>.csv exists."""
    return (root / name).is_dir() or any((root / f"{name}{e}").is_file() for e in (".csv", ".xlsx", ".parquet"))
