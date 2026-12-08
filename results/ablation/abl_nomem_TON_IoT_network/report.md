# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.83 ±0.32 | 99.07 ±0.28 | 1.95 ±0.56 | 0.93 ±0.28 | 99.39 ±0.17 | 99.23 ±0.21 | 99.51 ±0.20 |
| SVM-P | DMGSA | 99.11 ±0.31 | 99.43 ±0.26 | 1.91 ±0.51 | 0.57 ±0.26 | 99.41 ±0.16 | 99.42 ±0.21 | 99.29 ±0.25 |
| SVM-L | DMGSA | 89.90 ±1.57 | 96.23 ±2.97 | 30.46 ±12.07 | 3.77 ±2.97 | 91.22 ±2.89 | 93.58 ±0.93 | 86.99 ±8.46 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 11.4/78 | 99.00 | 98.86 | 99.13 | 2.01 | 99.25 | 99.54 | 28.63 |
| SVM-P | DMGSA | 11.4/78 | 99.33 | 99.01 | 99.40 | 2.23 | 99.35 | 99.36 | 28.63 |
| SVM-L | DMGSA | 11.4/78 | 90.02 | 89.95 | 96.47 | 31.05 | 93.62 | 86.79 | 29.51 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.21 | 99.26 | 98.95 | 99.26 | 99.04 | 99.17 | 99.04 | 98.73 | 99.04 | 98.99 |
| DMGSA | FPR | 1.83 | 3.09 | 1.55 | 1.55 | 1.97 | 1.83 | 1.97 | 1.83 | 1.82 | 2.10 |
| DMGSA | FNR | 0.79 | 0.74 | 1.05 | 0.74 | 0.96 | 0.83 | 0.96 | 1.27 | 0.96 | 1.01 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
