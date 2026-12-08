# Datasets

The seven datasets are public and are **not redistributed** in this repository. Put them in a
`data/` folder (or any folder passed with `--data`) with exactly these names:

```text
data/
├── nsl_kdd/KDDTrain+.txt                    NSL-KDD training file
├── nsl_kdd/KDDTest+.txt                     NSL-KDD official test file
├── kdd99/kddcup.data_10_percent.gz          KDD CUP 99, 10 % training file
├── kdd99/corrected.gz                       KDD CUP 99, labelled test file
├── cicids2017/CICIDS2017_sample.csv         CIC-IDS2017 sample (BENIGN + DoS rows are used)
├── RT-IoT2022.csv
├── TON_IoT_network.csv
├── ASEADOS_SDN_IoT.csv
└── ML-EdgeIIoT.csv
```

The first three are downloaded and checked by

```bash
python scripts/download_data.py data
```

The four IoT files must be downloaded by hand and renamed as above. Run the same script again
afterwards: it reports whether each file is identical (SHA-256) to the one used for the paper.

| Dataset (paper name) | Name in the code | Source | File used | Records | Columns |
|---|---|---|---|---|---|
| NSL-KDD | `nsl_kdd` | Tavallaee et al. (2009); copy at github.com/Jehuty4949/NSL_KDD | `KDDTrain+.txt`, `KDDTest+.txt` | 125,973 / 22,544 | 41 + label + difficulty |
| KDD CUP 99 | `kdd99` | UCI KDD archive; copy at github.com/baonq-me/kdd-cup-1999 | `kddcup.data_10_percent.gz`, `corrected.gz` | 494,021 / 311,029 | 41 + label |
| CIC-IDS2017 | `cicids2017` | Sharafaldin et al. (2018); sample at github.com/Western-OC2-Lab/Intrusion-Detection-System-Using-Machine-Learning (`data/CICIDS2017_sample.csv`) | same name | BENIGN + DoS rows | 77 + label |
| RT-IoT2022 | `RT-IoT2022` | UCI Machine Learning Repository, https://archive.ics.uci.edu/dataset/942/rt-iot2022 | `RT_IOT2022.csv`, renamed | 123,117 | 85 |
| TON_IoT (network) | `TON_IoT_network` | UNSW Canberra, https://research.unsw.edu.au/projects/toniot-datasets (network dataset, CSV) | renamed to `TON_IoT_network.csv` | 211,043 | 44 |
| ASEADOS-SDN-IoT | `ASEADOS_SDN_IoT` | Yasarathna & Le-Khac, Internet of Things (2026), doi:10.1016/j.iot.2026.101891; https://aseados.ucd.ie/datasets/SDN-IoT/ | renamed | 457,044 | 84 |
| Edge-IIoTset | `ML-EdgeIIoT` | Ferrag et al. (2022), IEEE Access; Kaggle "Edge-IIoTset" (folder *Selected dataset for ML and DL*) | `ML-EdgeIIoT-dataset.csv`, renamed | 157,800 | 63 |

SHA-256 of the files used for the published results:

| File | SHA-256 |
|---|---|
| `nsl_kdd/KDDTrain+.txt` | `1b86d2f957b33082081bba410fe129b475efebcc13c9014c3f447c8271aadf95` |
| `nsl_kdd/KDDTest+.txt` | `fa46b0935342616aa83b7c2578db355b6a7aaabbc492248172c7a1e8b7ab8f84` |
| `kdd99/kddcup.data_10_percent.gz` | `8045aca0d84e70e622d1148d7df782496f6333bf6eb979a1b0837c42a9fd9561` |
| `kdd99/corrected.gz` | `abd8165508378859b07e38537271f0ebf8a4d7319f643188cd7361e939a05c43` |
| `cicids2017/CICIDS2017_sample.csv` | `03ba3626a0f9bb73b90c56772893e68b0577285130891cd7d811542c17b032dd` |
| `RT-IoT2022.csv` | `8416bc1a7a96c610e9c29589a7ae73133c82da9f64ba3cb88b5106948903e85e` |
| `TON_IoT_network.csv` | `26ddc513552de36de6428b2e578efaed2b57504c716dfba847cc0109a64e1974` |
| `ASEADOS_SDN_IoT.csv` | `0faf2b7d5d8fad3469880d6cff4a59a14dce0fa2deb383d9c49ba047ad06779d` |
| `ML-EdgeIIoT.csv` | `53101fad091af20bee815860962a5016b802ee45d456a141042f6183094c3c1a` |

Several versions of TON_IoT and Edge-IIoTset circulate with different row counts. Another version
works with the code, but its numbers will differ from the paper.

## What the loaders do

* **NSL-KDD, KDD CUP 99**: the official training and test files. Label `normal` is class 0 and every attack is class 1.
* **CIC-IDS2017**: `BENIGN` and `DoS` rows of the sample, stratified 80/20 split. When the full
  `Wednesday-workinghours.pcap_ISCX.csv` is in `data/cicids2017/`, it is used instead (this was not the case for the paper).
* **Any other name** is read from `data/<name>.csv` (or `.xlsx`, `.parquet`) by `load_generic_csv`:
  * the label column is detected (`label`, `Label`, `Attack_label`, ...) or set with `--set data.label_column=...`;
    known settings for the four IoT datasets are in `GENERIC_HINTS` (`src/dmgsa_svm/data/loaders.py`):
    `ML-EdgeIIoT` uses `Attack_label`, `TON_IoT_network` uses `label`, and `RT-IoT2022` uses `Attack_type`,
    with the four normal device profiles (`MQTT_Publish`, `Thing_Speak`, `Wipro_bulb`, `Amazon-Alexa`) as class 0;
  * identifier, IP, timestamp and second-label columns (`attack_cat`, `type`, `Attack_type`, ...) are removed,
    text columns with more than 256 values are dropped, and constant columns are removed;
  * a stratified 80/20 train/test split is drawn with the run's seed.

Run `dmgsa-svm info --data data` to see, for each dataset, the detected label, the normal values and
the number of features kept (Table "Datasets after cleaning" of the paper).

## Your own data

Any CSV with one label column works: `data/MyData.csv` is used with `--datasets MyData`. If the
normal class is not detected, set it, e.g. `--set "data.normal_labels=[Normal]" data.label_column=Class`.
