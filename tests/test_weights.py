"""Revision 4, package 1: declared deployment weights. Language shares pi_l, the tasks of a language weighted
equally, items uniform within a language-task cell: w_i = pi_l / (T_l * N_{l,t}) (T_l = tasks in language l).
Traffic sampling, per-language sampling (G4) and the truth labels must all use these weights."""
import numpy as np
import pandas as pd
import pytest

from replaygate.analysis.world import World
from replaygate.bank.store import Bank

TRAFFIC = {"en": 0.8, "hi": 0.2}


def _bank(n_ar_hi=10, n_lk=40, runs=8, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    for l, n_ar in (("en", n_lk), ("hi", n_ar_hi)):        # en balanced, hi unbalanced like the excluded templates
        rows += [{"item_id": f"a{k}-{l}", "case_id": f"a{k}", "task": "arithmetic", "invariant": "x", "language": l,
                  "paraphrase": 0, "answer_type": "int", "validated": None} for k in range(n_ar)]
        rows += [{"item_id": f"l{k}-{l}", "case_id": f"l{k}", "task": "lookup", "invariant": "y", "language": l,
                  "paraphrase": 0, "answer_type": "int", "validated": None} for k in range(n_lk)]
    items = pd.DataFrame(rows)
    p_base = np.where(items.task == "lookup", 0.5, 0.1)
    p_cand = p_base + np.where(items.task == "lookup", 0.2, 0.0)          # candidate worse on lookup only
    f = np.stack([rng.random((len(items), runs)) < p_base[:, None], rng.random((len(items), runs)) < p_cand[:, None]]).astype(np.uint8)
    return Bank(items=items, configs=[{"name": "b"}, {"name": "c"}], groups=[{"name": "g", "baseline": "b", "candidates": ["c"]}],
                fails={"t": f}, parsed={"t": np.ones_like(f)}, temperatures={"t": 0.7})


def test_tasks_carry_equal_mass_within_each_language():
    w = World(_bank(), "t", TRAFFIC, pool_fractions=(0.25, 0.375, 0.375))
    for l in ("en", "hi"):
        idx = w.lang_items[l]
        mass = pd.Series(w.lang_w[l]).groupby(w.task_of[idx]).sum()
        assert mass.to_dict() == pytest.approx({"arithmetic": 0.5, "lookup": 0.5})
        assert w.w[idx].sum() == pytest.approx(TRAFFIC[l])
    hi_ar = w.lang_items["hi"][w.task_of[w.lang_items["hi"]] == "arithmetic"]
    assert w.w[hi_ar] == pytest.approx(0.2 / (2 * 10))                    # pi / (2 N_{l,t})


def test_truth_label_uses_declared_weights():
    w = World(_bank(), "t", TRAFFIC, pool_fractions=(0.25, 0.375, 0.375))
    d = w.p_truth(1) - w.p_truth(0)
    for l in ("en", "hi"):
        idx = w.lang_items[l]
        t = w.task_of[idx]
        expect = 0.5 * d[idx][t == "arithmetic"].mean() + 0.5 * d[idx][t == "lookup"].mean()
        assert w.d_lang(1, 0)[l] == pytest.approx(expect)


def test_sampling_follows_declared_weights():
    w = World(_bank(), "t", TRAFFIC, pool_fractions=(0.25, 0.375, 0.375))
    rng = np.random.default_rng(1)
    s = w.sample_items(200_000, rng)
    hi = s[w.lang_of[s] == w.langs.index("hi")]
    assert len(hi) / len(s) == pytest.approx(0.2, abs=0.005)
    assert (w.task_of[hi] == "arithmetic").mean() == pytest.approx(0.5, abs=0.01)   # not 10/50
    s_hi = w.sample_items(100_000, rng, language="hi")
    assert (w.task_of[s_hi] == "arithmetic").mean() == pytest.approx(0.5, abs=0.01)


def test_single_task_language_unchanged():
    b = _bank()
    keep = (b.items.task == "lookup").to_numpy()
    w = World(b, "t", TRAFFIC, item_mask=keep, pool_fractions=(0.25, 0.375, 0.375))
    for l in ("en", "hi"):
        assert w.lang_w[l] == pytest.approx(np.full(len(w.lang_items[l]), 1 / len(w.lang_items[l])))
