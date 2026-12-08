#!/usr/bin/env python3
"""Re-run every experiment of the paper, in the order used for the published results.

    python scripts/run_paper_experiments.py --data data --out results/rerun
    python scripts/run_paper_experiments.py --only ablation --dry-run      # print the commands

The output folder gets the same layout as results/ (screening/, confirmatory/, ablation/,
sensitivity/), so the tables and figures can then be rebuilt with

    dmgsa-svm paper --results results/rerun --out paper_outputs

The script is resumable: a step whose folder already holds a finished report.md is skipped.
On a 4-core machine the confirmatory, ablation and sensitivity runs took about 9 hours
(results/paper/run_log.txt); the screening study comes on top. See docs/REPRODUCIBILITY.md.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

DS_ALL = ["nsl_kdd", "kdd99", "cicids2017", "RT-IoT2022", "TON_IoT_network", "ASEADOS_SDN_IoT", "ML-EdgeIIoT"]
METHODS14 = ["DMGSA", "PcGSA", "GSA", "PSO", "BBA", "GWO", "GA", "WOA", "HHO", "SCA", "SSA", "DE", "CS", "FA"]

ABLATION = {   # variant -> (methods, extra --set values)
    "full": (["DMGSA"], []),
    "views": (["PcMGSA", "MGSA"], []),
    "noprior": (["DMGSA"], ["optim.mgsa_use_prior=false"]),
    "noobl": (["DMGSA"], ["optim.mgsa_obl=false"]),
    "nomem": (["DMGSA"], ["optim.mgsa_c_mem=0"]),
    "sigmoid": (["DMGSA"], ["optim.mgsa_transfer=sigmoid"]),
    "nols": (["DMGSA"], ["optim.mgsa_ls_every=100000"]),
    "norestart": (["DMGSA"], ["optim.mgsa_restart=100000"]),
}
SENSITIVITY = {"w090": "optim.w_acc=0.90", "w099": "optim.w_acc=0.99", "c05": "optim.mgsa_c_mem=0.5",
               "c20": "optim.mgsa_c_mem=2.0", "b04": "optim.mgsa_init_bias=0.4", "b10": "optim.mgsa_init_bias=1.0"}
SENS_DS = ["nsl_kdd", "cicids2017", "ML-EdgeIIoT"]


def steps() -> list[tuple[str, str, list[str]]]:
    """(part, run name, arguments of `dmgsa-svm run`); every argument list ends with the --set values."""
    out = [("screening", "screening",
            ["--datasets", *DS_ALL, "--methods", *METHODS14, "--set", "n_runs=2", "seed=42"])]
    for ds in DS_ALL:   # seeds 44-51 of the four leading methods
        out.append(("confirmatory", f"main_{ds}",
                    ["--datasets", ds, "--methods", "DMGSA", "PcGSA", "GWO", "GA", "--set", "n_runs=8", "seed=44"]))
    for ds in DS_ALL:   # seeds 42-46
        for key, (methods, extra) in ABLATION.items():
            out.append(("ablation", f"abl_{key}_{ds}",
                        ["--datasets", ds, "--methods", *methods, "--set", "n_runs=5", "seed=42", *extra]))
    for ds in SENS_DS:  # seeds 42-44
        for key, value in SENSITIVITY.items():
            out.append(("sensitivity", f"sens_{key}_{ds}",
                        ["--datasets", ds, "--methods", "DMGSA", "--set", "n_runs=3", "seed=42", value]))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default="data", help="dataset folder (see docs/DATASETS.md)")
    ap.add_argument("--out", default="results/rerun", help="output folder (same layout as results/)")
    ap.add_argument("--only", nargs="*", choices=["screening", "confirmatory", "ablation", "sensitivity"])
    ap.add_argument("--n-jobs", type=int, default=-1)
    ap.add_argument("--dry-run", action="store_true", help="print the commands without running them")
    args = ap.parse_args(argv)
    out = Path(args.out)
    for part, name, extra in steps():
        if args.only and part not in args.only:
            continue
        parent = out if part == "screening" else out / part
        cmd = [sys.executable, "-m", "dmgsa_svm", "run", "--preset", "medium", "--data", args.data,
               "--name", name, *extra, f"output_dir={parent}", f"n_jobs={args.n_jobs}"]
        if args.dry_run:
            try:
                print(" ".join(cmd), flush=True)
            except BrokenPipeError:   # e.g. piped into `head`
                return 0
            continue
        if (parent / name / "report.md").exists():
            print(f"skip {name} (done)")
            continue
        t0 = time.time()
        print(f"start {name}", flush=True)
        rc = subprocess.call(cmd)
        print(f"end   {name} rc={rc} {time.time() - t0:.0f}s", flush=True)
        if rc != 0:
            return rc
    return 0


if __name__ == "__main__":
    sys.exit(main())
