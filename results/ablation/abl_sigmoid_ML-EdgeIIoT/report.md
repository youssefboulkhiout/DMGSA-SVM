# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.12 ±0.49 | 99.54 ±0.20 | 16.13 ±3.95 | 0.46 ±0.20 | 97.14 ±0.67 | 98.32 ±0.28 | 99.13 ±0.61 |
| SVM-P | DMGSA | 97.65 ±0.44 | 99.48 ±0.20 | 12.43 ±2.57 | 0.52 ±0.20 | 97.78 ±0.45 | 98.62 ±0.26 | 99.55 ±0.35 |
| SVM-L | DMGSA | 90.68 ±2.48 | 99.33 ±0.52 | 56.84 ±18.62 | 0.67 ±0.52 | 90.65 ±2.88 | 94.76 ±1.33 | 90.48 ±4.86 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 18.4/90 | 97.31 | 97.38 | 99.52 | 14.42 | 98.47 | 99.26 | 98.66 |
| SVM-P | DMGSA | 18.4/90 | 97.87 | 97.84 | 99.48 | 11.19 | 98.73 | 99.67 | 98.61 |
| SVM-L | DMGSA | 18.4/90 | 90.73 | 91.10 | 99.43 | 54.68 | 94.99 | 91.07 | 99.02 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.76 | 99.68 | 99.57 | 99.57 | 99.33 | 99.33 | 99.37 | 99.69 | 99.65 | 99.41 |
| DMGSA | FPR | 15.57 | 16.87 | 16.20 | 13.84 | 16.30 | 15.00 | 16.01 | 19.68 | 13.41 | 18.38 |
| DMGSA | FNR | 0.24 | 0.32 | 0.43 | 0.43 | 0.67 | 0.67 | 0.63 | 0.31 | 0.35 | 0.59 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
