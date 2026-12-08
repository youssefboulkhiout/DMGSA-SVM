# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.64 ±0.12 | 99.66 ±0.09 | 0.42 ±0.26 | 0.34 ±0.09 | 99.90 ±0.06 | 99.78 ±0.07 | 99.95 ±0.03 |
| SVM-P | DMGSA | 99.54 ±0.19 | 99.69 ±0.13 | 1.08 ±0.55 | 0.31 ±0.13 | 99.74 ±0.13 | 99.71 ±0.12 | 99.56 ±0.18 |
| SVM-L | DMGSA | 98.27 ±0.69 | 98.89 ±0.54 | 4.23 ±4.07 | 1.11 ±0.54 | 98.97 ±0.97 | 98.93 ±0.42 | 97.89 ±2.22 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 11.6/82 | 99.83 | 92.72 | 91.09 | 0.55 | 95.27 | 97.24 | 50.69 |
| SVM-P | DMGSA | 11.6/82 | 99.87 | 92.71 | 91.19 | 0.99 | 95.27 | 96.22 | 50.72 |
| SVM-L | DMGSA | 11.6/82 | 98.38 | 88.10 | 85.73 | 2.07 | 91.95 | 95.12 | 50.95 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.63 | 99.63 | 99.83 | 99.59 | 99.59 | 99.67 | 99.83 | 99.46 | 99.71 | 99.67 |
| DMGSA | FPR | 0.84 | 0.34 | 0.17 | 0.51 | 0.34 | 0.34 | 0.34 | 0.34 | 0.68 | 0.34 |
| DMGSA | FNR | 0.37 | 0.37 | 0.17 | 0.41 | 0.41 | 0.33 | 0.17 | 0.54 | 0.29 | 0.33 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
