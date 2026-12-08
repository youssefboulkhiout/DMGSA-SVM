# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.33 ±0.27 | 95.73 ±0.76 | 11.98 ±0.56 | 4.27 ±0.76 | 85.77 ±0.51 | 90.46 ±0.30 | 96.70 ±0.28 |
| SVM-P | DMGSA | 91.36 ±0.37 | 95.72 ±0.72 | 11.92 ±0.70 | 4.28 ±0.72 | 85.84 ±0.66 | 90.50 ±0.39 | 96.33 ±0.39 |
| SVM-L | DMGSA | 89.37 ±2.62 | 91.63 ±6.65 | 12.34 ±0.98 | 8.37 ±6.65 | 84.83 ±1.01 | 88.00 ±3.51 | 94.94 ±1.34 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 31.2/130 | 91.94 | 91.57 | 95.54 | 11.42 | 90.68 | 96.72 | 79.07 |
| SVM-P | DMGSA | 31.2/130 | 92.37 | 91.73 | 95.85 | 11.37 | 90.88 | 96.45 | 79.21 |
| SVM-L | DMGSA | 31.2/130 | 89.63 | 89.86 | 92.06 | 11.81 | 88.54 | 95.03 | 79.66 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.73 | 96.27 | 96.27 | 96.43 | 95.27 | 95.66 | 95.34 | 95.18 | 95.41 | 95.73 |
| DMGSA | FPR | 11.39 | 12.03 | 11.97 | 11.21 | 12.22 | 11.87 | 11.85 | 12.67 | 12.32 | 12.26 |
| DMGSA | FNR | 4.27 | 3.73 | 3.73 | 3.57 | 4.73 | 4.34 | 4.66 | 4.82 | 4.59 | 4.27 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
