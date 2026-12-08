# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.08 ±0.16 | 99.75 ±0.12 | 6.79 ±1.76 | 0.25 ±0.12 | 99.24 ±0.20 | 99.49 ±0.09 | 99.06 ±0.59 |
| SVM-P | DMGSA | 99.02 ±0.23 | 99.44 ±0.18 | 4.66 ±1.31 | 0.56 ±0.18 | 99.47 ±0.15 | 99.46 ±0.13 | 97.70 ±0.87 |
| SVM-L | DMGSA | 97.55 ±0.96 | 98.60 ±0.17 | 11.74 ±10.80 | 1.40 ±0.17 | 98.69 ±1.18 | 98.64 ±0.52 | 97.71 ±0.73 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 32.6/164 | 99.46 | 99.10 | 99.65 | 5.75 | 99.50 | 99.23 | 36.46 |
| SVM-P | DMGSA | 32.6/164 | 99.69 | 99.10 | 99.40 | 3.58 | 99.50 | 98.43 | 36.44 |
| SVM-L | DMGSA | 32.6/164 | 97.78 | 97.64 | 98.60 | 10.79 | 98.69 | 98.02 | 36.67 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.74 | 99.74 | 99.70 | 99.81 | 99.78 | 99.89 | 99.67 | 99.70 | 99.70 | 99.74 |
| DMGSA | FPR | 6.23 | 6.56 | 9.51 | 3.93 | 6.23 | 6.23 | 5.57 | 8.85 | 9.51 | 5.25 |
| DMGSA | FNR | 0.26 | 0.26 | 0.30 | 0.19 | 0.22 | 0.11 | 0.33 | 0.30 | 0.30 | 0.26 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
