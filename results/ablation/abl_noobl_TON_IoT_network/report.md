# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.10 ±0.13 | 99.43 ±0.14 | 1.97 ±0.28 | 0.57 ±0.14 | 99.39 ±0.09 | 99.41 ±0.08 | 99.55 ±0.20 |
| SVM-P | DMGSA | 99.19 ±0.13 | 99.50 ±0.17 | 1.80 ±0.39 | 0.50 ±0.17 | 99.44 ±0.12 | 99.47 ±0.09 | 99.37 ±0.18 |
| SVM-L | DMGSA | 88.56 ±3.48 | 96.75 ±2.39 | 37.79 ±13.02 | 3.25 ±2.39 | 89.29 ±3.33 | 92.83 ±2.14 | 82.74 ±7.20 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 10.2/78 | 99.31 | 99.13 | 99.41 | 1.77 | 99.43 | 99.57 | 36.27 |
| SVM-P | DMGSA | 10.2/78 | 99.50 | 99.25 | 99.58 | 1.81 | 99.51 | 99.30 | 36.27 |
| SVM-L | DMGSA | 10.2/78 | 88.57 | 88.58 | 96.89 | 38.16 | 92.85 | 83.24 | 37.05 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.69 | 99.43 | 99.30 | 99.48 | 99.43 | 99.56 | 99.43 | 99.13 | 99.56 | 99.26 |
| DMGSA | FPR | 1.83 | 2.81 | 2.11 | 1.13 | 2.68 | 1.69 | 1.27 | 1.97 | 2.24 | 1.96 |
| DMGSA | FNR | 0.31 | 0.57 | 0.70 | 0.52 | 0.57 | 0.44 | 0.57 | 0.87 | 0.44 | 0.74 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
