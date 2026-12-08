# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.68 ±0.59 | 99.53 ±0.13 | 12.45 ±4.16 | 0.47 ±0.13 | 97.78 ±0.73 | 98.64 ±0.34 | 99.02 ±0.56 |
| SVM-P | DMGSA | 97.81 ±0.54 | 99.52 ±0.15 | 11.56 ±3.50 | 0.48 ±0.15 | 97.94 ±0.61 | 98.72 ±0.32 | 99.41 ±0.13 |
| SVM-L | DMGSA | 89.76 ±2.15 | 98.57 ±0.63 | 58.62 ±17.22 | 1.43 ±0.63 | 90.31 ±2.57 | 94.23 ±1.12 | 88.28 ±4.98 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 13.0/90 | 97.80 | 97.81 | 99.50 | 11.51 | 98.72 | 99.12 | 46.57 |
| SVM-P | DMGSA | 13.0/90 | 98.02 | 97.96 | 99.49 | 10.47 | 98.80 | 99.55 | 46.54 |
| SVM-L | DMGSA | 13.0/90 | 89.86 | 89.97 | 98.61 | 57.48 | 94.35 | 88.27 | 46.92 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.61 | 99.41 | 99.57 | 99.68 | 99.33 | 99.37 | 99.45 | 99.72 | 99.61 | 99.53 |
| DMGSA | FPR | 10.17 | 10.81 | 11.88 | 11.88 | 13.48 | 12.17 | 12.55 | 14.70 | 11.03 | 15.79 |
| DMGSA | FNR | 0.39 | 0.59 | 0.43 | 0.32 | 0.67 | 0.63 | 0.55 | 0.28 | 0.39 | 0.47 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
