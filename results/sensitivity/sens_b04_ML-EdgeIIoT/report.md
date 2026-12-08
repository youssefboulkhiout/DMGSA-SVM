# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.66 ±0.46 | 99.55 ±0.24 | 12.74 ±3.91 | 0.45 ±0.24 | 97.73 ±0.68 | 98.63 ±0.26 | 98.66 ±1.52 |
| SVM-P | DMGSA | 98.08 ±0.27 | 99.63 ±0.12 | 10.40 ±2.37 | 0.37 ±0.12 | 98.14 ±0.42 | 98.88 ±0.16 | 99.21 ±0.85 |
| SVM-L | DMGSA | 89.98 ±4.76 | 98.32 ±1.48 | 55.84 ±39.01 | 1.68 ±1.48 | 90.93 ±5.63 | 94.39 ±2.42 | 85.43 ±15.56 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 18.0/90 | 97.85 | 97.70 | 99.61 | 12.81 | 98.65 | 98.60 | 45.10 |
| SVM-P | DMGSA | 18.0/90 | 98.34 | 98.09 | 99.68 | 10.65 | 98.88 | 99.35 | 45.07 |
| SVM-L | DMGSA | 18.0/90 | 90.02 | 90.14 | 98.25 | 54.42 | 94.47 | 87.01 | 45.38 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.54 | 99.61 | 99.34 | 99.61 | 99.48 | 99.41 | 99.67 | 99.61 | 99.74 | 99.48 |
| DMGSA | FPR | 11.18 | 12.25 | 9.71 | 10.09 | 14.13 | 13.41 | 11.56 | 15.51 | 13.00 | 16.59 |
| DMGSA | FNR | 0.46 | 0.39 | 0.66 | 0.39 | 0.52 | 0.59 | 0.33 | 0.39 | 0.26 | 0.52 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
