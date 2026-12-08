# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.21 ±0.30 | 95.60 ±0.69 | 12.09 ±0.46 | 4.40 ±0.69 | 85.64 ±0.43 | 90.33 ±0.34 | 96.64 ±0.21 |
| SVM-P | DMGSA | 91.30 ±0.60 | 95.50 ±0.73 | 11.86 ±0.89 | 4.50 ±0.73 | 85.86 ±0.91 | 90.41 ±0.63 | 96.20 ±0.22 |
| SVM-L | DMGSA | 89.81 ±1.87 | 95.93 ±1.06 | 14.79 ±2.83 | 4.07 ±1.06 | 83.09 ±2.70 | 89.02 ±1.83 | 94.92 ±1.23 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 30.2/130 | 91.96 | 91.53 | 95.49 | 11.45 | 90.64 | 96.77 | 92.58 |
| SVM-P | DMGSA | 30.2/130 | 92.48 | 91.77 | 95.67 | 11.17 | 90.89 | 96.46 | 92.75 |
| SVM-L | DMGSA | 30.2/130 | 89.89 | 89.99 | 95.76 | 14.36 | 89.18 | 94.85 | 93.36 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.42 | 95.89 | 96.27 | 96.43 | 95.27 | 95.50 | 95.41 | 95.10 | 95.26 | 95.42 |
| DMGSA | FPR | 11.27 | 12.15 | 12.62 | 11.57 | 12.28 | 11.93 | 11.62 | 12.38 | 12.55 | 12.55 |
| DMGSA | FNR | 4.58 | 4.11 | 3.73 | 3.57 | 4.73 | 4.50 | 4.59 | 4.90 | 4.74 | 4.58 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
