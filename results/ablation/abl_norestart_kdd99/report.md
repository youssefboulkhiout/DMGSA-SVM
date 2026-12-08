# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.65 ±0.12 | 99.66 ±0.13 | 0.39 ±0.23 | 0.34 ±0.13 | 99.90 ±0.06 | 99.78 ±0.07 | 99.87 ±0.07 |
| SVM-P | DMGSA | 99.55 ±0.17 | 99.71 ±0.14 | 1.10 ±0.55 | 0.29 ±0.14 | 99.73 ±0.13 | 99.72 ±0.10 | 99.50 ±0.32 |
| SVM-L | DMGSA | 97.75 ±1.72 | 99.08 ±0.83 | 7.65 ±10.43 | 0.92 ±0.83 | 98.20 ±2.39 | 98.62 ±1.03 | 94.72 ±7.66 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 8.0/82 | 99.75 | 90.40 | 88.24 | 0.68 | 93.57 | 96.63 | 23.21 |
| SVM-P | DMGSA | 8.0/82 | 99.83 | 91.60 | 89.81 | 1.01 | 94.48 | 94.34 | 23.41 |
| SVM-L | DMGSA | 8.0/82 | 97.76 | 91.32 | 90.30 | 4.50 | 94.36 | 93.49 | 23.48 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.75 | 99.67 | 99.67 | 99.67 | 99.34 | 99.83 | 99.83 | 99.34 | 99.63 | 99.83 |
| DMGSA | FPR | 0.00 | 0.51 | 0.17 | 0.51 | 0.17 | 0.68 | 0.68 | 0.17 | 0.34 | 0.68 |
| DMGSA | FNR | 0.25 | 0.33 | 0.33 | 0.33 | 0.66 | 0.17 | 0.17 | 0.66 | 0.37 | 0.17 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
