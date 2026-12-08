# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 97.84 ±0.47 | 96.91 ±0.95 | 1.35 ±0.29 | 3.09 ±0.95 | 98.43 ±0.33 | 97.66 ±0.52 | 99.57 ±0.20 |
| SVM-R | MGSA | 97.83 ±0.20 | 97.36 ±0.94 | 1.76 ±0.52 | 2.64 ±0.94 | 97.98 ±0.57 | 97.66 ±0.23 | 99.54 ±0.08 |
| SVM-P | PcMGSA | 97.91 ±0.47 | 97.16 ±0.82 | 1.44 ±0.48 | 2.84 ±0.82 | 98.33 ±0.54 | 97.74 ±0.51 | 99.46 ±0.10 |
| SVM-P | MGSA | 98.05 ±0.28 | 97.61 ±1.03 | 1.56 ±0.43 | 2.39 ±1.03 | 98.21 ±0.47 | 97.90 ±0.32 | 99.48 ±0.06 |
| SVM-L | PcMGSA | 91.47 ±1.13 | 91.46 ±2.50 | 8.53 ±1.93 | 8.54 ±2.50 | 90.41 ±1.86 | 90.89 ±1.27 | 97.24 ±0.50 |
| SVM-L | MGSA | 93.82 ±0.74 | 92.62 ±1.50 | 5.13 ±1.44 | 7.38 ±1.50 | 94.08 ±1.52 | 93.32 ±0.79 | 96.97 ±0.87 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 8.4/41 | 98.26 | 75.31 | 58.48 | 2.45 | 72.93 | 92.17 | 28.88 |
| SVM-R | MGSA | 10.0/41 | 98.09 | 76.95 | 61.82 | 3.05 | 75.31 | 82.44 | 18.74 |
| SVM-P | PcMGSA | 8.4/41 | 98.27 | 75.14 | 58.81 | 3.29 | 72.89 | 84.19 | 28.90 |
| SVM-P | MGSA | 10.0/41 | 98.30 | 76.96 | 62.73 | 4.23 | 75.59 | 80.46 | 18.77 |
| SVM-L | PcMGSA | 8.4/41 | 91.61 | 79.86 | 69.99 | 7.09 | 79.81 | 92.37 | 29.13 |
| SVM-L | MGSA | 10.0/41 | 93.88 | 75.04 | 60.45 | 5.69 | 73.34 | 87.94 | 18.95 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 96.63 | 97.64 | 96.49 | 96.70 | 96.77 | 97.28 | 95.84 | 96.71 | 97.85 | 97.21 |
| PcMGSA | FPR | 1.50 | 1.06 | 1.68 | 1.31 | 1.12 | 1.06 | 1.31 | 1.37 | 1.06 | 2.06 |
| PcMGSA | FNR | 3.37 | 2.36 | 3.51 | 3.30 | 3.23 | 2.72 | 4.16 | 3.29 | 2.15 | 2.79 |
| MGSA | DR | 97.28 | 97.78 | 96.35 | 97.35 | 97.85 | 97.28 | 97.13 | 97.43 | 97.85 | 97.28 |
| MGSA | FPR | 1.37 | 1.37 | 1.81 | 2.18 | 1.87 | 1.81 | 1.25 | 1.75 | 2.00 | 2.18 |
| MGSA | FNR | 2.72 | 2.22 | 3.65 | 2.65 | 2.15 | 2.72 | 2.87 | 2.57 | 2.15 | 2.72 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
