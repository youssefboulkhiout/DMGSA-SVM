"""Intrusion-detection metrics (attack = positive class), plus ROC-AUC."""
from __future__ import annotations

import numpy as np
from sklearn.metrics import confusion_matrix, roc_auc_score


def ids_metrics(y_true: np.ndarray, y_pred: np.ndarray, scores: np.ndarray | None = None) -> dict[str, float]:
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    div = lambda a, b: float(a) / b if b else 0.0  # noqa: E731
    out = {
        "accuracy": div(tp + tn, tp + tn + fp + fn),
        "dr": div(tp, tp + fn),                          # detection rate (recall)
        "fpr": div(fp, tn + fp),
        "fnr": div(fn, tp + fn),
        "precision": div(tp, tp + fp),
        "f1": div(2 * tp, 2 * tp + fn + fp),
        "tp": int(tp), "tn": int(tn), "fp": int(fp), "fn": int(fn),
    }
    if scores is not None and len(np.unique(y_true)) == 2:
        out["auc"] = float(roc_auc_score(y_true, scores))
    return out


PERCENT_KEYS = ("accuracy", "dr", "fpr", "fnr", "precision", "f1", "auc")
