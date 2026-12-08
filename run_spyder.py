"""Run DMGSA-SVM from Spyder (or any IDE): edit RUN_SETTINGS, then press Run (F5).

Works without installing the package: the ``src`` folder next to this file is added to the path.
From a terminal, use the command-line interface instead, e.g. ``dmgsa-svm run --help``.
"""
import sys
from pathlib import Path

# ############################################################################
#  SETTINGS -- edit these lines, then press Run (F5)
# ############################################################################
RUN_SETTINGS = {
    "command": "run",            # "run" = benchmark, "info" = check the datasets, "paper" = rebuild the
                                 # paper's tables from results/, "combine", "selftest"
    "datasets_folder": "data",   # relative to this file's folder (or an absolute path)
    "datasets": None,            # None = every dataset found in the folder, or e.g. ["nsl_kdd", "RT-IoT2022"]
    "methods": None,             # None = all 14 methods, or e.g. ["DMGSA", "PcGSA", "GWO", "GA"]
    "preset": "medium",          # "medium" = the paper's settings, "quick" = minutes, "paper" = 10 runs, 10000 records
    "n_runs": None,              # None = the preset's value (medium: 3)
    "seed": None,                # None = 42; run r uses seed + r
    "n_jobs": -1,                # CPU cores for fitness evaluation; set 1 if parallel jobs fail on your PC
    "output_folder": "results/my_runs",   # relative to this file's folder
    "run_name": None,            # None = a timestamp
    "extra": {},                 # any other setting, e.g. {"optim.max_iter": 50, "optim.mgsa_c_mem": 0.5}
    # "combine" joins finished runs into one report across all datasets:
    "combine_folders": [],       # e.g. ["results/my_runs/run1", "results/my_runs/run2"]
    "combine_output": "results/my_runs/all_datasets",
    # "paper" rebuilds every table and figure of the paper from the stored raw results:
    "results_folder": "results",
    "paper_output": "paper_outputs",
}
# ############################################################################

HERE = Path(__file__).resolve().parent
if str(HERE / "src") not in sys.path:
    sys.path.insert(0, str(HERE / "src"))

from dmgsa_svm.cli import argv_from_settings, main  # noqa: E402

if __name__ == "__main__":   # this guard is required on Windows for parallel jobs
    argv = argv_from_settings(RUN_SETTINGS, HERE)
    print("Running:", "dmgsa-svm", " ".join(argv), flush=True)
    main(argv)
