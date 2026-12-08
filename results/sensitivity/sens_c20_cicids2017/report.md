# DMGSA-SVM results report

Config: pop=30, iters=100, runs=3, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 3 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.20 ±0.38 | 98.27 ±0.42 | 3.70 ±0.38 | 1.73 ±0.42 | 95.72 ±0.44 | 96.97 ±0.41 | 99.27 ±0.06 |
| SVM-P | DMGSA | 97.36 ±0.50 | 98.60 ±0.65 | 3.67 ±0.43 | 1.40 ±0.65 | 95.75 ±0.49 | 97.15 ±0.54 | 99.35 ±0.11 |
| SVM-L | DMGSA | 95.52 ±1.09 | 96.49 ±1.64 | 5.29 ±0.71 | 3.51 ±1.64 | 93.88 ±0.86 | 95.15 ±1.20 | 98.60 ±0.22 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 35.0/154 | 97.46 | 96.93 | 97.82 | 3.82 | 96.67 | 99.16 | 83.76 |
| SVM-P | DMGSA | 35.0/154 | 97.73 | 97.22 | 98.39 | 3.76 | 96.99 | 99.22 | 83.67 |
| SVM-L | DMGSA | 35.0/154 | 95.92 | 95.27 | 96.33 | 5.61 | 94.89 | 98.53 | 83.96 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.66 | 98.41 | 98.41 | 98.29 | 97.93 | 97.32 | 97.44 | 98.78 | 98.78 | 98.66 |
| DMGSA | FPR | 2.75 | 3.26 | 3.77 | 3.98 | 4.08 | 3.57 | 3.06 | 4.29 | 4.29 | 3.88 |
| DMGSA | FNR | 1.34 | 1.59 | 1.59 | 1.71 | 2.07 | 2.68 | 2.56 | 1.22 | 1.22 | 1.34 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
