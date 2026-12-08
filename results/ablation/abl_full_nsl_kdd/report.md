# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.41 ±0.28 | 98.23 ±0.57 | 1.43 ±0.24 | 1.77 ±0.57 | 98.36 ±0.27 | 98.29 ±0.31 | 99.81 ±0.05 |
| SVM-P | DMGSA | 98.72 ±0.28 | 98.63 ±0.58 | 1.20 ±0.32 | 1.37 ±0.58 | 98.62 ±0.36 | 98.62 ±0.30 | 99.60 ±0.08 |
| SVM-L | DMGSA | 94.07 ±1.00 | 92.95 ±0.99 | 4.96 ±2.53 | 7.05 ±0.99 | 94.33 ±2.67 | 93.60 ±0.96 | 97.10 ±1.12 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.4/82 | 98.90 | 75.85 | 59.58 | 2.65 | 73.73 | 92.05 | 38.90 |
| SVM-P | DMGSA | 15.4/82 | 99.30 | 77.54 | 62.54 | 2.64 | 75.96 | 83.69 | 38.91 |
| SVM-L | DMGSA | 15.4/82 | 94.10 | 77.95 | 65.32 | 5.37 | 77.02 | 89.29 | 39.22 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.92 | 98.28 | 98.07 | 98.21 | 98.42 | 98.71 | 98.42 | 98.07 | 97.92 | 98.28 |
| DMGSA | FPR | 2.00 | 0.94 | 1.37 | 1.62 | 1.50 | 1.00 | 1.37 | 1.37 | 1.06 | 2.06 |
| DMGSA | FNR | 2.08 | 1.72 | 1.93 | 1.79 | 1.58 | 1.29 | 1.58 | 1.93 | 2.08 | 1.72 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
