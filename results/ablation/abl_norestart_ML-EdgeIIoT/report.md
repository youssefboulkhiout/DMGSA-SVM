# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## ML-EdgeIIoT

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.64 ±0.45 | 99.50 ±0.17 | 12.60 ±2.72 | 0.50 ±0.17 | 97.75 ±0.48 | 98.62 ±0.26 | 99.10 ±0.60 |
| SVM-P | DMGSA | 97.94 ±0.33 | 99.57 ±0.14 | 10.98 ±1.97 | 0.43 ±0.14 | 98.04 ±0.35 | 98.79 ±0.19 | 99.51 ±0.29 |
| SVM-L | DMGSA | 88.64 ±2.81 | 98.75 ±1.53 | 66.91 ±23.67 | 1.25 ±1.53 | 89.16 ±3.36 | 93.66 ±1.42 | 86.53 ±6.85 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 11.6/90 | 97.82 | 97.80 | 99.51 | 11.61 | 98.71 | 99.15 | 41.89 |
| SVM-P | DMGSA | 11.6/90 | 98.10 | 98.09 | 99.50 | 9.66 | 98.88 | 99.56 | 41.85 |
| SVM-L | DMGSA | 11.6/90 | 88.66 | 88.71 | 98.80 | 66.75 | 93.70 | 86.54 | 42.37 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.76 | 99.37 | 99.61 | 99.61 | 99.37 | 99.37 | 99.33 | 99.72 | 99.49 | 99.41 |
| DMGSA | FPR | 11.46 | 11.24 | 11.45 | 12.11 | 11.96 | 11.96 | 12.77 | 14.49 | 12.33 | 16.22 |
| DMGSA | FNR | 0.24 | 0.63 | 0.39 | 0.39 | 0.63 | 0.63 | 0.67 | 0.28 | 0.51 | 0.59 |

![convergence](ML-EdgeIIoT/convergence.png)
![dr boxplot](ML-EdgeIIoT/dr_boxplot.png)
![roc](ML-EdgeIIoT/roc.png)
