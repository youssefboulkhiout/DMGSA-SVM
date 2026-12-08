"""Dataset loaders.

Each loader returns raw train/test frames plus a binary target (0 = normal/benign,
1 = attack). NSL-KDD, KDD CUP 99 and CIC-IDS2017 have dedicated loaders; any other
dataset is read from ``<root>/<name>.csv`` by :func:`load_generic_csv`, which detects
the label column and removes identifier, timestamp and leaky columns.
See ``docs/DATASETS.md`` for the expected file names.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Callable

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

if TYPE_CHECKING:  # pragma: no cover
    from ..config import ExperimentConfig


KDD_COLUMNS = [
    "duration", "protocol_type", "service", "flag", "src_bytes", "dst_bytes", "land",
    "wrong_fragment", "urgent", "hot", "num_failed_logins", "logged_in", "num_compromised",
    "root_shell", "su_attempted", "num_root", "num_file_creations", "num_shells",
    "num_access_files", "num_outbound_cmds", "is_host_login", "is_guest_login", "count",
    "srv_count", "serror_rate", "srv_serror_rate", "rerror_rate", "srv_rerror_rate",
    "same_srv_rate", "diff_srv_rate", "srv_diff_host_rate", "dst_host_count",
    "dst_host_srv_count", "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate", "dst_host_serror_rate",
    "dst_host_srv_serror_rate", "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
]
KDD_CATEGORICAL = ["protocol_type", "service", "flag"]


@dataclass
class Dataset:
    name: str
    X_train: pd.DataFrame
    y_train: np.ndarray
    X_test: pd.DataFrame
    y_test: np.ndarray
    categorical: list[str]

    @property
    def n_features(self) -> int:
        return self.X_train.shape[1]

    def summary(self) -> str:
        def share(y: np.ndarray) -> str:
            return f"{len(y):,} records, {100 * y.mean():.2f}% attack"
        return (f"{self.name}: {self.n_features} features | train {share(self.y_train)} | "
                f"test {share(self.y_test)}")


def _first_existing(*paths: Path) -> Path:
    for p in paths:
        if p.exists():
            return p
    raise FileNotFoundError(
        "None of these files exist: " + ", ".join(map(str, paths))
        + ". Run scripts/download_data.sh or set data.root."
    )


def _read_kdd(path: Path, has_difficulty: bool) -> tuple[pd.DataFrame, np.ndarray]:
    names = KDD_COLUMNS + ["label"] + (["difficulty"] if has_difficulty else [])
    df = pd.read_csv(path, header=None, names=names)
    labels = df["label"].astype(str).str.strip().str.rstrip(".")
    y = (labels != "normal").astype(np.int64).to_numpy()
    return df[KDD_COLUMNS].copy(), y


def load_nsl_kdd(root: Path, **_: object) -> Dataset:
    d = root / "nsl_kdd"
    Xtr, ytr = _read_kdd(d / "KDDTrain+.txt", has_difficulty=True)
    Xte, yte = _read_kdd(d / "KDDTest+.txt", has_difficulty=True)
    return Dataset("nsl_kdd", Xtr, ytr, Xte, yte, KDD_CATEGORICAL)


def load_kdd99(root: Path, **_: object) -> Dataset:
    d = root / "kdd99"
    train = _first_existing(d / "kddcup.data_10_percent.gz", d / "kddcup.data_10_percent")
    test = _first_existing(d / "corrected.gz", d / "corrected")
    Xtr, ytr = _read_kdd(train, has_difficulty=False)
    Xte, yte = _read_kdd(test, has_difficulty=False)
    return Dataset("kdd99", Xtr, ytr, Xte, yte, KDD_CATEGORICAL)


def load_cicids2017(root: Path, cic_test_fraction: float = 0.2,
                    attack_labels: list[str] | None = None, seed: int = 42, **_: object) -> Dataset:
    """CIC-IDS2017, Wednesday (DoS) traffic.

    Uses the full ``Wednesday-workinghours.pcap_ISCX.csv`` when present.
    Otherwise uses ``CICIDS2017_sample.csv`` from the public
    Western-OC2-Lab repository (see docs/DATASETS.md), restricted to BENIGN plus ``attack_labels`` (DoS),
    which is the closest match to the Wednesday subset.
    """
    d = root / "cicids2017"
    full = d / "Wednesday-workinghours.pcap_ISCX.csv"
    if full.exists():
        df = pd.read_csv(full, low_memory=False)
        df.columns = df.columns.str.strip()
        keep = None
    else:
        df = pd.read_csv(_first_existing(d / "CICIDS2017_sample.csv"), low_memory=False)
        df.columns = df.columns.str.strip()
        keep = ["BENIGN"] + list(attack_labels or ["DoS"])
    labels = df.pop("Label").astype(str).str.strip()
    if keep is not None:
        mask = labels.isin(keep).to_numpy()
        df, labels = df.loc[mask].reset_index(drop=True), labels[mask].reset_index(drop=True)
    y = (labels.str.upper() != "BENIGN").astype(np.int64).to_numpy()
    df = df.apply(pd.to_numeric, errors="coerce")
    Xtr, Xte, ytr, yte = train_test_split(df, y, test_size=cic_test_fraction, stratify=y, random_state=seed)
    return Dataset("cicids2017", Xtr.reset_index(drop=True), ytr, Xte.reset_index(drop=True), yte, [])


# ---------------------------------------------------------------------------
# Generic CSV datasets: <root>/<name>.csv (or .xlsx), e.g. datasets/UNSW-NB15.csv
# ---------------------------------------------------------------------------
LABEL_CANDIDATES = ["label", "Label", "LABEL", "Attack_label", "attack_label", "labels", "Labels",
                    "class", "Class", "outcome", "Outcome", "target", "Target", "is_attack",
                    "attack", "Attack", "Attack_type", "attack_type", "Attack_label", "type", "Type",
                    "category", "Category", "Cat"]
NORMAL_VALUES = {"normal", "benign", "0", "0.0", "false", "legitimate", "normal traffic", "no",
                 "background", "clean"}
# Columns that are identifiers, timestamps or other copies of the label: always removed.
ID_PATTERNS = ["^unnamed", "^flow[ _]?id$", "^src_?ip$", "^dst_?ip$", "^source ip$", "^destination ip$",
               "^src ip$", "^dst ip$", "^ip_src$", "^ip_dst$", "^timestamp$", "^stime$", "^ltime$", "^ts$",
               "^id$", "^no\\.?$", "^index$", "^frame\\.time", "^ip\\.src_host$", "^ip\\.dst_host$",
               "^ip\\.src$", "^ip\\.dst$", "^time$", "^date$"]
LEAKY_LABELS = ["attack_cat", "attack_type", "attack_label", "type", "category", "subcategory",
                "sub_category", "class", "label", "labels", "outcome", "target", "is_attack", "attack",
                "cat", "difficulty", "difficulty_level", "level"]
# What is known about the public versions of these datasets; anything missing is auto-detected.
GENERIC_HINTS: dict[str, dict] = {
    "unsw-nb15": {"label": "label"},                       # 0 normal / 1 attack (attack_cat dropped)
    "ton_iot_network": {"label": "label"},                 # 0 / 1 (type dropped)
    "ton_iot": {"label": "label"},
    "cic-ids2017": {"label": "Label"},                     # BENIGN vs every attack
    "ml-edgeiiot": {"label": "Attack_label"},              # Edge-IIoTset: 0 / 1 (Attack_type dropped)
    "rt-iot2022": {"label": "Attack_type",                 # normal device traffic profiles
                   "normal": ["MQTT_Publish", "Thing_Speak", "Wipro_bulb", "Amazon-Alexa",
                              "Amazon_Alexa", "Normal"]},
}


def _find_file(root: Path, name: str) -> Path:
    for ext in (".csv", ".CSV", ".xlsx", ".xls", ".parquet", ""):
        p = root / f"{name}{ext}"
        if p.is_file():
            return p
    key = name.lower().replace("-", "").replace("_", "")
    for p in sorted(root.glob("*")):
        if p.is_file() and key in p.stem.lower().replace("-", "").replace("_", ""):
            return p
    raise FileNotFoundError(f"No file for dataset '{name}' in {root.resolve()} "
                            f"(expected {name}.csv). Set data.root or --data.")


def _read_any(path: Path) -> pd.DataFrame:
    suf = path.suffix.lower()
    if suf in (".xlsx", ".xls"):
        return pd.read_excel(path)
    if suf == ".parquet":
        return pd.read_parquet(path)
    return pd.read_csv(path, low_memory=False, sep=None, engine="python", encoding="utf-8-sig") \
        if suf not in (".csv",) else pd.read_csv(path, low_memory=False, encoding="utf-8-sig")


def _to_binary(labels: pd.Series, normal: list[str] | None) -> tuple[np.ndarray, list[str]]:
    num = pd.to_numeric(labels, errors="coerce")
    if normal is None and num.notna().all() and set(num.unique()) <= {0, 1}:
        return (num != 0).astype(np.int64).to_numpy(), ["0"]
    text = labels.astype(str).str.strip()
    if normal is not None:
        norm = {str(v).strip().lower() for v in normal}
    else:
        norm = {v for v in text.str.lower().unique() if v in NORMAL_VALUES}
        if not norm:
            raise ValueError(
                f"Could not tell which label values mean 'normal' among {sorted(text.unique())[:20]}. "
                "Set them, e.g. --set \"data.normal_labels=[Normal]\"")
    y = (~text.str.lower().isin(norm)).astype(np.int64).to_numpy()
    return y, sorted(norm)


def load_generic_csv(root: Path, name: str, test_fraction: float = 0.2, label_column: str | None = None,
                     normal_labels: list[str] | None = None, drop_columns: list[str] | None = None,
                     max_categories: int = 256, seed: int = 42, verbose: bool = True,
                     **_: object) -> Dataset:
    """Load any tabular IDS dataset with one label column, binarised to normal (0) vs attack (1)."""


    path = _find_file(root, name)
    df = _read_any(path)
    df.columns = [str(c).strip() for c in df.columns]
    if df.shape[1] in (42, 43) and {"tcp", "udp", "icmp"} & set(map(str, df.columns)):
        # KDD99 / NSL-KDD file without a header row (e.g. KDDTrain+.txt saved as .csv)
        names = KDD_COLUMNS + ["label"] + (["difficulty"] if df.shape[1] == 43 else [])
        df = pd.read_csv(path, header=None, names=names, low_memory=False)
        df["label"] = df["label"].astype(str).str.strip().str.rstrip(".")
    hint = GENERIC_HINTS.get(name.lower(), {})
    lower = {c.lower(): c for c in df.columns}

    label = label_column or hint.get("label")
    if label is not None and label not in df.columns:
        label = lower.get(label.lower())
    if label is None:   # auto: first candidate present; prefer a binary 0/1 column
        present = [c for c in LABEL_CANDIDATES if c in df.columns]
        binary = [c for c in present if set(pd.to_numeric(df[c], errors="coerce").dropna().unique()) <= {0, 1}
                  and df[c].notna().all()]
        label = (binary or present or [df.columns[-1]])[0]
    y, normal = _to_binary(df[label], normal_labels or hint.get("normal"))

    drop = {label} | set(drop_columns or [])
    for c in df.columns:
        cl = c.lower()
        if cl in LEAKY_LABELS or any(re.search(p, cl) for p in ID_PATTERNS):
            drop.add(c)
    X = df.drop(columns=[c for c in df.columns if c in drop])
    categorical, too_many = [], []
    for c in X.columns:
        if not pd.api.types.is_numeric_dtype(X[c]):
            num = pd.to_numeric(X[c], errors="coerce")
            if num.notna().mean() > 0.99:          # numbers stored as text
                X[c] = num
            elif X[c].nunique() <= max_categories:
                categorical.append(c)
            else:
                too_many.append(c)
    X = X.drop(columns=too_many)
    X = X.loc[:, X.nunique(dropna=False) > 1]      # constant columns carry nothing
    categorical = [c for c in categorical if c in X.columns]
    if verbose:
        print(f"[{name}] file={path.name} rows={len(df):,} label='{label}' normal={normal} "
              f"features={X.shape[1]} categorical={categorical}")
        removed = sorted(drop - {label}) + too_many
        if removed:
            print(f"[{name}] removed id/leaky/high-cardinality columns: {removed}")
    if len(np.unique(y)) < 2:
        raise ValueError(f"[{name}] only one class after binarisation; check data.label_column / normal_labels")
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=test_fraction, stratify=y, random_state=seed)
    return Dataset(name, Xtr.reset_index(drop=True), ytr, Xte.reset_index(drop=True), yte, categorical)


DATASETS: dict[str, Callable[..., Dataset]] = {
    "nsl_kdd": load_nsl_kdd,
    "kdd99": load_kdd99,
    "cicids2017": load_cicids2017,
}


def load_dataset(name: str, root: str | Path = "datasets", **kwargs: object) -> Dataset:
    """Paper benchmarks by name (nsl_kdd, kdd99, cicids2017); anything else is <root>/<name>.csv."""
    if name in DATASETS:
        return DATASETS[name](Path(root), **kwargs)
    return load_generic_csv(Path(root), name, **kwargs)


def dataset_kwargs(cfg: "ExperimentConfig") -> dict:
    d = cfg.data
    return {"test_fraction": d.test_fraction, "label_column": d.label_column,
            "normal_labels": d.normal_labels, "drop_columns": d.drop_columns,
            "max_categories": d.max_categories, "attack_labels": d.cic_attack_labels,
            "cic_test_fraction": d.cic_test_fraction, "seed": cfg.seed}
