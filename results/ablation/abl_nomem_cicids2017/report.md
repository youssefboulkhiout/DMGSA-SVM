# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.26 ±0.47 | 97.97 ±0.73 | 3.34 ±0.29 | 2.03 ±0.73 | 96.10 ±0.35 | 97.02 ±0.52 | 99.37 ±0.06 |
| SVM-P | DMGSA | 97.39 ±0.57 | 98.46 ±0.93 | 3.51 ±0.38 | 1.54 ±0.93 | 95.93 ±0.45 | 97.17 ±0.62 | 99.40 ±0.13 |
| SVM-L | DMGSA | 95.87 ±1.15 | 97.22 ±1.55 | 5.26 ±1.56 | 2.78 ±1.55 | 93.98 ±1.67 | 95.56 ±1.23 | 98.41 ±1.07 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 44.2/154 | 97.55 | 97.03 | 97.94 | 3.73 | 96.78 | 99.25 | 51.37 |
| SVM-P | DMGSA | 44.2/154 | 97.76 | 97.28 | 98.46 | 3.70 | 97.06 | 99.33 | 51.23 |
| SVM-L | DMGSA | 44.2/154 | 96.22 | 95.56 | 97.24 | 5.85 | 95.23 | 98.39 | 51.69 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.02 | 98.24 | 98.02 | 97.51 | 98.02 | 97.52 | 97.52 | 98.17 | 98.47 | 98.25 |
| DMGSA | FPR | 2.88 | 3.12 | 3.24 | 3.67 | 2.94 | 3.74 | 3.07 | 3.80 | 3.56 | 3.37 |
| DMGSA | FNR | 1.98 | 1.76 | 1.98 | 2.49 | 1.98 | 2.48 | 2.48 | 1.83 | 1.53 | 1.75 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
