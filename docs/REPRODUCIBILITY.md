# Reproducing the paper

There are two levels of reproduction:

1. **Tables and figures from the stored raw results** (seconds, no dataset needed):

   ```bash
   dmgsa-svm paper --results results --out paper_outputs
   ```

2. **The experiments themselves** (hours, needs the datasets, see [DATASETS.md](DATASETS.md)):

   ```bash
   python scripts/run_paper_experiments.py --data data --out results/rerun
   dmgsa-svm paper --results results/rerun --out paper_outputs_rerun
   ```

All runs use `--preset medium` (`configs/medium.yaml`): 30 agents, 100 iterations, fitness
w = 0.95 with 3-fold SVM-RBF CV on 2,000 records, kernel PCA fitted on 3,000 records, 6,000
training and 5,000 test records per run, 10-fold CV and a held-out test for three SVM kernels.
Run r of a command with `seed=s` uses seed s + r for the training/test subsets, the CV folds and
the search. For the datasets without an official test file (CIC-IDS2017 and the four IoT datasets),
the 80/20 train/test partition is drawn once per command with seed s itself. Therefore
`seed=44 n_runs=8` (how seeds 44-51 were run) is **not** the same as runs 3-10 of a single
`seed=42 n_runs=10` command. Use the exact commands below to reproduce the stored runs.

## The four studies

| Study | Command (one per dataset `<ds>` unless noted) | Seeds | Stored in |
|---|---|---|---|
| Screening: 14 methods x 7 datasets | `dmgsa-svm run --preset medium --data data --name screening --datasets <all 7> --set n_runs=2 seed=42` | 42-43 | `results/screening/` |
| Confirmatory: DMGSA, PcGSA, GWO, GA | `... --name main_<ds> --datasets <ds> --methods DMGSA PcGSA GWO GA --set n_runs=8 seed=44` | 44-51 (+ 42-43 from screening) | `results/confirmatory/main_<ds>/` |
| Ablation: 8 variants | `... --name abl_<variant>_<ds> --datasets <ds> <switches> --set n_runs=5 seed=42` | 42-46 | `results/ablation/` |
| Sensitivity: w, c, beta | `... --name sens_<setting>_<ds> --datasets <ds> --methods DMGSA --set n_runs=3 seed=42 <value>` | 42-44 | `results/sensitivity/` |

Ablation switches (`<variant>`): `full` = `--methods DMGSA`; `views` = `--methods PcMGSA MGSA`
(kPCA view only / raw view only); `noprior` = `optim.mgsa_use_prior=false`; `noobl` = `optim.mgsa_obl=false`;
`nomem` = `optim.mgsa_c_mem=0`; `sigmoid` = `optim.mgsa_transfer=sigmoid`; `nols` = `optim.mgsa_ls_every=100000`;
`norestart` = `optim.mgsa_restart=100000`.
Sensitivity settings (NSL-KDD, CIC-IDS2017, Edge-IIoTset): `optim.w_acc` 0.90 / 0.99, `optim.mgsa_c_mem` 0.5 / 2.0,
`optim.mgsa_init_bias` 0.4 / 1.0; the default setting is the ablation control `abl_full_<ds>` (seeds 42-44).
`scripts/run_paper_experiments.py` runs the complete list in this order and is resumable.

## Where each table and figure comes from

Output paths are relative to the `--out` folder of `dmgsa-svm paper`. TikZ figures are drawn by the
two scripts in `scripts/` from these outputs:

```bash
python scripts/make_tikz_figures.py results/screening paper_outputs/summary paper_outputs/tikz
python scripts/make_tikz_q1.py paper_outputs/summary paper_outputs/tikz
```

