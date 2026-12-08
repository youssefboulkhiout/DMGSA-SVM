# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.09 ±0.17 | 99.79 ±0.09 | 7.11 ±1.45 | 0.21 ±0.09 | 99.20 ±0.16 | 99.50 ±0.10 | 99.19 ±0.43 |
| SVM-P | DMGSA | 99.03 ±0.28 | 99.47 ±0.20 | 4.82 ±1.20 | 0.53 ±0.20 | 99.46 ±0.14 | 99.46 ±0.16 | 97.93 ±0.69 |
| SVM-L | DMGSA | 98.18 ±0.44 | 98.74 ±0.45 | 6.72 ±0.66 | 1.26 ±0.45 | 99.24 ±0.08 | 98.99 ±0.25 | 98.20 ±0.53 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 50.2/164 | 99.48 | 99.11 | 99.68 | 5.98 | 99.50 | 99.41 | 64.23 |
| SVM-P | DMGSA | 50.2/164 | 99.69 | 99.07 | 99.42 | 4.02 | 99.48 | 98.58 | 64.20 |
| SVM-L | DMGSA | 50.2/164 | 98.63 | 98.36 | 98.87 | 6.18 | 99.08 | 98.64 | 64.33 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.81 | 99.78 | 99.78 | 99.85 | 99.74 | 99.93 | 99.70 | 99.74 | 99.81 | 99.78 |
| DMGSA | FPR | 8.20 | 6.56 | 9.84 | 3.93 | 6.56 | 7.54 | 5.57 | 8.52 | 9.18 | 5.25 |
| DMGSA | FNR | 0.19 | 0.22 | 0.22 | 0.15 | 0.26 | 0.07 | 0.30 | 0.26 | 0.19 | 0.22 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
