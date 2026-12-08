# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.68 ±0.12 | 99.69 ±0.12 | 0.34 ±0.22 | 0.31 ±0.12 | 99.92 ±0.05 | 99.80 ±0.07 | 99.95 ±0.03 |
| SVM-P | DMGSA | 99.66 ±0.11 | 99.79 ±0.06 | 0.86 ±0.37 | 0.21 ±0.06 | 99.79 ±0.09 | 99.79 ±0.07 | 99.65 ±0.12 |
| SVM-L | DMGSA | 98.49 ±0.32 | 98.96 ±0.47 | 3.42 ±2.04 | 1.04 ±0.47 | 99.16 ±0.49 | 99.06 ±0.20 | 98.98 ±0.93 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 9.2/82 | 99.86 | 92.59 | 90.89 | 0.39 | 95.18 | 96.04 | 26.10 |
| SVM-P | DMGSA | 9.2/82 | 99.91 | 92.64 | 91.05 | 0.78 | 95.22 | 95.00 | 26.12 |
| SVM-L | DMGSA | 9.2/82 | 98.56 | 85.74 | 82.84 | 2.28 | 90.20 | 94.85 | 26.28 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.67 | 99.79 | 99.67 | 99.63 | 99.59 | 99.88 | 99.79 | 99.42 | 99.75 | 99.71 |
| DMGSA | FPR | 0.17 | 0.85 | 0.34 | 0.68 | 0.17 | 0.51 | 0.17 | 0.00 | 0.34 | 0.17 |
| DMGSA | FNR | 0.33 | 0.21 | 0.33 | 0.37 | 0.41 | 0.12 | 0.21 | 0.58 | 0.25 | 0.29 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
