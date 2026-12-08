# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.64 ±0.09 | 99.64 ±0.09 | 0.37 ±0.19 | 0.36 ±0.09 | 99.91 ±0.05 | 99.78 ±0.06 | 99.91 ±0.10 |
| SVM-P | DMGSA | 99.63 ±0.09 | 99.74 ±0.04 | 0.83 ±0.37 | 0.26 ±0.04 | 99.80 ±0.09 | 99.77 ±0.06 | 99.65 ±0.25 |
| SVM-L | DMGSA | 98.06 ±0.39 | 98.84 ±0.51 | 5.10 ±3.26 | 1.16 ±0.51 | 98.76 ±0.79 | 98.80 ±0.24 | 97.54 ±2.62 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 8.4/82 | 99.78 | 90.97 | 89.01 | 0.94 | 94.04 | 97.20 | 26.29 |
| SVM-P | DMGSA | 8.4/82 | 99.84 | 92.20 | 90.61 | 1.25 | 94.92 | 96.23 | 26.31 |
| SVM-L | DMGSA | 8.4/82 | 98.15 | 89.64 | 88.00 | 3.57 | 93.09 | 96.08 | 26.44 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.75 | 99.71 | 99.71 | 99.79 | 99.54 | 99.54 | 99.71 | 99.38 | 99.67 | 99.63 |
| DMGSA | FPR | 0.34 | 0.51 | 0.17 | 0.17 | 0.34 | 1.02 | 0.17 | 0.17 | 0.17 | 0.68 |
| DMGSA | FNR | 0.25 | 0.29 | 0.29 | 0.21 | 0.46 | 0.46 | 0.29 | 0.62 | 0.33 | 0.37 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
