# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.18 ±0.33 | 95.27 ±0.62 | 11.90 ±0.79 | 4.73 ±0.62 | 85.80 ±0.76 | 90.27 ±0.32 | 96.61 ±0.43 |
| SVM-P | DMGSA | 91.31 ±0.32 | 95.33 ±0.70 | 11.71 ±0.86 | 4.67 ±0.70 | 86.01 ±0.82 | 90.41 ±0.31 | 96.25 ±0.23 |
| SVM-L | DMGSA | 91.10 ±0.50 | 94.91 ±0.72 | 11.76 ±0.73 | 5.09 ±0.72 | 85.89 ±0.76 | 90.16 ±0.54 | 95.86 ±0.29 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 41.2/130 | 91.94 | 91.48 | 95.17 | 11.30 | 90.56 | 96.74 | 161.19 |
| SVM-P | DMGSA | 41.2/130 | 92.45 | 91.60 | 95.34 | 11.22 | 90.70 | 96.32 | 161.25 |
| SVM-L | DMGSA | 41.2/130 | 91.34 | 91.05 | 94.38 | 11.45 | 90.06 | 95.75 | 161.63 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.26 | 95.19 | 96.12 | 95.81 | 94.96 | 95.19 | 95.10 | 94.71 | 94.95 | 95.42 |
| DMGSA | FPR | 10.98 | 11.62 | 12.32 | 11.39 | 12.22 | 11.93 | 11.91 | 12.43 | 12.14 | 12.03 |
| DMGSA | FNR | 4.74 | 4.81 | 3.88 | 4.19 | 5.04 | 4.81 | 4.90 | 5.29 | 5.05 | 4.58 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
