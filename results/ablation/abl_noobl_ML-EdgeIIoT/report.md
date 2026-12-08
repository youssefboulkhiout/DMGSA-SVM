# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.64 ±0.43 | 99.50 ±0.23 | 12.56 ±2.59 | 0.50 ±0.23 | 97.76 ±0.45 | 98.62 ±0.25 | 99.31 ±0.20 |
| SVM-P | DMGSA | 97.75 ±0.47 | 99.42 ±0.18 | 11.39 ±2.34 | 0.58 ±0.18 | 97.96 ±0.41 | 98.68 ±0.27 | 99.53 ±0.18 |
| SVM-L | DMGSA | 90.37 ±3.68 | 97.80 ±1.64 | 50.43 ±30.02 | 2.20 ±1.64 | 91.64 ±4.40 | 94.54 ±1.90 | 89.15 ±11.56 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 13.0/90 | 97.82 | 97.83 | 99.45 | 11.04 | 98.73 | 99.44 | 55.02 |
| SVM-P | DMGSA | 13.0/90 | 97.96 | 98.06 | 99.48 | 9.71 | 98.86 | 99.65 | 54.99 |
| SVM-L | DMGSA | 13.0/90 | 90.45 | 90.42 | 97.79 | 50.05 | 94.58 | 89.68 | 55.32 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.84 | 99.45 | 99.49 | 99.61 | 99.25 | 99.41 | 99.29 | 99.72 | 99.49 | 99.45 |
| DMGSA | FPR | 11.47 | 12.11 | 11.88 | 11.46 | 13.04 | 11.74 | 12.33 | 14.70 | 12.33 | 14.49 |
| DMGSA | FNR | 0.16 | 0.55 | 0.51 | 0.39 | 0.75 | 0.59 | 0.71 | 0.28 | 0.51 | 0.55 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
