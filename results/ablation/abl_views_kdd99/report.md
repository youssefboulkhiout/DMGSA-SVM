# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 99.48 ±0.13 | 99.56 ±0.12 | 0.85 ±0.77 | 0.44 ±0.12 | 99.79 ±0.19 | 99.67 ±0.08 | 99.92 ±0.05 |
| SVM-R | MGSA | 99.42 ±0.20 | 99.49 ±0.23 | 0.86 ±0.36 | 0.51 ±0.23 | 99.79 ±0.09 | 99.64 ±0.12 | 99.82 ±0.27 |
| SVM-P | PcMGSA | 99.37 ±0.05 | 99.63 ±0.13 | 1.69 ±0.68 | 0.37 ±0.13 | 99.59 ±0.16 | 99.61 ±0.03 | 99.63 ±0.16 |
| SVM-P | MGSA | 99.40 ±0.21 | 99.44 ±0.23 | 0.76 ±0.45 | 0.56 ±0.23 | 99.81 ±0.11 | 99.63 ±0.13 | 99.62 ±0.22 |
| SVM-L | PcMGSA | 95.96 ±2.11 | 98.37 ±2.18 | 13.88 ±13.31 | 1.63 ±2.18 | 96.77 ±3.02 | 97.52 ±1.27 | 91.34 ±9.85 |
| SVM-L | MGSA | 98.81 ±0.29 | 98.97 ±0.30 | 1.86 ±2.07 | 1.03 ±0.30 | 99.54 ±0.50 | 99.26 ±0.18 | 98.31 ±2.16 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 5.4/41 | 99.65 | 92.48 | 90.99 | 1.38 | 95.12 | 97.09 | 14.04 |
| SVM-R | MGSA | 5.6/41 | 99.49 | 85.12 | 81.86 | 1.42 | 89.77 | 95.51 | 7.46 |
| SVM-P | PcMGSA | 5.4/41 | 99.65 | 92.65 | 91.26 | 1.60 | 95.24 | 96.33 | 14.08 |
| SVM-P | MGSA | 5.6/41 | 99.50 | 85.60 | 82.49 | 1.54 | 90.11 | 94.95 | 7.72 |
| SVM-L | PcMGSA | 5.4/41 | 96.00 | 84.48 | 82.77 | 8.48 | 89.37 | 92.42 | 14.24 |
| SVM-L | MGSA | 5.6/41 | 98.84 | 86.26 | 83.39 | 1.89 | 90.61 | 94.67 | 7.51 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 99.50 | 99.67 | 99.63 | 99.50 | 99.42 | 99.59 | 99.59 | 99.34 | 99.67 | 99.67 |
| PcMGSA | FPR | 1.18 | 0.85 | 1.02 | 1.02 | 1.02 | 1.53 | 1.02 | 0.17 | 0.17 | 0.51 |
| PcMGSA | FNR | 0.50 | 0.33 | 0.37 | 0.50 | 0.58 | 0.41 | 0.41 | 0.66 | 0.33 | 0.33 |
| MGSA | DR | 99.58 | 99.75 | 99.42 | 99.38 | 99.50 | 99.46 | 99.59 | 99.17 | 99.38 | 99.67 |
| MGSA | FPR | 0.67 | 1.02 | 0.68 | 1.36 | 1.02 | 1.53 | 0.85 | 0.00 | 1.02 | 0.51 |
| MGSA | FNR | 0.42 | 0.25 | 0.58 | 0.62 | 0.50 | 0.54 | 0.41 | 0.83 | 0.62 | 0.33 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
