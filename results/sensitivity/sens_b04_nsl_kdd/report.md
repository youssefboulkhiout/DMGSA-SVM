# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.61 ±0.18 | 98.45 ±0.20 | 1.25 ±0.30 | 1.55 ±0.20 | 98.57 ±0.34 | 98.51 ±0.20 | 99.74 ±0.06 |
| SVM-P | DMGSA | 98.52 ±0.25 | 98.33 ±0.42 | 1.31 ±0.24 | 1.67 ±0.42 | 98.50 ±0.27 | 98.41 ±0.27 | 99.53 ±0.04 |
| SVM-L | DMGSA | 92.92 ±1.72 | 94.04 ±1.64 | 8.06 ±1.97 | 5.96 ±1.64 | 91.09 ±2.06 | 92.52 ±1.78 | 97.52 ±0.62 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.7/82 | 98.98 | 76.27 | 60.28 | 2.60 | 74.28 | 92.76 | 39.78 |
| SVM-P | DMGSA | 15.7/82 | 99.32 | 77.40 | 62.23 | 2.55 | 75.76 | 88.59 | 39.77 |
| SVM-L | DMGSA | 15.7/82 | 93.13 | 76.29 | 64.03 | 7.52 | 75.32 | 90.34 | 40.12 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.69 | 98.57 | 98.69 | 98.33 | 98.69 | 98.69 | 97.37 | 97.97 | 98.69 | 98.81 |
| DMGSA | FPR | 1.46 | 0.52 | 1.56 | 1.66 | 1.14 | 1.25 | 1.35 | 1.15 | 1.15 | 1.25 |
| DMGSA | FNR | 1.31 | 1.43 | 1.31 | 1.67 | 1.31 | 1.31 | 2.63 | 2.03 | 1.31 | 1.19 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
