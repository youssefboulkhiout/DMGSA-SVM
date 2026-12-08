# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.18 ±0.37 | 98.18 ±0.74 | 3.65 ±0.22 | 1.82 ±0.74 | 95.76 ±0.24 | 96.95 ±0.41 | 99.29 ±0.06 |
| SVM-P | DMGSA | 97.22 ±0.51 | 98.38 ±0.82 | 3.75 ±0.39 | 1.62 ±0.82 | 95.67 ±0.45 | 97.00 ±0.56 | 99.27 ±0.17 |
| SVM-L | DMGSA | 96.48 ±0.74 | 98.20 ±0.65 | 4.96 ±1.24 | 1.80 ±0.65 | 94.34 ±1.34 | 96.22 ±0.78 | 98.73 ±0.23 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 38.3/154 | 97.38 | 96.87 | 97.62 | 3.75 | 96.60 | 99.20 | 74.48 |
| SVM-P | DMGSA | 38.3/154 | 97.63 | 97.12 | 98.22 | 3.80 | 96.88 | 99.31 | 74.38 |
| SVM-L | DMGSA | 38.3/154 | 96.76 | 96.25 | 97.76 | 5.02 | 95.96 | 98.65 | 74.79 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.90 | 98.05 | 98.17 | 98.05 | 97.81 | 97.57 | 97.08 | 98.66 | 98.78 | 98.78 |
| DMGSA | FPR | 2.75 | 3.16 | 3.67 | 4.08 | 3.77 | 3.57 | 2.96 | 4.39 | 4.29 | 3.88 |
| DMGSA | FNR | 1.10 | 1.95 | 1.83 | 1.95 | 2.19 | 2.43 | 2.92 | 1.34 | 1.22 | 1.22 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
