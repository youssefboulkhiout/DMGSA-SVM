# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.28 ±0.38 | 95.38 ±0.69 | 11.80 ±0.84 | 4.62 ±0.69 | 85.91 ±0.81 | 90.39 ±0.39 | 96.56 ±0.30 |
| SVM-P | DMGSA | 91.27 ±0.29 | 95.43 ±0.50 | 11.87 ±0.79 | 4.57 ±0.50 | 85.85 ±0.75 | 90.38 ±0.27 | 96.29 ±0.19 |
| SVM-L | DMGSA | 90.50 ±0.61 | 94.66 ±1.44 | 12.63 ±1.19 | 5.34 ±1.44 | 84.99 ±1.10 | 89.54 ±0.67 | 95.26 ±0.54 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 31.8/130 | 91.88 | 91.47 | 95.32 | 11.43 | 90.56 | 96.51 | 91.04 |
| SVM-P | DMGSA | 31.8/130 | 92.21 | 91.54 | 95.47 | 11.43 | 90.64 | 96.27 | 91.22 |
| SVM-L | DMGSA | 31.8/130 | 90.81 | 90.84 | 94.64 | 12.03 | 89.87 | 95.48 | 91.65 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.34 | 96.04 | 95.81 | 96.12 | 95.04 | 95.12 | 95.03 | 94.64 | 95.26 | 95.42 |
| DMGSA | FPR | 11.21 | 11.51 | 11.91 | 11.39 | 12.34 | 11.75 | 11.44 | 12.26 | 12.14 | 12.03 |
| DMGSA | FNR | 4.66 | 3.96 | 4.19 | 3.88 | 4.96 | 4.88 | 4.97 | 5.36 | 4.74 | 4.58 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
