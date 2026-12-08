# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.99.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.63 ±0.07 | 98.53 ±0.28 | 1.29 ±0.35 | 1.47 ±0.28 | 98.53 ±0.39 | 98.52 ±0.07 | 99.82 ±0.01 |
| SVM-P | DMGSA | 98.83 ±0.15 | 98.81 ±0.07 | 1.15 ±0.22 | 1.19 ±0.07 | 98.68 ±0.25 | 98.74 ±0.16 | 99.59 ±0.08 |
| SVM-L | DMGSA | 94.91 ±2.21 | 94.56 ±1.56 | 4.79 ±2.81 | 5.44 ±1.56 | 94.55 ±3.11 | 94.54 ±2.33 | 98.26 ±1.22 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 21.3/82 | 99.07 | 76.84 | 61.24 | 2.55 | 75.04 | 94.23 | 43.21 |
| SVM-P | DMGSA | 21.3/82 | 99.49 | 79.11 | 65.26 | 2.58 | 78.04 | 87.36 | 43.23 |
| SVM-L | DMGSA | 21.3/82 | 95.23 | 77.70 | 66.70 | 7.77 | 77.22 | 89.12 | 43.54 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.57 | 99.28 | 98.09 | 98.21 | 98.45 | 98.92 | 97.85 | 98.93 | 98.09 | 98.93 |
| DMGSA | FPR | 1.25 | 0.62 | 1.45 | 1.77 | 1.25 | 1.25 | 0.83 | 1.87 | 1.04 | 1.56 |
| DMGSA | FNR | 1.43 | 0.72 | 1.91 | 1.79 | 1.55 | 1.08 | 2.15 | 1.07 | 1.91 | 1.07 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
