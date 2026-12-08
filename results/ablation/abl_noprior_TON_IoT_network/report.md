# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.88 ±0.29 | 99.17 ±0.33 | 2.04 ±0.23 | 0.83 ±0.33 | 99.37 ±0.07 | 99.26 ±0.19 | 99.49 ±0.32 |
| SVM-P | DMGSA | 99.02 ±0.19 | 99.34 ±0.22 | 2.01 ±0.45 | 0.66 ±0.22 | 99.38 ±0.14 | 99.36 ±0.12 | 99.31 ±0.30 |
| SVM-L | DMGSA | 85.26 ±4.38 | 95.28 ±3.30 | 47.00 ±24.10 | 4.72 ±3.30 | 87.12 ±5.80 | 90.86 ±2.47 | 82.94 ±8.32 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 8.6/78 | 99.03 | 98.77 | 99.15 | 2.45 | 99.19 | 99.54 | 36.89 |
| SVM-P | DMGSA | 8.6/78 | 99.22 | 98.83 | 99.26 | 2.57 | 99.23 | 99.27 | 36.91 |
| SVM-L | DMGSA | 8.6/78 | 85.38 | 85.46 | 95.49 | 46.84 | 91.00 | 81.10 | 37.66 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.43 | 99.48 | 99.04 | 99.26 | 99.21 | 99.13 | 99.08 | 98.91 | 99.08 | 99.04 |
| DMGSA | FPR | 1.83 | 2.39 | 1.83 | 1.55 | 2.25 | 1.97 | 2.25 | 1.83 | 2.66 | 1.82 |
| DMGSA | FNR | 0.57 | 0.52 | 0.96 | 0.74 | 0.79 | 0.87 | 0.92 | 1.09 | 0.92 | 0.96 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
