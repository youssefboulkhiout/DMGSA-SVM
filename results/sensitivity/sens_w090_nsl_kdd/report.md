# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.9.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.41 ±0.20 | 97.99 ±0.42 | 1.23 ±0.05 | 2.01 ±0.42 | 98.59 ±0.06 | 98.29 ±0.22 | 99.71 ±0.07 |
| SVM-P | DMGSA | 98.43 ±0.19 | 98.14 ±0.56 | 1.32 ±0.28 | 1.86 ±0.56 | 98.49 ±0.31 | 98.31 ±0.21 | 99.45 ±0.14 |
| SVM-L | DMGSA | 88.19 ±7.82 | 88.04 ±13.18 | 11.67 ±5.57 | 11.96 ±13.18 | 86.73 ±6.45 | 87.15 ±9.18 | 90.98 ±8.72 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 12.7/82 | 98.87 | 77.84 | 63.20 | 2.82 | 76.45 | 91.64 | 43.15 |
| SVM-P | DMGSA | 12.7/82 | 99.13 | 78.53 | 64.77 | 3.30 | 77.44 | 85.23 | 43.18 |
| SVM-L | DMGSA | 12.7/82 | 88.27 | 80.50 | 73.73 | 10.55 | 81.11 | 86.59 | 43.87 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.09 | 98.57 | 98.33 | 98.09 | 98.09 | 97.73 | 97.37 | 97.97 | 97.97 | 97.74 |
| DMGSA | FPR | 1.14 | 0.42 | 1.14 | 1.66 | 1.66 | 0.73 | 1.45 | 1.35 | 1.25 | 1.46 |
| DMGSA | FNR | 1.91 | 1.43 | 1.67 | 1.91 | 1.91 | 2.27 | 2.63 | 2.03 | 2.03 | 2.26 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
