# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.49 ±0.18 | 98.21 ±0.19 | 1.26 ±0.31 | 1.79 ±0.19 | 98.56 ±0.35 | 98.38 ±0.20 | 99.74 ±0.03 |
| SVM-P | DMGSA | 98.69 ±0.21 | 98.50 ±0.35 | 1.14 ±0.11 | 1.50 ±0.35 | 98.69 ±0.13 | 98.59 ±0.23 | 99.55 ±0.06 |
| SVM-L | DMGSA | 94.26 ±2.21 | 94.12 ±0.55 | 5.62 ±4.57 | 5.88 ±0.55 | 93.78 ±4.78 | 93.89 ±2.17 | 96.81 ±1.54 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.3/82 | 99.02 | 78.51 | 64.21 | 2.60 | 77.21 | 94.35 | 41.53 |
| SVM-P | DMGSA | 15.3/82 | 99.37 | 78.95 | 65.05 | 2.68 | 77.81 | 84.58 | 41.52 |
| SVM-L | DMGSA | 15.3/82 | 94.29 | 78.12 | 67.43 | 7.75 | 77.77 | 87.37 | 41.89 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.49 | 98.33 | 98.57 | 98.45 | 98.57 | 98.21 | 97.37 | 98.33 | 98.21 | 98.57 |
| DMGSA | FPR | 1.04 | 0.52 | 1.35 | 1.97 | 1.35 | 1.35 | 0.73 | 1.56 | 1.14 | 1.56 |
| DMGSA | FNR | 2.51 | 1.67 | 1.43 | 1.55 | 1.43 | 1.79 | 2.63 | 1.67 | 1.79 | 1.43 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
