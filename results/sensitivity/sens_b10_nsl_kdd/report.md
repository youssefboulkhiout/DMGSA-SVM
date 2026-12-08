# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.58 ±0.08 | 98.34 ±0.39 | 1.21 ±0.47 | 1.66 ±0.39 | 98.62 ±0.52 | 98.48 ±0.08 | 99.78 ±0.02 |
| SVM-P | DMGSA | 98.72 ±0.14 | 98.44 ±0.37 | 1.04 ±0.18 | 1.56 ±0.37 | 98.81 ±0.20 | 98.62 ±0.15 | 99.53 ±0.09 |
| SVM-L | DMGSA | 94.23 ±0.40 | 93.17 ±2.48 | 4.85 ±2.33 | 6.83 ±2.48 | 94.46 ±2.44 | 93.75 ±0.43 | 97.53 ±0.31 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 13.7/82 | 98.98 | 79.27 | 65.67 | 2.75 | 78.29 | 93.69 | 39.96 |
| SVM-P | DMGSA | 13.7/82 | 99.32 | 80.79 | 68.34 | 2.77 | 80.15 | 88.27 | 39.98 |
| SVM-L | DMGSA | 13.7/82 | 94.38 | 77.79 | 65.44 | 5.88 | 76.78 | 91.60 | 40.26 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.97 | 99.16 | 97.97 | 98.09 | 98.92 | 98.57 | 97.37 | 98.33 | 98.45 | 98.57 |
| DMGSA | FPR | 1.04 | 0.31 | 1.45 | 1.87 | 1.25 | 1.14 | 0.62 | 1.87 | 1.15 | 1.35 |
| DMGSA | FNR | 2.03 | 0.84 | 2.03 | 1.91 | 1.08 | 1.43 | 2.63 | 1.67 | 1.55 | 1.43 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
