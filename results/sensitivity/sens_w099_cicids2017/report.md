# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.99.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.29 ±0.33 | 98.28 ±0.41 | 3.54 ±0.25 | 1.72 ±0.41 | 95.89 ±0.29 | 97.06 ±0.35 | 99.26 ±0.20 |
| SVM-P | DMGSA | 97.32 ±0.37 | 98.55 ±0.71 | 3.71 ±0.08 | 1.45 ±0.71 | 95.72 ±0.12 | 97.11 ±0.41 | 99.35 ±0.12 |
| SVM-L | DMGSA | 96.32 ±0.77 | 98.53 ±0.24 | 5.52 ±1.22 | 1.47 ±0.24 | 93.75 ±1.31 | 96.07 ±0.80 | 98.92 ±0.31 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 46.0/154 | 97.52 | 97.12 | 98.04 | 3.65 | 96.88 | 99.21 | 78.18 |
| SVM-P | DMGSA | 46.0/154 | 97.63 | 97.29 | 98.43 | 3.66 | 97.07 | 99.33 | 78.05 |
| SVM-L | DMGSA | 46.0/154 | 96.58 | 96.11 | 98.35 | 5.76 | 95.85 | 98.97 | 78.24 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.54 | 98.54 | 98.41 | 98.17 | 98.05 | 97.57 | 97.08 | 98.66 | 98.78 | 99.03 |
| DMGSA | FPR | 2.86 | 3.27 | 3.57 | 3.77 | 3.57 | 3.37 | 2.66 | 4.29 | 4.29 | 3.78 |
| DMGSA | FNR | 1.46 | 1.46 | 1.59 | 1.83 | 1.95 | 2.43 | 2.92 | 1.34 | 1.22 | 0.97 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
