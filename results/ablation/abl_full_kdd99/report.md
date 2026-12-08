# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.57 ±0.23 | 99.58 ±0.24 | 0.49 ±0.28 | 0.42 ±0.24 | 99.88 ±0.07 | 99.73 ±0.14 | 99.87 ±0.05 |
| SVM-P | DMGSA | 99.52 ±0.19 | 99.66 ±0.20 | 1.03 ±0.54 | 0.34 ±0.20 | 99.75 ±0.13 | 99.70 ±0.12 | 99.54 ±0.29 |
| SVM-L | DMGSA | 97.75 ±1.72 | 99.09 ±0.85 | 7.72 ±10.38 | 0.91 ±0.85 | 98.19 ±2.38 | 98.62 ±1.03 | 94.71 ±7.66 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 7.8/82 | 99.71 | 88.28 | 85.62 | 0.70 | 92.01 | 97.26 | 25.60 |
| SVM-P | DMGSA | 7.8/82 | 99.76 | 90.57 | 88.57 | 1.15 | 93.76 | 94.31 | 25.79 |
| SVM-L | DMGSA | 7.8/82 | 97.77 | 91.52 | 90.54 | 4.44 | 94.50 | 93.49 | 25.92 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.67 | 99.63 | 99.59 | 99.50 | 99.29 | 99.79 | 99.63 | 99.29 | 99.63 | 99.83 |
| DMGSA | FPR | 0.34 | 0.51 | 0.17 | 0.68 | 0.34 | 0.68 | 0.68 | 0.34 | 0.51 | 0.68 |
| DMGSA | FNR | 0.33 | 0.37 | 0.41 | 0.50 | 0.71 | 0.21 | 0.37 | 0.71 | 0.37 | 0.17 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
