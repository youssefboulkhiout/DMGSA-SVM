# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.29 ±0.52 | 97.48 ±1.18 | 1.01 ±0.15 | 2.52 ±1.18 | 98.83 ±0.17 | 98.14 ±0.58 | 99.74 ±0.04 |
| SVM-P | DMGSA | 98.46 ±0.39 | 97.96 ±0.80 | 1.10 ±0.14 | 2.04 ±0.80 | 98.73 ±0.16 | 98.34 ±0.43 | 99.49 ±0.11 |
| SVM-L | DMGSA | 94.24 ±1.22 | 93.02 ±1.70 | 4.70 ±1.94 | 6.98 ±1.70 | 94.57 ±2.11 | 93.76 ±1.31 | 97.46 ±0.47 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.8/82 | 98.63 | 77.83 | 63.13 | 2.75 | 76.38 | 92.61 | 33.35 |
| SVM-P | DMGSA | 15.8/82 | 99.08 | 78.53 | 64.39 | 2.79 | 77.24 | 87.29 | 33.34 |
| SVM-L | DMGSA | 15.8/82 | 94.42 | 75.58 | 63.13 | 7.98 | 74.51 | 89.34 | 33.63 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.35 | 98.57 | 96.99 | 97.63 | 97.20 | 98.14 | 96.56 | 97.64 | 97.42 | 97.28 |
| DMGSA | FPR | 1.25 | 0.62 | 1.12 | 1.25 | 0.93 | 0.69 | 0.56 | 1.37 | 0.87 | 1.44 |
| DMGSA | FNR | 2.65 | 1.43 | 3.01 | 2.37 | 2.80 | 1.86 | 3.44 | 2.36 | 2.58 | 2.72 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
