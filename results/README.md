# Results

Raw outputs of every run reported in the paper. Each run folder holds `config.json` (the full
configuration), `report.md` and, per dataset:

| File | Content |
|---|---|
| `folds.csv` | 10-fold CV metrics of every method, kernel, run and fold (accuracy, DR, FPR, FNR, precision, F1, AUC, confusion counts) |
| `holdout.csv` | held-out test metrics per method, kernel and run, plus subset size, fitness and runtimes (s) |
| `curves.csv` | best-so-far fitness per iteration of every search |
| `selections.json` | selected columns of every search (for DMGSA, columns `< dim/2` are raw attributes, the rest kPCA components) |
| `roc_run0.json` | held-out ROC curves of the first run |
| `*.png` | per-dataset convergence, DR box plot and ROC figures |

| Folder | Study | Methods | Seeds |
|---|---|---|---|
| `screening/` | all 14 methods on 7 datasets, with the cross-dataset report and figures | 14 | 42-43 |
| `confirmatory/main_<dataset>/` | extra runs of the four leading methods | DMGSA, PcGSA, GWO, GA | 44-51 |
| `ablation/abl_<variant>_<dataset>/` | DMGSA with one component removed (`full` = control) | DMGSA variants | 42-46 |
| `sensitivity/sens_<setting>_<dataset>/` | DMGSA with one parameter changed | DMGSA | 42-44 |
| `paper/` | tables (`.tex`), run-level summaries (`.csv`) and figures (`.pdf`) of the confirmatory, ablation and sensitivity studies as used in the paper, and `run_log.txt` (start and end time of each run) | | |

Values in `folds.csv` and `holdout.csv` are fractions (0-1); the summaries in `paper/summary/` are in %.
Rebuild every table and figure with `dmgsa-svm paper --results results --out paper_outputs`
(see `docs/REPRODUCIBILITY.md`).
