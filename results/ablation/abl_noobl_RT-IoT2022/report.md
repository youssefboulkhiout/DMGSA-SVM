# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.15 ±0.16 | 99.74 ±0.13 | 6.00 ±1.23 | 0.26 ±0.13 | 99.32 ±0.14 | 99.53 ±0.09 | 99.33 ±0.49 |
| SVM-P | DMGSA | 99.11 ±0.18 | 99.44 ±0.16 | 3.80 ±0.82 | 0.56 ±0.16 | 99.57 ±0.09 | 99.51 ±0.10 | 98.22 ±0.45 |
| SVM-L | DMGSA | 97.86 ±0.56 | 98.43 ±0.59 | 7.15 ±1.93 | 1.57 ±0.59 | 99.19 ±0.22 | 98.80 ±0.32 | 97.25 ±1.42 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 29.0/164 | 99.56 | 99.26 | 99.68 | 4.45 | 99.59 | 99.49 | 41.20 |
| SVM-P | DMGSA | 29.0/164 | 99.75 | 99.18 | 99.46 | 3.35 | 99.54 | 98.32 | 41.19 |
| SVM-L | DMGSA | 29.0/164 | 98.21 | 98.14 | 98.58 | 5.67 | 98.96 | 97.75 | 41.43 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.67 | 99.70 | 99.89 | 99.78 | 99.67 | 99.96 | 99.63 | 99.81 | 99.59 | 99.67 |
| DMGSA | FPR | 5.90 | 5.90 | 9.51 | 3.28 | 5.25 | 6.56 | 4.92 | 7.54 | 6.56 | 4.59 |
| DMGSA | FNR | 0.33 | 0.30 | 0.11 | 0.22 | 0.33 | 0.04 | 0.37 | 0.19 | 0.41 | 0.33 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
