# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 91.15 ±0.27 | 95.43 ±0.80 | 12.07 ±0.88 | 4.57 ±0.80 | 85.64 ±0.81 | 90.25 ±0.25 | 96.21 ±0.22 |
| SVM-R | MGSA | 91.07 ±0.32 | 96.32 ±0.87 | 12.87 ±0.56 | 3.68 ±0.87 | 84.95 ±0.50 | 90.26 ±0.37 | 95.06 ±0.65 |
| SVM-P | PcMGSA | 91.14 ±0.41 | 95.37 ±0.65 | 12.04 ±1.04 | 4.63 ±0.65 | 85.68 ±1.01 | 90.25 ±0.38 | 96.05 ±0.39 |
| SVM-P | MGSA | 91.14 ±0.45 | 96.70 ±0.76 | 13.05 ±0.65 | 3.30 ±0.76 | 84.82 ±0.63 | 90.36 ±0.49 | 95.33 ±0.28 |
| SVM-L | PcMGSA | 76.31 ±10.88 | 65.54 ±27.58 | 15.58 ±8.86 | 34.46 ±27.58 | 75.61 ±8.86 | 67.27 ±23.39 | 83.36 ±9.16 |
| SVM-L | MGSA | 86.82 ±2.24 | 93.94 ±4.15 | 18.54 ±6.81 | 6.06 ±4.15 | 79.74 ±5.25 | 86.03 ±1.58 | 92.21 ±2.25 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 11.8/65 | 91.73 | 91.27 | 95.22 | 11.71 | 90.35 | 96.15 | 57.59 |
| SVM-R | MGSA | 13.0/65 | 91.23 | 91.28 | 96.15 | 12.39 | 90.44 | 95.21 | 47.57 |
| SVM-P | PcMGSA | 11.8/65 | 91.97 | 91.29 | 95.25 | 11.69 | 90.38 | 96.25 | 58.03 |
| SVM-P | MGSA | 13.0/65 | 91.42 | 91.42 | 96.67 | 12.54 | 90.63 | 95.46 | 48.21 |
| SVM-L | PcMGSA | 11.8/65 | 76.72 | 76.89 | 65.96 | 14.88 | 67.91 | 83.35 | 58.60 |
| SVM-L | MGSA | 13.0/65 | 86.74 | 87.08 | 94.19 | 18.27 | 86.30 | 92.57 | 47.90 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 95.11 | 95.03 | 95.89 | 96.19 | 95.43 | 95.12 | 94.95 | 95.10 | 95.65 | 95.80 |
| PcMGSA | FPR | 11.33 | 11.80 | 12.27 | 11.86 | 12.75 | 12.34 | 11.56 | 12.61 | 12.14 | 12.08 |
| PcMGSA | FNR | 4.89 | 4.97 | 4.11 | 3.81 | 4.57 | 4.88 | 5.05 | 4.90 | 4.35 | 4.20 |
| MGSA | DR | 96.20 | 96.43 | 96.97 | 96.58 | 96.51 | 95.81 | 95.96 | 95.34 | 96.66 | 96.74 |
| MGSA | FPR | 11.74 | 12.50 | 13.43 | 12.44 | 13.22 | 13.33 | 12.73 | 12.96 | 13.19 | 13.19 |
| MGSA | FNR | 3.80 | 3.57 | 3.03 | 3.42 | 3.49 | 4.19 | 4.04 | 4.66 | 3.34 | 3.26 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
