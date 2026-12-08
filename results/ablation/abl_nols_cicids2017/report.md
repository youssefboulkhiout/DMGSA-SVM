# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.29 ±0.52 | 98.08 ±0.73 | 3.38 ±0.38 | 1.92 ±0.73 | 96.06 ±0.46 | 97.06 ±0.57 | 99.26 ±0.11 |
| SVM-P | DMGSA | 97.36 ±0.57 | 98.52 ±0.75 | 3.61 ±0.47 | 1.48 ±0.75 | 95.82 ±0.55 | 97.14 ±0.62 | 99.36 ±0.10 |
| SVM-L | DMGSA | 95.68 ±0.62 | 96.45 ±0.90 | 4.97 ±0.51 | 3.55 ±0.90 | 94.23 ±0.58 | 95.32 ±0.68 | 98.53 ±0.48 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 37.4/154 | 97.58 | 97.13 | 98.10 | 3.69 | 96.89 | 99.17 | 77.15 |
| SVM-P | DMGSA | 37.4/154 | 97.79 | 97.26 | 98.53 | 3.81 | 97.03 | 99.25 | 77.02 |
| SVM-L | DMGSA | 37.4/154 | 96.09 | 95.62 | 96.59 | 5.19 | 95.26 | 98.53 | 77.34 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.39 | 98.17 | 97.95 | 98.10 | 98.02 | 97.74 | 97.73 | 98.03 | 98.39 | 98.32 |
| DMGSA | FPR | 2.57 | 3.18 | 3.49 | 3.73 | 3.00 | 3.80 | 3.07 | 3.74 | 3.80 | 3.43 |
| DMGSA | FNR | 1.61 | 1.83 | 2.05 | 1.90 | 1.98 | 2.26 | 2.27 | 1.97 | 1.61 | 1.68 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
