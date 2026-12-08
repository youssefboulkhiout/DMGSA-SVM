# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## NSL-KDD

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 98.04 ±0.56 | 97.17 ±0.93 | 1.20 ±0.40 | 2.83 ±0.93 | 98.61 ±0.46 | 97.88 ±0.61 | 99.70 ±0.19 |
| SVM-P | DMGSA | 98.07 ±0.41 | 97.47 ±0.73 | 1.40 ±0.20 | 2.53 ±0.73 | 98.38 ±0.24 | 97.92 ±0.45 | 99.49 ±0.20 |
| SVM-L | DMGSA | 94.42 ±1.60 | 92.92 ±2.28 | 4.27 ±1.65 | 7.08 ±2.28 | 95.02 ±1.88 | 93.93 ±1.77 | 97.57 ±1.69 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 16.8/82 | 98.42 | 75.45 | 58.81 | 2.56 | 73.15 | 87.74 | 78.57 |
| SVM-P | DMGSA | 16.8/82 | 98.81 | 77.04 | 61.75 | 2.77 | 75.28 | 83.10 | 78.54 |
| SVM-L | DMGSA | 16.8/82 | 94.58 | 75.58 | 61.86 | 6.30 | 74.20 | 82.27 | 78.81 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 96.85 | 97.57 | 96.85 | 97.35 | 97.63 | 97.71 | 96.06 | 96.85 | 97.35 | 97.50 |
| DMGSA | FPR | 1.43 | 0.62 | 1.43 | 1.25 | 1.25 | 1.06 | 0.50 | 1.37 | 1.19 | 1.87 |
| DMGSA | FNR | 3.15 | 2.43 | 3.15 | 2.65 | 2.37 | 2.29 | 3.94 | 3.15 | 2.65 | 2.50 |

![convergence](nsl_kdd/convergence.png)
![dr boxplot](nsl_kdd/dr_boxplot.png)
![roc](nsl_kdd/roc.png)
