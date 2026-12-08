# DMGSA-SVM in brief

DMGSA-SVM keeps the three stages of PcGSA-SVM (kernel-PCA extraction, binary GSA wrapper selection,
SVM classification) and changes the search space and the search.

![framework](framework.png)

## Pipeline

1. **Preprocessing** (`dmgsa_svm.data`): label-encode symbolic attributes, set non-finite values to 0,
   standardise with training statistics, draw stratified subsets.
2. **Dual view** (`dmgsa_svm.features`, `models.DMGSASVM`): fit an RBF kernel PCA keeping all d
   components on 3,000 records, and concatenate it with the standardised attributes:
   Z = [X | phi(X)], so the search space has D = 2d columns.
3. **Filter prior**: mutual information I(z_j; y) on the fitness subset, rank-normalised to pi_j in [0, 1].
4. **Memetic MI-guided hybrid binary GSA** (`optimizers.mgsa.MemeticGSA`) maximises
   f(s) = w Acc(s) + (1 - w)(1 - |s| / D), with Acc(s) the 3-fold CV accuracy of an RBF SVM
   (`fitness.WrapperFitness`, results cached by mask).
5. **SVM** (C = 1, gamma = scale) trained on the selected columns, with an RBF, polynomial or linear kernel.

## The search (MemeticGSA)

```text
1   P <- N/2 agents with bits ~ Bernoulli(0.5 + beta (pi - 0.5)), N/2 uniform
2   P <- best N of P and its opposite 1 - P                     # opposition-based init.
3   v <- 0; g <- best agent
4   for t = 1..T:
5       masses M; G <- G0 exp(-alpha t / T); K <- Kbest heaviest agents (N -> 1)
6       a_i <- sum_{j in K, j != i} r_j G M_j / (R_ij + eps) (x_j - x_i)
7       v <- r1 v + a + c r2 (g - x), clipped to [-vmax, vmax]  # memory term
8       flip each bit with probability |tanh(v)|; keep g in the population
9       every L iterations: try 4 add/drop neighbours of g (2 MI-guided, 2 random)
10      after P iterations without improvement: re-seed the worst half around g (10 % mutation)
11  return g
```

| Symbol | Config key | Default |
|---|---|---|
| N, T | `optim.pop_size`, `optim.max_iter` | 30, 100 |
| w | `optim.w_acc` | 0.95 |
| G0, alpha, vmax | `optim.G0`, `optim.alpha`, `optim.vmax` | 100, 20, 6 |
| c (memory) | `optim.mgsa_c_mem` | 1.0 |
| beta (MI init. bias) | `optim.mgsa_init_bias` | 0.8 |
| L (local search period), moves | `optim.mgsa_ls_every`, `optim.mgsa_ls_trials` | 5, 4 |
| P (restart patience) | `optim.mgsa_restart` | 15 |
| transfer | `optim.mgsa_transfer` | `tanh` (`sigmoid` for the ablation) |
| MI prior, opposition init. | `optim.mgsa_use_prior`, `optim.mgsa_obl` | true, true |

## Compared methods

`DMGSA`, `PcGSA` (kernel PCA + binary GSA, Shukla & Dwivedi) and twelve binary wrappers on the raw
attributes: `GSA`, `PSO`, `BBA`, `GWO`, `GA`, `WOA`, `HHO`, `SCA`, `SSA`, `DE`, `CS`, `FA`
(`dmgsa_svm.optimizers`). Any optimiser can also run on the kernel-PCA view (`Pc<name>`, e.g.
`PcWOA`) or on the raw view with the memetic search (`MGSA`); the ablation uses `PcMGSA` and `MGSA`.

Implementation notes for the binary GSA: the force on agent i uses (x_j - x_i); best and worst
masses are taken for a maximisation problem; the passive mass cancels, so the acceleration is
computed directly.
