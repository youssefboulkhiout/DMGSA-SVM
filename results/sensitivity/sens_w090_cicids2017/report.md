# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.9.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.22 ±0.35 | 98.18 ±0.72 | 3.58 ±0.06 | 1.82 ±0.72 | 95.84 ±0.09 | 96.99 ±0.39 | 99.30 ±0.16 |
| SVM-P | DMGSA | 97.23 ±0.53 | 98.42 ±0.82 | 3.77 ±0.29 | 1.58 ±0.82 | 95.64 ±0.36 | 97.00 ±0.58 | 99.32 ±0.16 |
| SVM-L | DMGSA | 94.21 ±2.19 | 94.67 ±2.39 | 6.18 ±2.03 | 5.33 ±2.39 | 92.80 ±2.37 | 93.72 ±2.38 | 98.28 ±0.80 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 23.3/154 | 97.41 | 96.98 | 97.95 | 3.83 | 96.73 | 99.29 | 70.81 |
| SVM-P | DMGSA | 23.3/154 | 97.65 | 97.07 | 98.27 | 3.93 | 96.84 | 99.33 | 70.80 |
| SVM-L | DMGSA | 23.3/154 | 94.51 | 94.25 | 94.46 | 5.92 | 93.75 | 98.40 | 71.10 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.78 | 98.17 | 98.29 | 98.41 | 98.17 | 97.57 | 96.83 | 98.54 | 98.54 | 98.54 |
| DMGSA | FPR | 2.86 | 3.16 | 3.57 | 3.98 | 3.37 | 3.47 | 2.86 | 4.29 | 4.39 | 3.88 |
| DMGSA | FNR | 1.22 | 1.83 | 1.71 | 1.59 | 1.83 | 2.43 | 3.17 | 1.46 | 1.46 | 1.46 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
