# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.67 ±0.39 | 99.50 ±0.19 | 12.38 ±3.03 | 0.50 ±0.19 | 97.79 ±0.53 | 98.64 ±0.22 | 99.19 ±0.33 |
| SVM-P | DMGSA | 97.92 ±0.36 | 99.49 ±0.07 | 10.67 ±2.36 | 0.51 ±0.07 | 98.09 ±0.42 | 98.78 ±0.21 | 99.54 ±0.16 |
| SVM-L | DMGSA | 89.32 ±3.96 | 99.41 ±0.50 | 66.11 ±27.55 | 0.59 ±0.50 | 89.36 ±4.05 | 94.07 ±2.08 | 86.62 ±7.43 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 10.8/90 | 97.87 | 97.85 | 99.55 | 11.51 | 98.74 | 99.27 | 44.38 |
| SVM-P | DMGSA | 10.8/90 | 98.10 | 98.13 | 99.48 | 9.27 | 98.90 | 99.60 | 44.35 |
| SVM-L | DMGSA | 10.8/90 | 89.42 | 89.25 | 99.42 | 66.60 | 94.04 | 86.74 | 44.75 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.68 | 99.41 | 99.53 | 99.61 | 99.33 | 99.45 | 99.29 | 99.69 | 99.57 | 99.45 |
| DMGSA | FPR | 11.03 | 11.46 | 10.81 | 12.54 | 12.61 | 12.17 | 12.12 | 14.49 | 11.24 | 15.35 |
| DMGSA | FNR | 0.32 | 0.59 | 0.47 | 0.39 | 0.67 | 0.55 | 0.71 | 0.31 | 0.43 | 0.55 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
