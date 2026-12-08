# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.36 ±0.53 | 98.11 ±0.88 | 3.28 ±0.41 | 1.89 ±0.88 | 96.18 ±0.48 | 97.13 ±0.59 | 99.29 ±0.08 |
| SVM-P | DMGSA | 97.39 ±0.58 | 98.45 ±0.85 | 3.50 ±0.48 | 1.55 ±0.85 | 95.95 ±0.56 | 97.18 ±0.64 | 99.30 ±0.15 |
| SVM-L | DMGSA | 96.27 ±1.00 | 98.04 ±0.75 | 5.21 ±1.28 | 1.96 ±0.75 | 94.06 ±1.39 | 96.00 ±1.05 | 98.68 ±0.19 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 39.8/154 | 97.64 | 97.13 | 98.14 | 3.72 | 96.89 | 99.19 | 61.70 |
| SVM-P | DMGSA | 39.8/154 | 97.77 | 97.19 | 98.43 | 3.85 | 96.96 | 99.30 | 61.62 |
| SVM-L | DMGSA | 39.8/154 | 96.59 | 96.09 | 98.09 | 5.59 | 95.81 | 98.35 | 61.84 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.32 | 98.17 | 97.95 | 98.17 | 98.39 | 97.66 | 97.95 | 97.37 | 98.83 | 98.32 |
| DMGSA | FPR | 2.69 | 3.12 | 3.12 | 3.61 | 2.88 | 3.80 | 2.94 | 3.68 | 3.56 | 3.37 |
| DMGSA | FNR | 1.68 | 1.83 | 2.05 | 1.83 | 1.61 | 2.34 | 2.05 | 2.63 | 1.17 | 1.68 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
