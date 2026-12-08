# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.34 ±0.55 | 98.08 ±0.88 | 3.29 ±0.42 | 1.92 ±0.88 | 96.16 ±0.49 | 97.11 ±0.61 | 99.29 ±0.08 |
| SVM-P | DMGSA | 97.37 ±0.57 | 98.41 ±0.92 | 3.50 ±0.47 | 1.59 ±0.92 | 95.94 ±0.54 | 97.15 ±0.63 | 99.31 ±0.14 |
| SVM-L | DMGSA | 96.45 ±0.78 | 97.85 ±0.98 | 4.72 ±0.68 | 2.15 ±0.98 | 94.58 ±0.78 | 96.18 ±0.84 | 98.66 ±0.24 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 37.6/154 | 97.63 | 97.12 | 98.12 | 3.73 | 96.88 | 99.19 | 67.61 |
| SVM-P | DMGSA | 37.6/154 | 97.74 | 97.19 | 98.44 | 3.85 | 96.96 | 99.27 | 67.53 |
| SVM-L | DMGSA | 37.6/154 | 96.85 | 96.25 | 97.76 | 5.01 | 95.96 | 98.39 | 67.76 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.32 | 98.17 | 97.88 | 98.17 | 98.17 | 97.74 | 97.95 | 97.30 | 98.83 | 98.32 |
| DMGSA | FPR | 2.63 | 3.12 | 3.12 | 3.61 | 2.88 | 3.86 | 2.94 | 3.74 | 3.62 | 3.37 |
| DMGSA | FNR | 1.68 | 1.83 | 2.12 | 1.83 | 1.83 | 2.26 | 2.05 | 2.70 | 1.17 | 1.68 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
