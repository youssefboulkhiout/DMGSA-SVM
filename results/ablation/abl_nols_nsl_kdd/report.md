# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.54 ±0.34 | 98.04 ±0.85 | 1.02 ±0.37 | 1.96 ±0.85 | 98.82 ±0.41 | 98.42 ±0.38 | 99.77 ±0.05 |
| SVM-P | DMGSA | 98.69 ±0.20 | 98.41 ±0.63 | 1.06 ±0.22 | 1.59 ±0.63 | 98.78 ±0.25 | 98.59 ±0.22 | 99.61 ±0.03 |
| SVM-L | DMGSA | 94.58 ±0.94 | 93.50 ±0.84 | 4.47 ±1.11 | 6.50 ±0.84 | 94.83 ±1.24 | 94.14 ±1.00 | 98.12 ±0.61 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.8/82 | 98.92 | 76.62 | 60.85 | 2.53 | 74.75 | 90.65 | 40.41 |
| SVM-P | DMGSA | 15.8/82 | 99.33 | 78.49 | 64.27 | 2.71 | 77.26 | 85.21 | 40.42 |
| SVM-L | DMGSA | 15.8/82 | 94.76 | 76.35 | 63.01 | 6.03 | 75.19 | 87.86 | 40.68 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.92 | 98.00 | 97.92 | 98.28 | 98.35 | 99.07 | 97.13 | 98.00 | 97.85 | 97.85 |
| DMGSA | FPR | 1.12 | 0.56 | 1.25 | 1.12 | 1.06 | 0.87 | 0.56 | 1.31 | 0.87 | 1.50 |
| DMGSA | FNR | 2.08 | 2.00 | 2.08 | 1.72 | 1.65 | 0.93 | 2.87 | 2.00 | 2.15 | 2.15 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
