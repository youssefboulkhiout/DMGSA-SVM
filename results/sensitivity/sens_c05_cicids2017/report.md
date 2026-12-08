# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.27 ±0.35 | 98.29 ±0.58 | 3.59 ±0.23 | 1.71 ±0.58 | 95.83 ±0.26 | 97.04 ±0.39 | 99.34 ±0.13 |
| SVM-P | DMGSA | 97.38 ±0.56 | 98.60 ±0.76 | 3.64 ±0.42 | 1.40 ±0.76 | 95.79 ±0.50 | 97.17 ±0.61 | 99.44 ±0.04 |
| SVM-L | DMGSA | 95.76 ±0.73 | 97.70 ±0.56 | 5.86 ±1.66 | 2.30 ±0.56 | 93.38 ±1.74 | 95.47 ±0.73 | 98.83 ±0.22 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 36.0/154 | 97.46 | 96.99 | 97.94 | 3.81 | 96.73 | 99.20 | 69.84 |
| SVM-P | DMGSA | 36.0/154 | 97.77 | 97.29 | 98.46 | 3.69 | 97.07 | 99.30 | 69.76 |
| SVM-L | DMGSA | 36.0/154 | 96.16 | 95.54 | 97.29 | 5.93 | 95.22 | 98.76 | 70.08 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.66 | 98.66 | 98.54 | 98.17 | 97.93 | 97.69 | 97.20 | 98.54 | 98.66 | 98.90 |
| DMGSA | FPR | 2.75 | 3.16 | 3.47 | 4.08 | 3.57 | 3.37 | 2.96 | 4.39 | 4.19 | 3.98 |
| DMGSA | FNR | 1.34 | 1.34 | 1.46 | 1.83 | 2.07 | 2.31 | 2.80 | 1.46 | 1.34 | 1.10 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
