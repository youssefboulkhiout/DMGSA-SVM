# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## KDD CUP 99

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.65 ±0.18 | 99.62 ±0.21 | 0.24 ±0.15 | 0.38 ±0.21 | 99.94 ±0.04 | 99.78 ±0.11 | 99.95 ±0.03 |
| SVM-P | DMGSA | 99.63 ±0.19 | 99.75 ±0.15 | 0.83 ±0.46 | 0.25 ±0.15 | 99.80 ±0.11 | 99.77 ±0.12 | 99.67 ±0.30 |
| SVM-L | DMGSA | 98.49 ±0.62 | 98.84 ±0.50 | 2.91 ±2.11 | 1.16 ±0.50 | 99.29 ±0.51 | 99.06 ±0.39 | 98.18 ±1.73 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 9.6/82 | 99.81 | 92.68 | 91.07 | 0.66 | 95.25 | 96.02 | 21.58 |
| SVM-P | DMGSA | 9.6/82 | 99.90 | 92.94 | 91.49 | 1.07 | 95.42 | 95.36 | 21.63 |
| SVM-L | DMGSA | 9.6/82 | 98.58 | 89.70 | 87.77 | 2.36 | 93.10 | 93.61 | 21.73 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.63 | 99.79 | 99.63 | 99.54 | 99.50 | 99.63 | 99.63 | 99.54 | 99.67 | 99.63 |
| DMGSA | FPR | 0.17 | 0.68 | 0.00 | 0.17 | 0.17 | 0.17 | 0.51 | 0.17 | 0.17 | 0.17 |
| DMGSA | FNR | 0.37 | 0.21 | 0.37 | 0.46 | 0.50 | 0.37 | 0.37 | 0.46 | 0.33 | 0.37 |

![convergence](kdd99/convergence.png)
![dr boxplot](kdd99/dr_boxplot.png)
![roc](kdd99/roc.png)
