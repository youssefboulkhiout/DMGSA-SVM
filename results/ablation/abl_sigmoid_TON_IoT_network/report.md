# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.92 ±0.35 | 99.14 ±0.27 | 1.79 ±0.68 | 0.86 ±0.27 | 99.44 ±0.21 | 99.29 ±0.23 | 99.47 ±0.21 |
| SVM-P | DMGSA | 99.00 ±0.32 | 99.31 ±0.31 | 1.97 ±0.73 | 0.69 ±0.31 | 99.39 ±0.23 | 99.35 ±0.21 | 99.32 ±0.21 |
| SVM-L | DMGSA | 91.07 ±1.51 | 96.16 ±1.96 | 25.32 ±10.28 | 3.84 ±1.96 | 92.56 ±2.61 | 94.28 ±0.88 | 85.88 ±7.55 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 11.8/78 | 99.12 | 98.96 | 99.26 | 1.99 | 99.32 | 99.50 | 61.70 |
| SVM-P | DMGSA | 11.8/78 | 99.26 | 99.02 | 99.36 | 2.06 | 99.36 | 99.35 | 61.74 |
| SVM-L | DMGSA | 11.8/78 | 91.42 | 91.46 | 96.10 | 23.49 | 94.51 | 86.17 | 62.64 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.17 | 98.95 | 99.04 | 99.30 | 99.13 | 99.34 | 99.34 | 98.95 | 99.08 | 99.12 |
| DMGSA | FPR | 1.41 | 2.39 | 1.41 | 1.27 | 2.11 | 2.11 | 1.83 | 1.83 | 2.10 | 1.40 |
| DMGSA | FNR | 0.83 | 1.05 | 0.96 | 0.70 | 0.87 | 0.66 | 0.66 | 1.05 | 0.92 | 0.88 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
