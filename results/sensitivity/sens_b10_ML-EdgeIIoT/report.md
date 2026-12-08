# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.62 ±0.43 | 99.55 ±0.29 | 12.99 ±2.02 | 0.45 ±0.29 | 97.68 ±0.36 | 98.61 ±0.25 | 98.79 ±0.66 |
| SVM-P | DMGSA | 97.86 ±0.48 | 99.56 ±0.25 | 11.51 ±2.12 | 0.44 ±0.25 | 97.94 ±0.37 | 98.74 ±0.28 | 99.29 ±0.24 |
| SVM-L | DMGSA | 90.10 ±3.99 | 98.60 ±1.22 | 56.61 ±32.03 | 1.40 ±1.22 | 90.74 ±4.64 | 94.44 ±2.05 | 87.20 ±8.20 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 10.0/90 | 97.78 | 97.65 | 99.53 | 12.68 | 98.62 | 98.87 | 45.02 |
| SVM-P | DMGSA | 10.0/90 | 98.01 | 97.76 | 99.52 | 11.90 | 98.69 | 99.35 | 44.98 |
| SVM-L | DMGSA | 10.0/90 | 90.19 | 90.32 | 98.57 | 55.02 | 94.56 | 87.03 | 45.30 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.54 | 99.54 | 99.41 | 99.67 | 99.74 | 99.54 | 99.54 | 99.61 | 99.67 | 99.28 |
| DMGSA | FPR | 11.52 | 10.79 | 13.65 | 9.00 | 13.04 | 13.04 | 13.37 | 16.60 | 12.65 | 16.25 |
| DMGSA | FNR | 0.46 | 0.46 | 0.59 | 0.33 | 0.26 | 0.46 | 0.46 | 0.39 | 0.33 | 0.72 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
