# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.43 ±0.36 | 97.85 ±0.83 | 1.07 ±0.24 | 2.15 ±0.83 | 98.76 ±0.27 | 98.30 ±0.40 | 99.77 ±0.04 |
| SVM-P | DMGSA | 98.63 ±0.28 | 98.22 ±0.80 | 1.00 ±0.34 | 1.78 ±0.80 | 98.85 ±0.38 | 98.53 ±0.31 | 99.59 ±0.06 |
| SVM-L | DMGSA | 93.52 ±1.13 | 93.05 ±0.97 | 6.07 ±2.45 | 6.95 ±0.97 | 93.13 ±2.59 | 93.05 ±1.11 | 96.78 ±1.04 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 13.4/82 | 98.87 | 78.13 | 63.63 | 2.70 | 76.79 | 91.19 | 39.92 |
| SVM-P | DMGSA | 13.4/82 | 99.23 | 78.37 | 64.16 | 2.86 | 77.12 | 85.00 | 39.95 |
| SVM-L | DMGSA | 13.4/82 | 93.58 | 79.77 | 68.43 | 5.26 | 79.37 | 88.45 | 40.25 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.71 | 98.43 | 97.64 | 97.63 | 97.85 | 98.57 | 97.71 | 97.64 | 97.57 | 97.78 |
| DMGSA | FPR | 1.37 | 0.69 | 1.25 | 1.25 | 0.87 | 0.81 | 0.87 | 0.87 | 1.12 | 1.62 |
| DMGSA | FNR | 2.29 | 1.57 | 2.36 | 2.37 | 2.15 | 1.43 | 2.29 | 2.36 | 2.43 | 2.22 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
