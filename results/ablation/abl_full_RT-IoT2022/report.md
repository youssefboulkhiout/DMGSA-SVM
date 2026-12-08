# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 99.08 ±0.19 | 99.75 ±0.13 | 6.82 ±1.77 | 0.25 ±0.13 | 99.23 ±0.20 | 99.49 ±0.10 | 99.09 ±0.56 |
| SVM-P | DMGSA | 98.99 ±0.24 | 99.41 ±0.21 | 4.69 ±1.12 | 0.59 ±0.21 | 99.47 ±0.13 | 99.44 ±0.14 | 97.72 ±0.80 |
| SVM-L | DMGSA | 97.56 ±1.01 | 98.60 ±0.13 | 11.70 ±10.72 | 1.40 ±0.13 | 98.69 ±1.18 | 98.64 ±0.55 | 97.58 ±0.71 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | DMGSA | 31.8/164 | 99.46 | 99.10 | 99.65 | 5.79 | 99.50 | 99.25 | 36.60 |
| SVM-P | DMGSA | 31.8/164 | 99.69 | 99.09 | 99.38 | 3.46 | 99.49 | 98.48 | 36.59 |
| SVM-L | DMGSA | 31.8/164 | 97.81 | 97.68 | 98.69 | 11.26 | 98.71 | 97.98 | 36.87 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DMGSA | DR | 99.74 | 99.74 | 99.70 | 99.85 | 99.81 | 99.89 | 99.67 | 99.70 | 99.70 | 99.70 |
| DMGSA | FPR | 6.23 | 6.56 | 9.84 | 3.93 | 6.23 | 6.23 | 5.57 | 8.85 | 9.51 | 5.25 |
| DMGSA | FNR | 0.26 | 0.26 | 0.30 | 0.15 | 0.19 | 0.11 | 0.33 | 0.30 | 0.30 | 0.30 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
