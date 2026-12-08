# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.24 ±0.28 | 98.20 ±0.50 | 3.55 ±0.12 | 1.80 ±0.50 | 95.87 ±0.15 | 97.02 ±0.31 | 99.28 ±0.06 |
| SVM-P | DMGSA | 97.36 ±0.30 | 98.55 ±0.45 | 3.63 ±0.17 | 1.45 ±0.45 | 95.80 ±0.21 | 97.15 ±0.33 | 99.33 ±0.12 |
| SVM-L | DMGSA | 96.13 ±0.09 | 96.82 ±0.36 | 4.44 ±0.16 | 3.18 ±0.36 | 94.83 ±0.18 | 95.80 ±0.11 | 98.76 ±0.12 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 40.7/154 | 97.45 | 96.92 | 97.78 | 3.80 | 96.66 | 99.14 | 69.26 |
| SVM-P | DMGSA | 40.7/154 | 97.66 | 97.05 | 98.11 | 3.83 | 96.81 | 99.15 | 69.19 |
| SVM-L | DMGSA | 40.7/154 | 96.42 | 95.87 | 96.31 | 4.50 | 95.51 | 98.72 | 69.43 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.78 | 98.29 | 98.41 | 98.05 | 97.68 | 97.69 | 97.32 | 98.54 | 98.78 | 98.42 |
| DMGSA | FPR | 2.75 | 2.96 | 3.57 | 3.88 | 3.47 | 3.47 | 2.76 | 4.60 | 4.29 | 3.78 |
| DMGSA | FNR | 1.22 | 1.71 | 1.59 | 1.95 | 2.32 | 2.31 | 2.68 | 1.46 | 1.22 | 1.58 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
