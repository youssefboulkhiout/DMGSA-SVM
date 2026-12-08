# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## CIC-IDS2017

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 97.32 ±0.54 | 98.15 ±0.87 | 3.37 ±0.39 | 1.85 ±0.87 | 96.07 ±0.46 | 97.09 ±0.59 | 99.37 ±0.08 |
| SVM-P | DMGSA | 97.36 ±0.51 | 98.43 ±0.80 | 3.53 ±0.42 | 1.57 ±0.80 | 95.91 ±0.49 | 97.15 ±0.56 | 99.41 ±0.12 |
| SVM-L | DMGSA | 95.33 ±1.75 | 96.37 ±2.47 | 5.54 ±1.81 | 3.63 ±2.47 | 93.62 ±1.97 | 94.95 ±1.91 | 98.50 ±0.58 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 37.6/154 | 97.57 | 97.04 | 98.00 | 3.76 | 96.80 | 99.29 | 74.04 |
| SVM-P | DMGSA | 37.6/154 | 97.78 | 97.24 | 98.45 | 3.77 | 97.02 | 99.35 | 73.96 |
| SVM-L | DMGSA | 37.6/154 | 95.66 | 95.17 | 96.52 | 5.96 | 94.79 | 98.54 | 74.27 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 98.32 | 98.32 | 98.24 | 97.80 | 98.17 | 97.59 | 97.95 | 98.25 | 98.61 | 98.25 |
| DMGSA | FPR | 2.81 | 3.24 | 3.49 | 3.55 | 2.88 | 3.62 | 3.25 | 3.80 | 3.68 | 3.43 |
| DMGSA | FNR | 1.68 | 1.68 | 1.76 | 2.20 | 1.83 | 2.41 | 2.05 | 1.75 | 1.39 | 1.75 |

![convergence](cicids2017/convergence.png)
![dr boxplot](cicids2017/dr_boxplot.png)
![roc](cicids2017/roc.png)
