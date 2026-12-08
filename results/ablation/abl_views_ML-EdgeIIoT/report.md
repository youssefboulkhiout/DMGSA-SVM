# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 97.72 ±0.40 | 99.60 ±0.25 | 12.64 ±3.51 | 0.40 ±0.25 | 97.75 ±0.61 | 98.66 ±0.23 | 99.30 ±0.41 |
| SVM-R | MGSA | 96.23 ±0.25 | 99.86 ±0.09 | 23.73 ±1.33 | 0.14 ±0.09 | 95.86 ±0.23 | 97.82 ±0.14 | 95.92 ±4.75 |
| SVM-P | PcMGSA | 97.88 ±0.36 | 99.40 ±0.18 | 10.48 ±2.22 | 0.60 ±0.18 | 98.12 ±0.39 | 98.75 ±0.21 | 99.41 ±0.29 |
| SVM-P | MGSA | 96.45 ±0.51 | 99.84 ±0.09 | 22.17 ±3.47 | 0.16 ±0.09 | 96.12 ±0.59 | 97.94 ±0.29 | 95.96 ±4.56 |
| SVM-L | PcMGSA | 88.95 ±1.70 | 98.27 ±1.57 | 62.24 ±16.38 | 1.73 ±1.57 | 89.74 ±2.32 | 93.78 ±0.86 | 89.61 ±2.26 |
| SVM-L | MGSA | 89.42 ±1.04 | 99.86 ±0.19 | 67.92 ±7.48 | 0.14 ±0.19 | 89.01 ±1.07 | 94.12 ±0.54 | 85.56 ±7.28 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 7.6/45 | 97.82 | 97.81 | 99.62 | 12.13 | 98.72 | 99.44 | 31.13 |
| SVM-R | MGSA | 9.0/45 | 96.29 | 96.23 | 99.87 | 23.77 | 97.82 | 96.10 | 32.89 |
| SVM-P | PcMGSA | 7.6/45 | 98.06 | 97.97 | 99.44 | 10.10 | 98.81 | 99.51 | 31.08 |
| SVM-P | MGSA | 9.0/45 | 96.52 | 96.43 | 99.85 | 22.39 | 97.93 | 96.27 | 32.85 |
| SVM-L | PcMGSA | 7.6/45 | 89.07 | 88.95 | 98.26 | 62.21 | 93.78 | 88.79 | 31.43 |
| SVM-L | MGSA | 9.0/45 | 89.26 | 89.56 | 99.93 | 67.43 | 94.19 | 86.57 | 33.24 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 99.84 | 99.53 | 99.72 | 99.61 | 99.41 | 99.61 | 99.57 | 99.65 | 99.57 | 99.53 |
| PcMGSA | FPR | 11.69 | 13.63 | 11.02 | 12.33 | 13.48 | 11.09 | 12.98 | 14.70 | 11.25 | 14.27 |
| PcMGSA | FNR | 0.16 | 0.47 | 0.28 | 0.39 | 0.59 | 0.39 | 0.43 | 0.35 | 0.43 | 0.47 |
| MGSA | DR | 99.96 | 99.80 | 99.88 | 99.84 | 99.72 | 99.88 | 99.80 | 99.96 | 99.96 | 99.80 |
| MGSA | FPR | 24.64 | 23.35 | 23.11 | 22.90 | 25.43 | 21.09 | 24.25 | 27.48 | 21.65 | 23.38 |
| MGSA | FNR | 0.04 | 0.20 | 0.12 | 0.16 | 0.28 | 0.12 | 0.20 | 0.04 | 0.04 | 0.20 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
