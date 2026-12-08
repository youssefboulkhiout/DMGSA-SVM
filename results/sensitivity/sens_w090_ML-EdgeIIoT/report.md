# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.9.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.32 ±0.02 | 99.55 ±0.25 | 14.94 ±1.43 | 0.45 ±0.25 | 97.35 ±0.24 | 98.44 ±0.01 | 99.16 ±0.50 |
| SVM-P | DMGSA | 97.77 ±0.36 | 99.53 ±0.21 | 11.91 ±1.34 | 0.47 ±0.21 | 97.87 ±0.24 | 98.70 ±0.21 | 99.41 ±0.34 |
| SVM-L | DMGSA | 90.63 ±2.32 | 97.86 ±1.60 | 49.11 ±23.84 | 2.14 ±1.60 | 91.76 ±3.50 | 94.67 ±1.15 | 91.25 ±4.23 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 10.3/90 | 97.47 | 97.33 | 99.46 | 14.37 | 98.44 | 99.25 | 44.58 |
| SVM-P | DMGSA | 10.3/90 | 97.98 | 97.73 | 99.46 | 11.82 | 98.67 | 99.46 | 44.57 |
| SVM-L | DMGSA | 10.3/90 | 90.82 | 90.72 | 97.92 | 48.83 | 94.72 | 91.29 | 44.86 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.61 | 99.61 | 99.47 | 99.54 | 99.54 | 99.21 | 99.48 | 99.67 | 99.93 | 99.48 |
| DMGSA | FPR | 12.97 | 12.24 | 13.30 | 11.51 | 15.58 | 17.03 | 15.54 | 19.49 | 15.16 | 16.59 |
| DMGSA | FNR | 0.39 | 0.39 | 0.53 | 0.46 | 0.46 | 0.79 | 0.52 | 0.33 | 0.07 | 0.52 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
