# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.00 ±0.19 | 99.40 ±0.24 | 2.26 ±0.84 | 0.60 ±0.24 | 99.30 ±0.26 | 99.35 ±0.13 | 99.48 ±0.36 |
| SVM-P | DMGSA | 99.12 ±0.21 | 99.46 ±0.26 | 1.98 ±0.47 | 0.54 ±0.26 | 99.39 ±0.15 | 99.42 ±0.14 | 99.27 ±0.19 |
| SVM-L | DMGSA | 85.58 ±5.19 | 94.84 ±3.72 | 44.22 ±32.27 | 5.16 ±3.72 | 88.05 ±6.97 | 91.06 ±2.54 | 80.65 ±12.22 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 7.6/78 | 99.23 | 99.00 | 99.45 | 2.45 | 99.35 | 99.51 | 34.59 |
| SVM-P | DMGSA | 7.6/78 | 99.34 | 98.99 | 99.42 | 2.38 | 99.34 | 99.22 | 34.60 |
| SVM-L | DMGSA | 7.6/78 | 85.81 | 85.86 | 95.00 | 43.58 | 91.23 | 79.77 | 35.15 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.61 | 99.34 | 99.13 | 99.39 | 99.48 | 99.52 | 99.61 | 99.30 | 99.43 | 99.17 |
| DMGSA | FPR | 1.69 | 3.37 | 2.11 | 1.69 | 3.24 | 1.97 | 2.11 | 2.68 | 1.68 | 2.10 |
| DMGSA | FNR | 0.39 | 0.66 | 0.87 | 0.61 | 0.52 | 0.48 | 0.39 | 0.70 | 0.57 | 0.83 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
