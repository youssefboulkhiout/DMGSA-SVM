# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.24 ±0.46 | 98.03 ±0.79 | 3.42 ±0.35 | 1.97 ±0.79 | 96.01 ±0.41 | 97.00 ±0.51 | 99.30 ±0.13 |
| SVM-P | DMGSA | 97.32 ±0.59 | 98.36 ±1.02 | 3.56 ±0.55 | 1.64 ±1.02 | 95.88 ±0.62 | 97.10 ±0.65 | 99.36 ±0.12 |
| SVM-L | DMGSA | 96.80 ±0.63 | 98.09 ±0.95 | 4.28 ±0.77 | 1.91 ±0.95 | 95.07 ±0.85 | 96.55 ±0.69 | 99.09 ±0.14 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 49.2/154 | 97.52 | 97.00 | 98.01 | 3.85 | 96.75 | 99.19 | 120.99 |
| SVM-P | DMGSA | 49.2/154 | 97.72 | 97.14 | 98.33 | 3.86 | 96.91 | 99.25 | 120.87 |
| SVM-L | DMGSA | 49.2/154 | 97.16 | 96.46 | 97.93 | 4.77 | 96.19 | 99.01 | 121.09 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.17 | 98.10 | 97.80 | 97.88 | 98.02 | 97.52 | 97.73 | 98.32 | 98.54 | 98.17 |
| DMGSA | FPR | 3.00 | 3.43 | 3.37 | 3.67 | 2.94 | 3.86 | 3.07 | 3.86 | 3.62 | 3.43 |
| DMGSA | FNR | 1.83 | 1.90 | 2.20 | 2.12 | 1.98 | 2.48 | 2.27 | 1.68 | 1.46 | 1.83 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
