# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.92 ±0.15 | 99.20 ±0.32 | 2.00 ±0.77 | 0.80 ±0.32 | 99.38 ±0.24 | 99.29 ±0.10 | 99.44 ±0.25 |
| SVM-P | DMGSA | 98.97 ±0.23 | 99.29 ±0.36 | 2.05 ±0.43 | 0.71 ±0.36 | 99.36 ±0.13 | 99.32 ±0.15 | 99.23 ±0.21 |
| SVM-L | DMGSA | 88.34 ±3.81 | 95.73 ±3.86 | 35.43 ±21.80 | 4.27 ±3.86 | 90.08 ±5.36 | 92.65 ±2.18 | 83.93 ±10.53 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 8.4/78 | 99.07 | 98.94 | 99.25 | 2.06 | 99.30 | 99.48 | 29.31 |
| SVM-P | DMGSA | 8.4/78 | 99.21 | 98.92 | 99.34 | 2.43 | 99.29 | 99.15 | 29.33 |
| SVM-L | DMGSA | 8.4/78 | 88.40 | 88.75 | 95.91 | 34.30 | 92.90 | 84.34 | 29.83 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.34 | 99.21 | 98.91 | 99.26 | 99.21 | 99.43 | 99.26 | 98.86 | 99.39 | 99.17 |
| DMGSA | FPR | 1.69 | 2.67 | 1.83 | 1.41 | 2.25 | 2.25 | 1.97 | 1.97 | 1.96 | 1.96 |
| DMGSA | FNR | 0.66 | 0.79 | 1.09 | 0.74 | 0.79 | 0.57 | 0.74 | 1.14 | 0.61 | 0.83 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
