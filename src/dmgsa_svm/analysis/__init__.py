"""Rebuild the paper's tables and figures from the raw results in ``results/``.

    dmgsa-svm paper --results results --out paper_outputs
"""
from __future__ import annotations

from pathlib import Path

from . import ablation, confirmatory, screening, sensitivity

PARTS = {"screening": screening.build, "tenruns": confirmatory.build,
         "ablation": ablation.build, "sensitivity": sensitivity.build}


def build_paper_outputs(results: Path, out: Path, parts: list[str] | None = None) -> list[Path]:
    """Write tables/, figures/ and summary/ under ``out``; returns the written files."""
    results, out = Path(results), Path(out)
    written: list[Path] = []
    for name in parts or list(PARTS):
        written += PARTS[name](results, out)
    return written


__all__ = ["build_paper_outputs", "PARTS"]
