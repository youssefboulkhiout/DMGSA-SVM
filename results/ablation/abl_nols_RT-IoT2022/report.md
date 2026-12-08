# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.04 ±0.10 | 99.74 ±0.09 | 7.21 ±1.58 | 0.26 ±0.09 | 99.19 ±0.18 | 99.47 ±0.06 | 99.13 ±0.58 |
| SVM-P | DMGSA | 99.12 ±0.12 | 99.52 ±0.10 | 4.46 ±1.47 | 0.48 ±0.10 | 99.50 ±0.17 | 99.51 ±0.06 | 97.38 ±0.70 |
| SVM-L | DMGSA | 97.56 ±0.96 | 98.91 ±0.44 | 14.43 ±11.75 | 1.09 ±0.44 | 98.39 ±1.27 | 98.65 ±0.52 | 96.68 ±1.51 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 26.2/164 | 99.50 | 99.16 | 99.68 | 5.43 | 99.53 | 98.71 | 37.03 |
| SVM-P | DMGSA | 26.2/164 | 99.72 | 99.07 | 99.45 | 4.25 | 99.48 | 97.57 | 37.04 |
| SVM-L | DMGSA | 26.2/164 | 97.73 | 97.66 | 98.89 | 13.19 | 98.71 | 97.36 | 37.38 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.78 | 99.70 | 99.78 | 99.78 | 99.78 | 99.85 | 99.67 | 99.63 | 99.74 | 99.74 |
| DMGSA | FPR | 8.20 | 6.89 | 10.16 | 3.28 | 5.90 | 7.21 | 6.56 | 8.85 | 9.18 | 5.90 |
| DMGSA | FNR | 0.22 | 0.30 | 0.22 | 0.22 | 0.22 | 0.15 | 0.33 | 0.37 | 0.26 | 0.26 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
