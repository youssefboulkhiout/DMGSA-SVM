# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 97.23 ±0.47 | 97.81 ±0.85 | 3.25 ±0.42 | 2.19 ±0.85 | 96.20 ±0.48 | 96.99 ±0.52 | 99.18 ±0.17 |
| SVM-R | MGSA | 95.04 ±1.64 | 98.14 ±0.87 | 7.55 ±3.05 | 1.86 ±0.87 | 91.70 ±3.12 | 94.78 ±1.64 | 99.13 ±0.24 |
| SVM-P | PcMGSA | 97.12 ±0.40 | 98.12 ±0.73 | 3.71 ±0.57 | 1.88 ±0.73 | 95.70 ±0.64 | 96.89 ±0.44 | 99.18 ±0.23 |
| SVM-P | MGSA | 95.46 ±1.85 | 98.22 ±0.97 | 6.84 ±3.35 | 1.78 ±0.97 | 92.46 ±3.41 | 95.21 ±1.86 | 99.09 ±0.25 |
| SVM-L | PcMGSA | 79.53 ±9.08 | 73.29 ±19.79 | 15.24 ±3.49 | 26.71 ±19.79 | 79.47 ±5.95 | 75.50 ±13.03 | 85.08 ±11.45 |
| SVM-L | MGSA | 94.44 ±1.39 | 95.51 ±2.50 | 6.46 ±2.78 | 4.49 ±2.50 | 92.66 ±2.83 | 94.01 ±1.46 | 98.25 ±0.28 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 16.8/77 | 97.48 | 97.02 | 97.75 | 3.60 | 96.76 | 99.09 | 62.90 |
| SVM-R | MGSA | 22.6/77 | 95.37 | 94.96 | 98.03 | 7.60 | 94.68 | 99.05 | 52.70 |
| SVM-P | PcMGSA | 16.8/77 | 97.66 | 97.08 | 98.10 | 3.77 | 96.84 | 99.17 | 62.87 |
| SVM-P | MGSA | 22.6/77 | 95.97 | 95.44 | 98.23 | 6.90 | 95.17 | 99.03 | 52.70 |
| SVM-L | PcMGSA | 16.8/77 | 79.83 | 79.54 | 73.44 | 15.34 | 75.58 | 85.04 | 64.23 |
| SVM-L | MGSA | 22.6/77 | 94.48 | 94.12 | 95.66 | 7.18 | 93.69 | 98.24 | 52.82 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 98.02 | 97.66 | 97.36 | 97.95 | 98.02 | 97.44 | 97.88 | 97.96 | 97.96 | 97.81 |
| PcMGSA | FPR | 2.57 | 3.00 | 3.18 | 3.67 | 2.88 | 3.56 | 3.00 | 3.68 | 3.68 | 3.31 |
| PcMGSA | FNR | 1.98 | 2.34 | 2.64 | 2.05 | 1.98 | 2.56 | 2.12 | 2.04 | 2.04 | 2.19 |
| MGSA | DR | 98.32 | 97.88 | 98.54 | 97.80 | 98.24 | 97.59 | 98.10 | 98.32 | 98.39 | 98.17 |
| MGSA | FPR | 6.00 | 7.28 | 7.95 | 8.26 | 8.81 | 7.72 | 6.75 | 7.42 | 7.85 | 7.48 |
| MGSA | FNR | 1.68 | 2.12 | 1.46 | 2.20 | 1.76 | 2.41 | 1.90 | 1.68 | 1.61 | 1.83 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
