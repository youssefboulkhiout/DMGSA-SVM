# DMGSA-SVM results report

Config: pop=30, iters=100, runs=5, train subset=6000, test subset=5000, fitness subset=2000 (3-fold), kPCA fit size=3000, w_acc=0.95.

Cells read `mean ±std` over runs. All values in %, runtime in seconds.

## RT-IoT2022

### 10-fold CV on the training subset, mean ±std over 5 run(s)

| Kernel | Method | Acc | DR | FPR | FNR | Prec | F1 | AUC |
|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 99.12 ±0.12 | 99.78 ±0.10 | 6.75 ±1.73 | 0.22 ±0.10 | 99.24 ±0.19 | 99.51 ±0.07 | 99.04 ±0.90 |
| SVM-R | MGSA | 98.65 ±0.35 | 99.23 ±0.43 | 6.49 ±0.95 | 0.77 ±0.43 | 99.27 ±0.10 | 99.25 ±0.20 | 98.96 ±0.64 |
| SVM-P | PcMGSA | 99.04 ±0.22 | 99.62 ±0.06 | 6.07 ±2.30 | 0.38 ±0.06 | 99.32 ±0.26 | 99.47 ±0.12 | 98.05 ±0.49 |
| SVM-P | MGSA | 98.99 ±0.36 | 99.40 ±0.30 | 4.62 ±0.98 | 0.60 ±0.30 | 99.48 ±0.11 | 99.44 ±0.20 | 98.23 ±0.75 |
| SVM-L | PcMGSA | 95.69 ±1.73 | 97.86 ±0.91 | 23.51 ±20.35 | 2.14 ±0.91 | 97.41 ±2.18 | 97.61 ±0.93 | 92.29 ±5.78 |
| SVM-L | MGSA | 97.03 ±1.14 | 98.24 ±0.82 | 13.64 ±12.75 | 1.76 ±0.82 | 98.48 ±1.38 | 98.35 ±0.62 | 97.03 ±1.18 |

### Held-out test subset (fit on the training subset)

| Kernel | Method | Features kept | Train Acc | Test Acc | Test DR | Test FPR | Test F1 | Test AUC | Runtime (s) |
|---|---|---|---|---|---|---|---|---|---|
| SVM-R | PcMGSA | 11.0/82 | 99.37 | 99.19 | 99.75 | 5.75 | 99.55 | 98.96 | 32.48 |
| SVM-R | MGSA | 15.8/82 | 98.82 | 98.72 | 99.19 | 5.51 | 99.28 | 98.82 | 27.35 |
| SVM-P | PcMGSA | 11.0/82 | 99.45 | 99.05 | 99.60 | 5.87 | 99.47 | 98.42 | 32.63 |
| SVM-P | MGSA | 15.8/82 | 99.49 | 99.17 | 99.55 | 4.21 | 99.54 | 98.14 | 27.39 |
| SVM-L | PcMGSA | 11.0/82 | 95.74 | 95.73 | 97.72 | 21.89 | 97.63 | 92.42 | 32.85 |
| SVM-L | MGSA | 15.8/82 | 97.17 | 97.05 | 97.94 | 10.83 | 98.35 | 97.19 | 27.72 |

### Fold-wise DR / FPR / FNR, SVM-RBF, averaged over runs (cf. Tables 10–12)

| Method | Metric | F1 | F2 | F3 | F4 | F5 | F6 | F7 | F8 | F9 | F10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PcMGSA | DR | 99.78 | 99.74 | 99.74 | 99.85 | 99.85 | 99.89 | 99.78 | 99.78 | 99.74 | 99.67 |
| PcMGSA | FPR | 8.52 | 6.89 | 9.51 | 3.28 | 5.90 | 6.56 | 6.23 | 8.20 | 7.21 | 5.25 |
| PcMGSA | FNR | 0.22 | 0.26 | 0.26 | 0.15 | 0.15 | 0.11 | 0.22 | 0.22 | 0.26 | 0.33 |
| MGSA | DR | 99.55 | 99.07 | 98.96 | 99.41 | 98.96 | 99.41 | 99.15 | 99.44 | 99.07 | 99.29 |
| MGSA | FPR | 6.56 | 8.52 | 6.89 | 4.92 | 6.56 | 7.87 | 4.92 | 5.57 | 6.89 | 6.23 |
| MGSA | FNR | 0.45 | 0.93 | 1.04 | 0.59 | 1.04 | 0.59 | 0.85 | 0.56 | 0.93 | 0.71 |

![convergence](RT-IoT2022/convergence.png)
![dr boxplot](RT-IoT2022/dr_boxplot.png)
![roc](RT-IoT2022/roc.png)
