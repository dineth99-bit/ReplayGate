"""--pool-fractions select,gate,truth: configurable run pools (default unchanged)."""
import argparse

import numpy as np
import pytest

from replaygate.analysis import experiments
from replaygate.analysis.experiments import AnalysisConfig
from replaygate.analysis.world import make_pools


def test_default_is_unchanged():
    assert AnalysisConfig().pool_fractions == (0.25, 0.5, 0.25)


@pytest.mark.parametrize("n_runs,sizes", [(8, (2, 3, 3)), (16, (4, 6, 6)), (6, (2, 2, 2))])
def test_pools_follow_fractions_and_stay_disjoint(n_runs, sizes):
    p = make_pools(n_runs, (0.25, 0.375, 0.375))
    assert (len(p.select), len(p.gate), len(p.truth)) == sizes
    allr = np.concatenate([p.select, p.gate, p.truth])
    assert len(set(allr)) == len(allr) and set(allr) <= set(range(n_runs))


def test_run_all_uses_configured_fractions(monkeypatch):
    seen = []

    class Stop(Exception):
        pass

    def fake_world(bank, mode, traffic, item_mask=None, pool_fractions=None):
        seen.append(pool_fractions)
        raise Stop

    monkeypatch.setattr(experiments, "World", fake_world)
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
    with pytest.raises(Stop):
        experiments.run_all(type("B", (), {"modes": ["t"], "groups": []})(), cfg, [])
    assert seen == [(0.25, 0.375, 0.375)]


def _args(**kw):
    base = {k: None for k in ("alpha", "eps", "eps_lang", "suite_size", "rep_n", "n_aa", "n_real", "seq_n",
                              "seq_len", "min_share", "traffic", "policies", "pool_fractions")}
    base.update(seed=0, quick=False, **kw)
    return argparse.Namespace(**base)


def test_cli_parses_and_validates_pool_fractions():
    from replaygate.cli import _analysis_cfg
    assert _analysis_cfg(_args(pool_fractions="0.25,0.375,0.375")).pool_fractions == (0.25, 0.375, 0.375)
    assert _analysis_cfg(_args()).pool_fractions == (0.25, 0.5, 0.25)
    for bad in ("0.5,0.5", "0.5,0.5,0.5", "0,0.5,0.5"):
        with pytest.raises(ValueError):
            _analysis_cfg(_args(pool_fractions=bad))


def test_cli_accepts_flag():
    from replaygate.cli import main
    with pytest.raises(SystemExit) as e:
        main(["analyze", "--help"])
    assert e.value.code == 0
