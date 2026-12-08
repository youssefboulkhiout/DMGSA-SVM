#!/usr/bin/env python3
"""Download the three public benchmarks that can be fetched automatically (NSL-KDD, KDD CUP 99 and
the CIC-IDS2017 sample) into the layout expected by dmgsa_svm, and check their SHA-256 sums.

    python scripts/download_data.py            # into ./data
    python scripts/download_data.py D:/ids     # any other folder

The four IoT datasets (RT-IoT2022, TON_IoT, ASEADOS-SDN-IoT, Edge-IIoTset) must be downloaded by
hand from their publishers; see docs/DATASETS.md for the sources and the expected file names.
Works on Windows, macOS and Linux (standard library only).
"""
from __future__ import annotations

import hashlib
import sys
import urllib.request
from pathlib import Path

RAW = "https://raw.githubusercontent.com"
FILES = [  # (target, url, sha256 of the file used for the published results)
    ("nsl_kdd/KDDTrain+.txt", f"{RAW}/Jehuty4949/NSL_KDD/master/KDDTrain%2B.txt",
     "1b86d2f957b33082081bba410fe129b475efebcc13c9014c3f447c8271aadf95"),
    ("nsl_kdd/KDDTest+.txt", f"{RAW}/Jehuty4949/NSL_KDD/master/KDDTest%2B.txt",
     "fa46b0935342616aa83b7c2578db355b6a7aaabbc492248172c7a1e8b7ab8f84"),
    ("kdd99/kddcup.data_10_percent.gz", f"{RAW}/baonq-me/kdd-cup-1999/master/kddcup.data_10_percent.gz",
     "8045aca0d84e70e622d1148d7df782496f6333bf6eb979a1b0837c42a9fd9561"),
    ("kdd99/corrected.gz", f"{RAW}/baonq-me/kdd-cup-1999/master/corrected.gz",
     "abd8165508378859b07e38537271f0ebf8a4d7319f643188cd7361e939a05c43"),
    ("cicids2017/CICIDS2017_sample.csv",
     f"{RAW}/Western-OC2-Lab/Intrusion-Detection-System-Using-Machine-Learning/main/data/CICIDS2017_sample.csv",
     "03ba3626a0f9bb73b90c56772893e68b0577285130891cd7d811542c17b032dd"),
]
MANUAL = [  # downloaded by hand (docs/DATASETS.md); checked when present
    ("RT-IoT2022.csv", "8416bc1a7a96c610e9c29589a7ae73133c82da9f64ba3cb88b5106948903e85e"),
    ("TON_IoT_network.csv", "26ddc513552de36de6428b2e578efaed2b57504c716dfba847cc0109a64e1974"),
    ("ASEADOS_SDN_IoT.csv", "0faf2b7d5d8fad3469880d6cff4a59a14dce0fa2deb383d9c49ba047ad06779d"),
    ("ML-EdgeIIoT.csv", "53101fad091af20bee815860962a5016b802ee45d456a141042f6183094c3c1a"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main(root: str = "data") -> int:
    ok = True
    for rel, url, digest in FILES:
        target = Path(root) / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            print(f"downloading {rel} ...", flush=True)
            urllib.request.urlretrieve(url, target)
        match = sha256(target) == digest
        ok &= match
        print(f"  {rel}: {'OK' if match else 'SHA-256 differs from the file used in the paper'}")
    for rel, digest in MANUAL:
        target = Path(root) / rel
        if not target.exists():
            print(f"  {rel}: missing (download it by hand, see docs/DATASETS.md)")
            continue
        match = sha256(target) == digest
        print(f"  {rel}: {'OK' if match else 'SHA-256 differs from the file used in the paper'}")
    print(f"\nDone: {Path(root).resolve()}\nNow add the four IoT CSV files by hand (docs/DATASETS.md), "
          "then check everything with:  dmgsa-svm info --data " + root)
    return 0 if ok else 1  # only the automatic downloads decide the exit code


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
