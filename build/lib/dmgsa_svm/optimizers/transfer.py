"""Transfer functions that map continuous velocities to binary positions."""
from __future__ import annotations

import numpy as np


def sigmoid(v: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-np.clip(v, -50, 50)))


def v_tanh(v: np.ndarray) -> np.ndarray:
    return np.abs(np.tanh(v))


def v_arctan(v: np.ndarray) -> np.ndarray:
    return np.abs(2.0 / np.pi * np.arctan(np.pi / 2.0 * v))


def binarize(v: np.ndarray, x: np.ndarray, rng: np.random.Generator, kind: str = "sigmoid") -> np.ndarray:
    """S-shaped ('sigmoid'): bit = 1 with probability S(v).
    V-shaped ('tanh', 'arctan'): bit is flipped with probability V(v) (Rashedi's BGSA rule)."""
    r = rng.random(v.shape)
    if kind == "sigmoid":
        return (r < sigmoid(v)).astype(np.float64)
    fn = {"tanh": v_tanh, "arctan": v_arctan}[kind]
    flip = r < fn(v)
    return np.where(flip, 1.0 - x, x)
