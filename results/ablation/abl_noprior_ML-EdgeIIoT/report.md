# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.83 ±0.46 | 99.54 ±0.18 | 11.54 ±3.16 | 0.46 ±0.18 | 97.94 ±0.56 | 98.73 ±0.27 | 99.39 ±0.43 |
| SVM-P | DMGSA | 98.11 ±0.51 | 99.50 ±0.22 | 9.57 ±2.45 | 0.50 ±0.22 | 98.28 ±0.44 | 98.89 ±0.30 | 99.64 ±0.18 |
| SVM-L | DMGSA | 90.19 ±2.40 | 98.04 ±1.54 | 52.95 ±19.41 | 1.96 ±1.54 | 91.16 ±2.88 | 94.43 ±1.27 | 91.24 ±2.91 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 11.0/90 | 97.99 | 97.98 | 99.48 | 10.29 | 98.81 | 99.43 | 52.07 |
| SVM-P | DMGSA | 11.0/90 | 98.26 | 98.15 | 99.42 | 8.83 | 98.91 | 99.72 | 52.05 |
| SVM-L | DMGSA | 11.0/90 | 90.28 | 90.21 | 98.09 | 53.12 | 94.45 | 91.53 | 52.37 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.84 | 99.37 | 99.61 | 99.65 | 99.37 | 99.41 | 99.33 | 99.72 | 99.65 | 99.41 |
| DMGSA | FPR | 10.39 | 10.38 | 10.37 | 11.24 | 11.74 | 9.78 | 11.68 | 14.27 | 10.81 | 14.70 |
| DMGSA | FNR | 0.16 | 0.63 | 0.39 | 0.35 | 0.63 | 0.59 | 0.67 | 0.28 | 0.35 | 0.59 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
