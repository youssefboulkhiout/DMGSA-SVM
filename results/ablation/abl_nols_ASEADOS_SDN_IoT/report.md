# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.35 ±0.34 | 95.30 ±0.78 | 11.62 ±0.96 | 4.70 ±0.78 | 86.09 ±0.93 | 90.45 ±0.32 | 96.59 ±0.24 |
| SVM-P | DMGSA | 91.20 ±0.52 | 95.27 ±0.56 | 11.86 ±1.22 | 4.73 ±0.56 | 85.85 ±1.19 | 90.30 ±0.48 | 96.16 ±0.43 |
| SVM-L | DMGSA | 89.19 ±1.29 | 92.47 ±1.37 | 13.28 ±1.70 | 7.53 ±1.37 | 84.02 ±1.83 | 88.02 ±1.39 | 93.60 ±1.49 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 30.6/130 | 91.99 | 91.49 | 95.05 | 11.20 | 90.56 | 96.66 | 89.60 |
| SVM-P | DMGSA | 30.6/130 | 92.29 | 91.51 | 95.28 | 11.32 | 90.60 | 96.35 | 89.76 |
| SVM-L | DMGSA | 30.6/130 | 89.53 | 89.65 | 92.86 | 12.77 | 88.52 | 93.93 | 90.40 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.11 | 94.95 | 95.96 | 96.35 | 95.35 | 94.73 | 95.10 | 94.95 | 95.03 | 95.49 |
| DMGSA | FPR | 11.04 | 11.33 | 12.03 | 11.10 | 12.22 | 11.40 | 11.27 | 12.14 | 11.56 | 12.14 |
| DMGSA | FNR | 4.89 | 5.05 | 4.04 | 3.65 | 4.65 | 5.27 | 4.90 | 5.05 | 4.97 | 4.51 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
