# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.33 ±0.38 | 97.71 ±0.78 | 1.12 ±0.41 | 2.29 ±0.78 | 98.71 ±0.46 | 98.20 ±0.41 | 99.74 ±0.09 |
| SVM-P | DMGSA | 98.46 ±0.33 | 98.19 ±0.90 | 1.30 ±0.42 | 1.81 ±0.90 | 98.52 ±0.47 | 98.35 ±0.37 | 99.49 ±0.15 |
| SVM-L | DMGSA | 93.10 ±0.55 | 92.98 ±0.83 | 6.78 ±0.91 | 7.02 ±0.83 | 92.30 ±0.94 | 92.62 ±0.58 | 96.58 ±1.59 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 15.0/82 | 98.64 | 76.87 | 61.45 | 2.77 | 75.12 | 89.82 | 42.84 |
| SVM-P | DMGSA | 15.0/82 | 99.20 | 78.01 | 63.48 | 2.79 | 76.65 | 84.20 | 42.85 |
| SVM-L | DMGSA | 15.0/82 | 93.23 | 76.66 | 64.06 | 6.69 | 75.64 | 87.10 | 43.28 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 97.64 | 98.00 | 97.50 | 97.63 | 97.63 | 98.64 | 96.85 | 97.78 | 97.78 | 97.64 |
| DMGSA | FPR | 1.31 | 0.56 | 1.37 | 1.31 | 0.93 | 0.69 | 0.87 | 1.50 | 1.00 | 1.69 |
| DMGSA | FNR | 2.36 | 2.00 | 2.50 | 2.37 | 2.37 | 1.36 | 3.15 | 2.22 | 2.22 | 2.36 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
