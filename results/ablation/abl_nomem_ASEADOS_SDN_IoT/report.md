# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ASEADOS_SDN_IoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 91.33 ±0.33 | 95.52 ±0.70 | 11.82 ±0.78 | 4.48 ±0.70 | 85.91 ±0.74 | 90.45 ±0.33 | 96.69 ±0.15 |
| SVM-P | DMGSA | 91.31 ±0.21 | 95.51 ±0.75 | 11.86 ±0.86 | 4.49 ±0.75 | 85.87 ±0.77 | 90.42 ±0.16 | 96.39 ±0.25 |
| SVM-L | DMGSA | 90.56 ±0.46 | 94.85 ±1.64 | 12.66 ±0.59 | 5.15 ±1.64 | 84.96 ±0.42 | 89.62 ±0.61 | 94.86 ±0.71 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 34.6/130 | 91.87 | 91.44 | 95.26 | 11.44 | 90.53 | 96.70 | 67.90 |
| SVM-P | DMGSA | 34.6/130 | 92.21 | 91.52 | 95.43 | 11.42 | 90.63 | 96.41 | 67.95 |
| SVM-L | DMGSA | 34.6/130 | 90.76 | 91.02 | 95.01 | 11.99 | 90.08 | 94.93 | 68.42 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 95.27 | 95.42 | 96.51 | 96.20 | 95.43 | 95.27 | 95.10 | 95.18 | 95.10 | 95.73 |
| DMGSA | FPR | 11.04 | 11.33 | 12.09 | 11.45 | 12.40 | 11.75 | 11.50 | 12.49 | 12.20 | 11.91 |
| DMGSA | FNR | 4.73 | 4.58 | 3.49 | 3.80 | 4.57 | 4.73 | 4.90 | 4.82 | 4.90 | 4.27 |

![convergence](ASEADOS_SDN_IoT/convergence.png)
![dr boxplot](ASEADOS_SDN_IoT/dr_boxplot.png)
![roc](ASEADOS_SDN_IoT/roc.png)
