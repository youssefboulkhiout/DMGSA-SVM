# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.40 ±0.28 | 98.17 ±0.58 | 1.40 ±0.18 | 1.83 ±0.58 | 98.40 ±0.20 | 98.28 ±0.30 | 99.80 ±0.05 |
| SVM-P | DMGSA | 98.66 ±0.30 | 98.46 ±0.50 | 1.17 ±0.25 | 1.54 ±0.50 | 98.66 ±0.29 | 98.56 ±0.33 | 99.59 ±0.07 |
| SVM-L | DMGSA | 94.40 ±0.51 | 92.70 ±0.83 | 4.11 ±1.43 | 7.30 ±0.83 | 95.21 ±1.59 | 93.91 ±0.51 | 97.50 ±0.85 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.6/82 | 98.89 | 75.79 | 59.44 | 2.60 | 73.64 | 92.19 | 35.53 |
| SVM-P | DMGSA | 15.6/82 | 99.27 | 77.01 | 61.60 | 2.62 | 75.29 | 83.11 | 35.53 |
| SVM-L | DMGSA | 15.6/82 | 94.46 | 77.79 | 64.29 | 4.37 | 76.58 | 87.45 | 35.82 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.85 | 98.21 | 98.14 | 98.06 | 98.42 | 98.71 | 98.35 | 97.85 | 97.85 | 98.28 |
| DMGSA | FPR | 2.00 | 0.94 | 1.50 | 1.68 | 1.43 | 0.87 | 1.06 | 1.44 | 1.06 | 2.00 |
| DMGSA | FNR | 2.15 | 1.79 | 1.86 | 1.94 | 1.58 | 1.29 | 1.65 | 2.15 | 2.15 | 1.72 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
