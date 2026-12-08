# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.38 ±0.26 | 95.90 ±0.56 | 12.02 ±0.61 | 4.10 ±0.56 | 85.75 ±0.58 | 90.53 ±0.27 | 96.72 ±0.26 |
| SVM-P | DMGSA | 91.42 ±0.53 | 95.99 ±0.68 | 12.01 ±0.79 | 4.01 ±0.68 | 85.77 ±0.79 | 90.58 ±0.56 | 96.26 ±0.43 |
| SVM-L | DMGSA | 89.42 ±3.06 | 92.29 ±6.64 | 12.73 ±0.98 | 7.71 ±6.64 | 84.48 ±1.67 | 88.14 ±3.90 | 94.86 ±1.62 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 33.0/130 | 91.93 | 91.56 | 95.65 | 11.52 | 90.68 | 96.73 | 70.49 |
| SVM-P | DMGSA | 33.0/130 | 92.40 | 91.74 | 96.09 | 11.54 | 90.90 | 96.39 | 70.65 |
| SVM-L | DMGSA | 33.0/130 | 89.71 | 89.87 | 92.72 | 12.27 | 88.63 | 94.99 | 71.15 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.58 | 96.27 | 96.43 | 96.51 | 95.89 | 95.74 | 95.57 | 95.49 | 95.73 | 95.80 |
| DMGSA | FPR | 11.21 | 12.15 | 12.21 | 11.27 | 12.34 | 11.87 | 11.79 | 12.67 | 12.43 | 12.26 |
| DMGSA | FNR | 4.42 | 3.73 | 3.57 | 3.49 | 4.11 | 4.26 | 4.43 | 4.51 | 4.27 | 4.20 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
