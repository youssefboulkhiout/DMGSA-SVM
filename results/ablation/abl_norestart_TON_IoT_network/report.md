# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.91 ±0.34 | 99.29 ±0.34 | 2.31 ±0.84 | 0.71 ±0.34 | 99.29 ±0.26 | 99.29 ±0.22 | 99.54 ±0.22 |
| SVM-P | DMGSA | 99.01 ±0.31 | 99.31 ±0.35 | 1.96 ±0.39 | 0.69 ±0.35 | 99.39 ±0.12 | 99.35 ±0.20 | 99.27 ±0.18 |
| SVM-L | DMGSA | 85.03 ±5.34 | 95.01 ±3.62 | 47.10 ±31.79 | 4.99 ±3.62 | 87.33 ±6.94 | 90.76 ±2.69 | 78.99 ±12.25 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 7.8/78 | 99.12 | 98.94 | 99.36 | 2.38 | 99.31 | 99.52 | 26.13 |
| SVM-P | DMGSA | 7.8/78 | 99.24 | 98.94 | 99.31 | 2.26 | 99.31 | 99.21 | 26.14 |
| SVM-L | DMGSA | 7.8/78 | 85.18 | 85.10 | 95.12 | 47.16 | 90.81 | 79.23 | 26.54 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.52 | 99.26 | 99.08 | 99.39 | 99.52 | 99.26 | 99.48 | 99.17 | 99.21 | 98.99 |
| DMGSA | FPR | 1.69 | 3.37 | 2.25 | 1.69 | 3.24 | 1.97 | 2.25 | 2.68 | 1.82 | 2.10 |
| DMGSA | FNR | 0.48 | 0.74 | 0.92 | 0.61 | 0.48 | 0.74 | 0.52 | 0.83 | 0.79 | 1.01 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
