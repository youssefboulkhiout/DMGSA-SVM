# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.74 ±0.39 | 99.55 ±0.19 | 12.24 ±3.24 | 0.45 ±0.19 | 97.82 ±0.57 | 98.68 ±0.22 | 99.46 ±0.08 |
| SVM-P | DMGSA | 98.02 ±0.13 | 99.49 ±0.16 | 10.04 ±1.57 | 0.51 ±0.16 | 98.20 ±0.28 | 98.84 ±0.07 | 99.67 ±0.13 |
| SVM-L | DMGSA | 89.77 ±1.43 | 98.11 ±0.33 | 56.07 ±7.65 | 1.89 ±0.33 | 90.59 ±1.19 | 94.20 ±0.78 | 89.24 ±4.50 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 13.0/90 | 97.95 | 97.83 | 99.57 | 11.77 | 98.73 | 99.57 | 41.44 |
| SVM-P | DMGSA | 13.0/90 | 98.29 | 98.16 | 99.54 | 9.39 | 98.92 | 99.74 | 41.41 |
| SVM-L | DMGSA | 13.0/90 | 89.88 | 90.11 | 98.25 | 54.63 | 94.39 | 90.25 | 41.76 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.67 | 99.61 | 99.47 | 99.54 | 99.48 | 99.28 | 99.61 | 99.61 | 99.74 | 99.54 |
| DMGSA | FPR | 10.09 | 10.09 | 9.35 | 9.00 | 15.22 | 13.41 | 11.56 | 14.79 | 13.73 | 15.14 |
| DMGSA | FNR | 0.33 | 0.39 | 0.53 | 0.46 | 0.52 | 0.72 | 0.39 | 0.39 | 0.26 | 0.46 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
