# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.10 ±0.13 | 99.73 ±0.13 | 6.46 ±1.44 | 0.27 ±0.13 | 99.27 ±0.16 | 99.50 ±0.07 | 99.49 ±0.23 |
| SVM-P | DMGSA | 99.07 ±0.12 | 99.44 ±0.15 | 4.23 ±0.88 | 0.56 ±0.15 | 99.52 ±0.10 | 99.48 ±0.06 | 98.17 ±0.69 |
| SVM-L | DMGSA | 96.76 ±1.25 | 98.66 ±0.97 | 19.97 ±14.43 | 1.34 ±0.97 | 97.79 ±1.56 | 98.21 ±0.69 | 96.39 ±2.80 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 25.6/164 | 99.50 | 99.15 | 99.59 | 4.76 | 99.53 | 99.42 | 36.26 |
| SVM-P | DMGSA | 25.6/164 | 99.69 | 99.20 | 99.47 | 3.19 | 99.56 | 98.41 | 36.26 |
| SVM-L | DMGSA | 25.6/164 | 97.04 | 96.89 | 98.67 | 18.86 | 98.28 | 97.09 | 36.63 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.70 | 99.63 | 99.78 | 99.70 | 99.70 | 99.89 | 99.70 | 99.55 | 99.81 | 99.78 |
| DMGSA | FPR | 7.21 | 5.90 | 8.20 | 3.61 | 6.56 | 6.56 | 5.25 | 7.54 | 8.52 | 5.25 |
| DMGSA | FNR | 0.30 | 0.37 | 0.22 | 0.30 | 0.30 | 0.11 | 0.30 | 0.45 | 0.19 | 0.22 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