| Paper | Content | Output |
|---|---|---|
| Fig. 1 | Framework diagram | drawn by hand (`docs/framework.png`) |
| Table 4 | Datasets after cleaning | `dmgsa-svm info --data data` |
| Table 5 | Parameter settings | `configs/medium.yaml` |
| Table 6 | CV accuracy, 14 methods | `tables/screening_cv_accuracy.csv` |
| Fig. 2 | CV accuracy heat map | `tikz/fig_heatmap.tex` (also `results/screening/heatmap_cv_accuracy.png`) |
| Table 7 | CV accuracy, DR, FPR, F1, AUC of DMGSA, PcGSA, GSA | `tables/screening_cv_{accuracy,dr,fpr,f1,auc}.csv` |
| Tables 8-10 | Held-out accuracy, FPR, AUC | `tables/screening_test_{accuracy,fpr,auc}.csv` |
| Fig. 3 | ROC curves | `tikz/fig_roc.tex` (from `results/screening/<ds>/roc_run0.json`) |
| Table 11 | CV accuracy per kernel | `tables/kernels.csv` |
| Fig. 4, Table 12 | Raw / kPCA composition, linear-kernel FPR | `tikz/fig_composition.tex`, `tables/views.csv` |
| Table 13 | Search dynamics | `tables/stagnation.csv` |
| Fig. 5 | Convergence curves | `tikz/fig_convergence.tex` |
| Fig. 6 | Fold-level DR / FPR box plots | `tikz/fig_boxplots.tex` |
| Fig. 7 | Runtime per dataset | `tikz/fig_runtime_ds.tex` |
| Fig. 8 | Quality-cost trade-off | `tikz/fig_tradeoff.tex` |
| Fig. 9 | Critical-difference diagrams | `tikz/fig_cd.tex` |
| Table 14 | Wilcoxon + Holm, 14 observations | `tables/wilcoxon.tex` / `.csv` |
| Table 15 | Bayesian signed-rank test | `tables/bayes.tex` / `.csv` (see note) |
| Table 16 | Corrected resampled t-test | `tables/nbtest.tex` / `.csv` |
| Fig. 10 | DMGSA minus PcGSA | `tikz/fig_delta.tex` |
| Table 17, Fig. 11 | Overall ranking | `tables/overall.csv`, `tikz/fig_overall.tex` |
| Table 18 | Ten runs, mean +- sd | `tables/tenruns.tex` |
| Fig. 12 | Ten-run box plots | `tikz/fig_tenruns.tex`, `figures/tenruns_boxplots.pdf` |
| Table 19 | Ten-run Wilcoxon, A12 | `tables/wilcoxon10.tex`, `summary/wilcoxon_tenruns.csv` |
| Table 20 | Friedman, k = 4 | `tables/friedman10.tex` |
| Table 21 | Ten-run CV accuracy per kernel | `tables/kernels10.tex` |
| Table 22, Fig. 13 | Ablation | `tables/ablation.tex`, `tikz/fig_ablation.tex`, `figures/ablation.pdf` |
| Table 23, Fig. 14 | Sensitivity | `tables/sensitivity.tex`, `tikz/fig_sensitivity.tex`, `figures/sensitivity.pdf` |
| Tables S1-S4 | Held-out DR, F1, subset size, runtime | `tables/screening_{test_dr,test_f1,n_selected,runtime}.csv` |
| Table S5 | Ablation per dataset | `tables/ablation_ds.tex` |

The LaTeX tables in the paper were edited for layout (captions, column widths); the numbers are
the ones produced here.

## What has been checked

* The seven LaTeX tables and five CSV summaries of the confirmatory, ablation and sensitivity
  studies, rebuilt from the raw runs, are byte-identical to the stored versions in `results/paper/`
  (`tests/test_paper_outputs.py`).
* The screening tables (Tables 6-14, 16, 17 and S1-S4) reproduce the values printed in the paper.
* Table 15 (Bayesian signed-rank test) is a Monte Carlo estimate; this implementation (prior
  weight 1, 50,000 samples, seed 0) gives posterior probabilities within 0.03 of the printed ones
  (mean absolute difference 0.009).
* Fresh runs of the package with seed 42 on NSL-KDD and RT-IoT2022 (DMGSA, PcGSA, GWO) give
  fold-level, held-out and convergence records identical to the stored screening results, with the
  library versions listed in `requirements.txt`. Other versions of scikit-learn or NumPy can change
  the last digits.
* Runtimes depend on the machine. The published runs used a 4-core machine; see
  `results/paper/run_log.txt` for the wall-clock time of each step.
