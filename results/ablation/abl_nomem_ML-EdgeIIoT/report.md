# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.47 ±0.56 | 99.58 ±0.22 | 14.16 ±4.13 | 0.42 ±0.22 | 97.49 ±0.72 | 98.52 ±0.32 | 99.16 ±0.48 |
| SVM-P | DMGSA | 97.70 ±0.58 | 99.54 ±0.24 | 12.40 ±4.47 | 0.46 ±0.24 | 97.79 ±0.77 | 98.66 ±0.33 | 99.48 ±0.37 |
| SVM-L | DMGSA | 91.10 ±2.94 | 98.95 ±0.85 | 52.04 ±21.83 | 1.05 ±0.85 | 91.38 ±3.29 | 94.98 ±1.57 | 91.83 ±5.00 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 16.6/90 | 97.63 | 97.59 | 99.54 | 13.12 | 98.59 | 99.27 | 42.50 |
| SVM-P | DMGSA | 16.6/90 | 97.92 | 97.85 | 99.51 | 11.25 | 98.74 | 99.58 | 42.47 |
| SVM-L | DMGSA | 16.6/90 | 91.18 | 91.33 | 98.88 | 50.16 | 95.10 | 91.89 | 42.86 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.76 | 99.61 | 99.45 | 99.68 | 99.45 | 99.49 | 99.61 | 99.72 | 99.76 | 99.29 |
| DMGSA | FPR | 13.84 | 13.63 | 12.32 | 13.84 | 15.43 | 12.83 | 13.19 | 15.56 | 14.06 | 16.86 |
| DMGSA | FNR | 0.24 | 0.39 | 0.55 | 0.32 | 0.55 | 0.51 | 0.39 | 0.28 | 0.24 | 0.71 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
