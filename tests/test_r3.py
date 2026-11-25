"""Revision 3 analysis helpers (phase10/r3lib.py): curated incidents, the gate-pool swap for fresh outcomes, the item
split and the matched-budget run. Synthetic banks: tests only."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "phase10"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r3lib  # noqa: E402
from test_revision import _bank, _world  # noqa: E402

from replaygate.analysis.experiments import AnalysisConfig  # noqa: E402
from replaygate.analysis.world import Pools, World  # noqa: E402


def test_curated_incidents_one_per_case_capped_and_passing():
    w = _world(delta_sw=0.2)
    rng = np.random.default_rng(0)
    inc = r3lib.curated_fixed_incidents(w, 0, 1, 4000, rng, cap=3)
    assert len(inc) > 0
    assert len(set(w.case_of[inc])) == len(inc)                      # one rendering per case
    for l in range(len(w.langs)):                                      # cap per (task, invariant, language)
        assert (w.lang_of[inc] == l).sum() <= 3


def test_curated_requires_reproduced_failure():
    w = _world()
    w.f[1][:, w.pools.select[0]] = 1        # source fails every item in select run 0 ...
    w.f[1][:, w.pools.select[1]] = 0        # ... and passes every item in select run 1: nothing reproduces
    assert len(r3lib.curated_fixed_incidents(w, 0, 1, 2000, np.random.default_rng(1))) == 0


def test_gate_swap_keeps_truth_and_select():
    w = _world(delta_all=0.05)
    d0, sel, truth = w.d_pop(1, 0), w.pools.select.copy(), w.pools.truth.copy()
    n = w.f.shape[2]
    w.f = np.concatenate([w.f, w.f[:, :, w.pools.gate]], axis=2)
    r3lib.with_gate_runs(w, np.arange(n, n + len(w.pools.gate)))
    assert w.d_pop(1, 0) == d0 and (w.pools.select == sel).all() and (w.pools.truth == truth).all()
    with pytest.raises(AssertionError):          # a gate pool overlapping the truth pool is refused
        r3lib.with_gate_runs(w, truth[:1])


def test_split_mask_keeps_cases_together_and_halves():
    w = _world()
    m = r3lib.split_mask(w, seed=3)
    for c in np.unique(w.case_of):
        assert len(set(m[w.case_of == c])) == 1
    assert abs(m.mean() - 0.5) < 0.05


def test_budget_matched_costs():
    w = _world(delta_sw=0.3)
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
    cfg.n_aa, cfg.n_real = 4, 3
    df = r3lib.run_budget_matched(w, w.bank.groups[0], cfg, np.random.default_rng(0), ladder=(300,))
    x = df[df.gate == "abl_n300_lang"]
    assert (x.cost == 600).all()
    y = df[df.gate.isin(["abl_n300_lang+rec", "abl_n300_full"])]
    assert (y.cost == 600 + 2 * y.suite_size).all()
    assert (df[df.gate == "G3_a05_n2050"].cost == 4100).all()
