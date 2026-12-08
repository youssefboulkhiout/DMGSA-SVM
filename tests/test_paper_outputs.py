"""The tables of the confirmatory, ablation and sensitivity studies, rebuilt from the raw runs in
results/, must be identical to the stored ones in results/paper/ (the versions used in the paper)."""
from pathlib import Path

import pandas as pd
import pytest

from dmgsa_svm.analysis import build_paper_outputs

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"

pytestmark = pytest.mark.skipif(not (RESULTS / "screening").is_dir(), reason="results/ not present")


@pytest.fixture(scope="module")
def outputs(tmp_path_factory):
    out = tmp_path_factory.mktemp("paper")
    build_paper_outputs(RESULTS, out)
    return out


@pytest.mark.parametrize("name", ["tenruns", "wilcoxon10", "friedman10", "kernels10", "ablation", "ablation_ds",
                                  "sensitivity"])
def test_latex_tables_identical(outputs, name):
    assert (outputs / "tables" / f"{name}.tex").read_text() == (RESULTS / "paper" / "tables" / f"{name}.tex").read_text()


@pytest.mark.parametrize("name", ["runlevel_main", "wilcoxon_tenruns", "ablation_summary", "runlevel_ablation",
                                  "runlevel_sensitivity"])
def test_summary_csv_identical(outputs, name):
    a = pd.read_csv(outputs / "summary" / f"{name}.csv")
    b = pd.read_csv(RESULTS / "paper" / "summary" / f"{name}.csv")
    pd.testing.assert_frame_equal(a, b)


def test_screening_overall_ranking(outputs):
    ov = pd.read_csv(outputs / "tables" / "overall.csv", index_col="method")
    assert list(ov.index[:3]) == ["DMGSA", "PcGSA", "GWO"]
    assert ov.loc["DMGSA", "Overall"] == pytest.approx(4.35) and ov.loc["PcGSA", "Overall"] == pytest.approx(4.42)


def test_screening_wilcoxon_vs_pcgsa(outputs):
    w = pd.read_csv(outputs / "tables" / "wilcoxon.csv")
    r = w[(w.measure == "cv_accuracy") & (w.vs == "PcGSA")].iloc[0]
    assert (r.wins, r.losses) == (14, 0) and round(r.p_holm, 3) == 0.008
