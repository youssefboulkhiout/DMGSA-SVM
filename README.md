# DMGSA-SVM

**A dual-view memetic gravitational search wrapper for intrusion detection in IoT networks.**

This repository contains the implementation, the experiment scripts and the raw results of the article

> Y. Boulkhiout. *DMGSA-SVM: a dual-view memetic gravitational search wrapper for intrusion detection in IoT networks.* Submitted, 2026.

DMGSA-SVM searches for a feature subset over a **dual view** made of the standardised attributes and
their RBF kernel-PCA components, with a **memetic, mutual-information-guided hybrid binary GSA**
(Kbest elitism, global-best memory term, V-shaped transfer, MI-guided local search, stagnation
restart), and classifies with an SVM. It is compared with PcGSA-SVM and twelve binary wrappers
(GSA, PSO, BBA, GWO, GA, WOA, HHO, SCA, SSA, DE, CS, FA) on seven datasets.

![DMGSA-SVM framework](docs/framework.png)

## Contents

```text
DMGSA-SVM/
├── src/dmgsa_svm/              the Python package
│   ├── config.py               experiment configuration (dataclasses, presets, YAML)
│   ├── data/                   dataset loaders and preprocessing
│   ├── features.py             kernel-PCA extractor
│   ├── fitness.py              wrapper fitness  w * Acc(s) + (1 - w)(1 - |s|/D)
│   ├── optimizers/             13 binary optimisers + MemeticGSA (mgsa.py), transfer functions
│   ├── models.py               DMGSASVM, PcGSASVM, WrapperSVM (scikit-learn estimators)
│   ├── experiment.py           evaluation protocol (subsets, CV, held-out test, ROC, curves)
│   ├── report.py               per-run report, cross-dataset ranks, figures
│   ├── stats.py                Wilcoxon/Holm, A12, Bayesian signed-rank, corrected t-test, Friedman/Nemenyi
│   ├── analysis/               rebuilds every table and figure of the paper from results/
│   └── cli.py                  command-line interface
├── configs/                    medium.yaml (paper settings), quick.yaml, full.yaml
├── scripts/                    data download, full experiment list, TikZ figure generators
├── results/                    raw results of every run in the paper (see results/README.md)
├── docs/                       DATASETS.md, REPRODUCIBILITY.md, METHOD.md
├── tests/                      unit and regression tests (pytest)
└── run_spyder.py               run from Spyder / any IDE by editing one settings block
```

## Installation

Python 3.9 or newer.

```bash
git clone https://github.com/youssefboulkhiout/DMGSA-SVM.git
cd DMGSA-SVM
pip install -e .            # installs the `dmgsa-svm` command
# or only the dependencies:  pip install -r requirements.txt
```

Check the installation (synthetic data, about a minute):

```bash
dmgsa-svm selftest
pytest                      # 58 tests, including the paper-table regression tests
```

## Data

The datasets are public and are not redistributed. NSL-KDD, KDD CUP 99 and the CIC-IDS2017 sample
are downloaded with

```bash
python scripts/download_data.py data
```

RT-IoT2022, TON_IoT, ASEADOS-SDN-IoT and Edge-IIoTset are downloaded by hand from their publishers
and saved as `data/RT-IoT2022.csv`, `data/TON_IoT_network.csv`, `data/ASEADOS_SDN_IoT.csv` and
`data/ML-EdgeIIoT.csv`. [docs/DATASETS.md](docs/DATASETS.md) gives the sources, the expected file
names and the SHA-256 of every file used. Then check what the loaders detect:

```bash
dmgsa-svm info --data data
```

## Usage

### Command line

```bash
# the paper's settings (30 agents x 100 iterations, 6000/5000 records), all 14 methods, 3 runs
dmgsa-svm run --preset medium --data data --name my_run

# a subset of datasets and methods, any setting overridden with --set
dmgsa-svm run --preset medium --data data --datasets nsl_kdd RT-IoT2022 \
              --methods DMGSA PcGSA GWO --set n_runs=5 optim.mgsa_c_mem=0.5

# a quick smoke test (minutes)
dmgsa-svm run --preset quick --data data --datasets nsl_kdd --methods DMGSA PcGSA

dmgsa-svm report  results/my_runs/my_run                   # rebuild report.md and figures
dmgsa-svm combine results/my_runs/a results/my_runs/b --out results/my_runs/all
dmgsa-svm train   --data data --dataset nsl_kdd --method DMGSA --model dmgsa.joblib --preset medium
dmgsa-svm predict --model dmgsa.joblib --input new_flows.csv --output predictions.csv
```

