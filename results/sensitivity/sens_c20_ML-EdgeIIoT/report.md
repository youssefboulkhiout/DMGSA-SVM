# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.06 ±0.17 | 99.69 ±0.30 | 10.94 ±2.65 | 0.31 ±0.30 | 98.05 ±0.46 | 98.86 ±0.10 | 99.37 ±0.44 |
| SVM-P | DMGSA | 98.45 ±0.34 | 99.72 ±0.16 | 8.52 ±2.73 | 0.28 ±0.16 | 98.47 ±0.48 | 99.09 ±0.20 | 99.72 ±0.08 |
| SVM-L | DMGSA | 89.88 ±3.40 | 98.86 ±0.70 | 59.46 ±23.57 | 1.14 ±0.70 | 90.24 ±3.58 | 94.32 ±1.82 | 88.45 ±8.69 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 10.7/90 | 98.17 | 97.89 | 99.71 | 12.12 | 98.76 | 99.39 | 47.43 |
| SVM-P | DMGSA | 10.7/90 | 98.68 | 98.57 | 99.75 | 7.92 | 99.16 | 99.83 | 47.41 |
| SVM-L | DMGSA | 10.7/90 | 90.00 | 90.37 | 98.91 | 56.58 | 94.58 | 89.98 | 47.74 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.74 | 99.61 | 99.74 | 99.80 | 99.67 | 99.61 | 99.67 | 99.80 | 99.67 | 99.61 |
| DMGSA | FPR | 8.65 | 7.57 | 8.27 | 9.00 | 11.23 | 12.68 | 11.92 | 15.16 | 11.56 | 13.34 |
| DMGSA | FNR | 0.26 | 0.39 | 0.26 | 0.20 | 0.33 | 0.39 | 0.33 | 0.20 | 0.33 | 0.39 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
