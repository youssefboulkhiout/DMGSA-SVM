# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.64 ±0.13 | 99.69 ±0.08 | 0.54 ±0.39 | 0.31 ±0.08 | 99.87 ±0.10 | 99.78 ±0.08 | 99.95 ±0.05 |
| SVM-P | DMGSA | 99.64 ±0.12 | 99.75 ±0.11 | 0.81 ±0.24 | 0.25 ±0.11 | 99.80 ±0.06 | 99.78 ±0.08 | 99.67 ±0.27 |
| SVM-L | DMGSA | 97.46 ±1.43 | 99.34 ±0.39 | 10.19 ±8.84 | 0.66 ±0.39 | 97.59 ±2.06 | 98.44 ±0.86 | 94.24 ±4.85 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 8.8/82 | 99.81 | 92.60 | 91.02 | 0.84 | 95.20 | 95.11 | 26.06 |
| SVM-P | DMGSA | 8.8/82 | 99.86 | 92.69 | 91.15 | 0.92 | 95.26 | 94.22 | 26.07 |
| SVM-L | DMGSA | 8.8/82 | 97.50 | 90.05 | 90.50 | 11.83 | 93.51 | 87.69 | 26.30 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.54 | 99.75 | 99.59 | 99.83 | 99.59 | 99.71 | 99.92 | 99.42 | 99.71 | 99.83 |
| DMGSA | FPR | 0.67 | 0.34 | 0.17 | 0.51 | 1.02 | 0.85 | 0.17 | 0.34 | 1.02 | 0.34 |
| DMGSA | FNR | 0.46 | 0.25 | 0.41 | 0.17 | 0.41 | 0.29 | 0.08 | 0.58 | 0.29 | 0.17 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