`python -m dmgsa_svm ...` works the same without installing the command. Every run writes
`results/<name>/` with `config.json`, `report.md` (tables, ranks, Friedman/Nemenyi tests) and,
per dataset, the raw per-fold, held-out, convergence, selection and ROC records.
YAML files can replace the presets: `dmgsa-svm run --config configs/medium.yaml ...`.

### Spyder (Windows)

Open `run_spyder.py`, edit the `RUN_SETTINGS` block at the top (command, dataset folder, datasets,
methods, preset, number of runs, ...) and press **Run (F5)**. Nothing needs to be installed beyond
`requirements.txt`; the script finds the package in `src/`. Results go to `results/my_runs/`.
If parallel jobs fail on your machine, set `"n_jobs": 1`.

### Python API

```python
from dmgsa_svm import DMGSASVM, Preprocessor, load_dataset, stratified_subsample
from dmgsa_svm.config import load_config

cfg = load_config(preset="medium")
ds = load_dataset("nsl_kdd", "data")
Xtr, ytr = stratified_subsample(ds.X_train, ds.y_train, cfg.data.n_train, seed=42)
prep = Preprocessor(ds.categorical).fit(Xtr)

model = DMGSASVM(kernel="rbf", optim=cfg.optim, svm=cfg.svm, kpca=cfg.kpca, n_jobs=-1, random_state=42)
model.fit(prep.transform(Xtr), ytr)
print(model.selected_views_)            # (raw attributes kept, kPCA components kept)
y_pred = model.predict(prep.transform(ds.X_test))
```

## Reproducing the paper

All tables and figures can be rebuilt from the stored raw results in a few seconds, without the datasets:

```bash
dmgsa-svm paper --results results --out paper_outputs
python scripts/make_tikz_figures.py results/screening paper_outputs/summary paper_outputs/tikz
python scripts/make_tikz_q1.py paper_outputs/summary paper_outputs/tikz
```

To rerun the experiments themselves (screening, confirmatory, ablation and sensitivity studies,
in the order used for the paper):

```bash
python scripts/run_paper_experiments.py --data data --out results/rerun
dmgsa-svm paper --results results/rerun --out paper_outputs_rerun
```

[docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) maps every table and figure of the paper to its
output file and lists the exact command, seeds and switches of each study.

| Study | Runs | Stored in |
|---|---|---|
| Screening: 14 methods, 7 datasets | 2 (seeds 42-43) | `results/screening/` |
| Confirmatory: DMGSA, PcGSA, GWO, GA | 10 (seeds 42-51) | `results/screening/` + `results/confirmatory/` |
| Ablation: 8 variants | 5 (seeds 42-46) | `results/ablation/` |
| Sensitivity: w, c, beta | 3 (seeds 42-44) | `results/sensitivity/` |

## Main results

From the screening study (SVM-RBF, mean over seven datasets; `results/screening/`):

| Method | CV accuracy (%) | Overall rank (1 = best) |
|---|---|---|
| **DMGSA** | **97.59** | **4.35** |
| PcGSA | 97.32 | 4.42 |
| GWO | 96.78 | 5.46 |
| PSO | 96.65 | 6.90 |
| GA | 96.76 | 6.99 |

Over ten runs, DMGSA is significantly better than GWO and GA but not significantly different from
PcGSA after Holm correction; the ablation shows that the kernel-PCA view is essential and that the
V-shaped transfer halves the runtime. See the article for the full analysis.

## Citation

If you use this code, please cite the article (see also [CITATION.cff](CITATION.cff)):

```bibtex
@article{boulkhiout2026dmgsa,
  author  = {Boulkhiout, Youssef},
  title   = {{DMGSA-SVM}: a dual-view memetic gravitational search wrapper for intrusion detection in {IoT} networks},
  year    = {2026},
  note    = {Submitted}
}
```

## License

MIT, see [LICENSE](LICENSE). The datasets keep their own licences and terms of use.

## Contact

Youssef Boulkhiout, Department of Computer Science, Faculty of Sciences, Setif 1 University - Ferhat ABBAS,
Setif, Algeria. youssef.boulkhiout@univ-setif.dz
