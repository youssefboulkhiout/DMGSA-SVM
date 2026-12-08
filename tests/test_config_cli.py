from pathlib import Path

import pytest

from dmgsa_svm.cli import argv_from_settings, build_parser
from dmgsa_svm.config import PAPER_DATASETS, load_config

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("yaml_name,preset", [("quick", "quick"), ("full", "paper")])
def test_yaml_configs_match_presets(yaml_name, preset):
    assert load_config(ROOT / "configs" / f"{yaml_name}.yaml").to_dict() == load_config(preset=preset).to_dict()


def test_medium_yaml_is_the_paper_setting():
    cfg = load_config(ROOT / "configs" / "medium.yaml")
    assert (cfg.optim.pop_size, cfg.optim.max_iter, cfg.data.n_train, cfg.data.n_test) == (30, 100, 6000, 5000)
    assert cfg.optim.mgsa_transfer == "tanh" and cfg.optim.w_acc == 0.95


def test_dotted_overrides():
    cfg = load_config(preset="medium", overrides={"optim.mgsa_c_mem": 0, "n_runs": 5})
    assert cfg.optim.mgsa_c_mem == 0 and cfg.n_runs == 5
    with pytest.raises(KeyError):
        load_config(overrides={"optim.no_such_key": 1})


def test_default_datasets():
    assert load_config().datasets == list(PAPER_DATASETS)


def test_spyder_settings_to_argv(tmp_path):
    (tmp_path / "data" / "nsl_kdd").mkdir(parents=True)
    (tmp_path / "data" / "RT-IoT2022.csv").write_text("a,label\n1,0\n")
    argv = argv_from_settings({"command": "run", "datasets_folder": "data", "preset": "quick",
                               "methods": ["DMGSA"], "extra": {"optim.max_iter": 5}}, tmp_path)
    args = build_parser().parse_args(argv)
    assert args.datasets == ["nsl_kdd", "RT-IoT2022"] and args.methods == ["DMGSA"]
    assert "optim.max_iter=5" in args.set and args.preset == "quick"
    assert argv_from_settings({"command": "paper"}, tmp_path)[0] == "paper"
