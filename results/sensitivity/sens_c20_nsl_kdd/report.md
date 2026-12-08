# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.44 ±0.48 | 97.93 ±0.76 | 1.11 ±0.27 | 2.07 ±0.76 | 98.72 ±0.32 | 98.32 ±0.53 | 99.73 ±0.08 |
| SVM-P | DMGSA | 98.50 ±0.35 | 97.95 ±0.97 | 1.02 ±0.25 | 2.05 ±0.97 | 98.83 ±0.28 | 98.38 ±0.39 | 99.63 ±0.16 |
| SVM-L | DMGSA | 94.93 ±0.29 | 93.02 ±1.11 | 3.40 ±0.47 | 6.98 ±1.11 | 96.00 ±0.48 | 94.47 ±0.37 | 97.76 ±1.24 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.0/82 | 98.71 | 76.97 | 61.45 | 2.52 | 75.23 | 91.79 | 44.06 |
| SVM-P | DMGSA | 15.0/82 | 99.06 | 78.39 | 64.04 | 2.65 | 77.11 | 86.40 | 44.06 |
| SVM-L | DMGSA | 15.0/82 | 95.04 | 79.20 | 65.25 | 2.37 | 78.10 | 86.11 | 44.36 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.49 | 98.69 | 98.09 | 97.73 | 98.21 | 97.49 | 96.89 | 98.09 | 98.33 | 98.33 |
| DMGSA | FPR | 1.14 | 0.31 | 1.46 | 1.87 | 0.93 | 0.93 | 0.73 | 1.14 | 1.25 | 1.35 |
| DMGSA | FNR | 2.51 | 1.31 | 1.91 | 2.27 | 1.79 | 2.51 | 3.11 | 1.91 | 1.67 | 1.67 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
