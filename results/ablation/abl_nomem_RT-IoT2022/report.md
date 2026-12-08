# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.10 ±0.19 | 99.77 ±0.02 | 6.82 ±1.69 | 0.23 ±0.02 | 99.23 ±0.19 | 99.50 ±0.10 | 99.39 ±0.34 |
| SVM-P | DMGSA | 99.20 ±0.18 | 99.55 ±0.13 | 3.90 ±1.40 | 0.45 ±0.13 | 99.56 ±0.16 | 99.55 ±0.10 | 98.34 ±0.21 |
| SVM-L | DMGSA | 98.44 ±0.50 | 99.06 ±0.39 | 7.08 ±1.65 | 0.94 ±0.39 | 99.20 ±0.19 | 99.13 ±0.28 | 98.34 ±0.40 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 42.6/164 | 99.54 | 99.20 | 99.76 | 5.71 | 99.56 | 99.33 | 27.85 |
| SVM-P | DMGSA | 42.6/164 | 99.76 | 99.19 | 99.53 | 3.78 | 99.55 | 98.49 | 27.82 |
| SVM-L | DMGSA | 42.6/164 | 98.83 | 98.63 | 99.12 | 5.75 | 99.24 | 98.55 | 27.99 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.74 | 99.59 | 99.89 | 99.85 | 99.81 | 99.78 | 99.78 | 99.63 | 99.89 | 99.70 |
| DMGSA | FPR | 7.54 | 6.23 | 8.85 | 4.26 | 6.23 | 5.90 | 5.25 | 7.87 | 10.16 | 5.90 |
| DMGSA | FNR | 0.26 | 0.41 | 0.11 | 0.15 | 0.19 | 0.22 | 0.22 | 0.37 | 0.11 | 0.30 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
