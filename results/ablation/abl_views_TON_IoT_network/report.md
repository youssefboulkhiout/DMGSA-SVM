# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## TON_IoT_network

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 98.95 ±0.35 | 99.38 ±0.25 | 2.45 ±0.90 | 0.62 ±0.25 | 99.24 ±0.28 | 99.31 ±0.23 | 99.47 ±0.16 |
| SVM-R | MGSA | 97.67 ±1.15 | 98.65 ±0.63 | 5.51 ±5.68 | 1.35 ±0.63 | 98.32 ±1.67 | 98.48 ±0.73 | 99.04 ±0.30 |
| SVM-P | PcMGSA | 99.00 ±0.33 | 99.38 ±0.24 | 2.21 ±0.72 | 0.62 ±0.24 | 99.32 ±0.22 | 99.34 ±0.22 | 99.20 ±0.26 |
| SVM-P | MGSA | 97.45 ±1.04 | 98.38 ±0.62 | 5.54 ±5.43 | 1.62 ±0.62 | 98.31 ±1.60 | 98.33 ±0.65 | 99.05 ±0.18 |
| SVM-L | PcMGSA | 86.30 ±4.29 | 96.13 ±2.05 | 45.36 ±18.37 | 3.87 ±2.05 | 87.43 ±4.38 | 91.51 ±2.47 | 82.44 ±4.79 |
| SVM-L | MGSA | 92.99 ±2.17 | 98.13 ±0.87 | 23.57 ±6.37 | 1.87 ±0.87 | 93.09 ±1.80 | 95.54 ±1.36 | 95.18 ±1.90 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 6.4/39 | 99.10 | 98.96 | 99.38 | 2.41 | 99.32 | 99.45 | 17.95 |
| SVM-R | MGSA | 7.8/39 | 97.87 | 97.84 | 98.91 | 5.60 | 98.60 | 99.02 | 19.80 |
| SVM-P | PcMGSA | 6.4/39 | 99.16 | 98.95 | 99.36 | 2.36 | 99.31 | 99.22 | 17.97 |
| SVM-P | MGSA | 7.8/39 | 97.68 | 97.65 | 98.67 | 5.62 | 98.47 | 99.07 | 19.81 |
| SVM-L | PcMGSA | 6.4/39 | 86.26 | 86.40 | 96.39 | 45.79 | 91.59 | 83.04 | 18.59 |
| SVM-L | MGSA | 7.8/39 | 92.87 | 92.81 | 98.12 | 24.30 | 95.42 | 95.11 | 19.93 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 99.52 | 99.48 | 99.04 | 99.34 | 99.43 | 99.48 | 99.52 | 99.26 | 99.47 | 99.30 |
| PcMGSA | FPR | 1.69 | 3.52 | 1.97 | 1.83 | 2.39 | 2.82 | 3.10 | 2.54 | 2.10 | 2.52 |
| PcMGSA | FNR | 0.48 | 0.52 | 0.96 | 0.66 | 0.57 | 0.52 | 0.48 | 0.74 | 0.53 | 0.70 |
| MGSA | DR | 98.86 | 98.91 | 98.43 | 98.52 | 98.52 | 98.91 | 98.91 | 98.65 | 98.56 | 98.29 |
| MGSA | FPR | 5.61 | 6.87 | 4.79 | 5.07 | 4.23 | 7.04 | 6.90 | 4.51 | 6.18 | 3.93 |
| MGSA | FNR | 1.14 | 1.09 | 1.57 | 1.48 | 1.48 | 1.09 | 1.09 | 1.35 | 1.44 | 1.71 |

![convergence](TON_IoT_network/convergence.png)
![dr boxplot](TON_IoT_network/dr_boxplot.png)
![roc](TON_IoT_network/roc.png)
