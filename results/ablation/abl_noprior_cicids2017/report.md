# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.34 ±0.49 | 98.27 ±0.78 | 3.44 ±0.46 | 1.73 ±0.78 | 96.00 ±0.53 | 97.12 ±0.54 | 99.30 ±0.06 |
| SVM-P | DMGSA | 97.43 ±0.57 | 98.48 ±0.89 | 3.45 ±0.49 | 1.52 ±0.89 | 95.99 ±0.56 | 97.22 ±0.62 | 99.41 ±0.08 |
| SVM-L | DMGSA | 95.81 ±0.96 | 97.49 ±0.70 | 5.60 ±1.68 | 2.51 ±0.70 | 93.64 ±1.79 | 95.51 ±0.99 | 98.71 ±0.30 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 35.8/154 | 97.57 | 97.15 | 98.20 | 3.73 | 96.91 | 99.24 | 78.17 |
| SVM-P | DMGSA | 35.8/154 | 97.78 | 97.25 | 98.38 | 3.70 | 97.02 | 99.40 | 78.06 |
| SVM-L | DMGSA | 35.8/154 | 95.95 | 95.53 | 97.43 | 6.06 | 95.22 | 98.72 | 78.32 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.46 | 98.32 | 98.02 | 98.17 | 98.17 | 97.81 | 98.10 | 98.25 | 98.98 | 98.47 |
| DMGSA | FPR | 2.94 | 3.18 | 3.37 | 3.67 | 3.18 | 3.80 | 3.19 | 3.92 | 3.80 | 3.37 |
| DMGSA | FNR | 1.54 | 1.68 | 1.98 | 1.83 | 1.83 | 2.19 | 1.90 | 1.75 | 1.02 | 1.53 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
