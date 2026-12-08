# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.99.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.73 ±0.66 | 99.67 ±0.09 | 12.92 ±4.60 | 0.33 ±0.09 | 97.70 ±0.80 | 98.67 ±0.38 | 99.38 ±0.28 |
| SVM-P | DMGSA | 98.26 ±0.53 | 99.67 ±0.09 | 9.49 ±2.96 | 0.33 ±0.09 | 98.30 ±0.52 | 98.98 ±0.31 | 99.75 ±0.13 |
| SVM-L | DMGSA | 92.64 ±3.30 | 98.32 ±1.63 | 38.56 ±23.20 | 1.68 ±1.63 | 93.45 ±3.61 | 95.79 ±1.81 | 93.55 ±5.74 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 22.3/90 | 97.88 | 97.75 | 99.67 | 12.81 | 98.68 | 99.49 | 47.56 |
| SVM-P | DMGSA | 22.3/90 | 98.46 | 98.29 | 99.63 | 9.05 | 99.00 | 99.76 | 47.52 |
| SVM-L | DMGSA | 22.3/90 | 92.81 | 92.83 | 98.35 | 37.49 | 95.89 | 93.67 | 47.76 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.80 | 99.61 | 99.67 | 99.80 | 99.41 | 99.48 | 99.80 | 99.74 | 99.80 | 99.54 |
| DMGSA | FPR | 11.18 | 12.27 | 9.72 | 9.37 | 13.77 | 13.77 | 11.56 | 16.95 | 15.53 | 15.14 |
| DMGSA | FNR | 0.20 | 0.39 | 0.33 | 0.20 | 0.59 | 0.52 | 0.20 | 0.26 | 0.20 | 0.46 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
