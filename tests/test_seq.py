"""Revision 4, package 4: sequential gating of a proposal sequence (phase11/seqlib.py) on synthetic outcomes."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase11"))
import seqlib  # noqa: E402

LANGS = ["en", "es", "zh", "hi", "sw"]


def make(rates_hid, rates_dev=None, n=200, seed=0):
    """rates_*: per version, per language failure probability (dict or scalar)."""
    rng = np.random.default_rng(seed)
    lang = np.repeat(np.arange(5), n // 5)
    task = np.tile([0, 1], len(lang) // 2)
    def gen(rates, runs):
        out = []
        for r in rates:
            p = np.array([r.get(l, r.get("*", 0.1)) if isinstance(r, dict) else r for l in LANGS])[lang]
            out.append(rng.random((len(lang), runs)) < p[:, None])
        return np.array(out)
    rates_dev = rates_hid if rates_dev is None else rates_dev
    return seqlib.SeqData([f"V{i}" for i in range(len(rates_hid))], gen(rates_hid, 12), gen(rates_dev, 6),
                          lang, task, lang, task, LANGS)


def test_declared_weights_equal_task_mass():
    lang = np.array([0, 0, 0, 1, 1, 1, 1])
    task = np.array([0, 1, 1, 0, 1, 1, 1])
    w = seqlib.declared_weights(lang, task, ["en", "sw"])
    tot = 0.80 + 0.02
    assert np.isclose(w[0], 0.80 / 2 / tot) and np.isclose(w[1] + w[2], w[0])
    assert np.isclose(w[3], 0.02 / 2 / tot) and np.isclose(w[4:].sum(), w[3])


def test_unchanged_sequence_rarely_blocks_and_never_regresses():
    d = make([0.2], n=400)
    d = seqlib.SeqData([f"V{i}" for i in range(6)], np.repeat(d.hid, 6, 0), np.repeat(d.dev, 6, 0), d.hid_lang,
                       d.hid_task, d.dev_lang, d.dev_task, LANGS)     # six identical versions (A/A)
    steps = seqlib.simulate(d, n_rep=40)
    assert not steps.regression.any()
    # union bound: P(any block over the sequence) <= alpha for every valid policy (generous slack for 40 reps)
    anyblock = steps.groupby(["policy", "rep"]).block.any().groupby("policy").mean()
    assert (anyblock <= 0.15).all(), anyblock


def test_swahili_only_regression_blocked_by_language_tests_not_by_g3():
    hid = [{"*": 0.1}, {"*": 0.1, "sw": 0.6}]
    d = make(hid, n=1000, seed=1)
    steps = seqlib.simulate(d, n_rep=40, policies=["G3", "G3L-corr", "G4"])
    br = steps.groupby("policy").block.mean()
    assert steps.regression.all()
    assert br["G4"] > 0.8 and br["G3L-corr"] > 0.8 and br["G3"] < 0.5


def test_each_policy_keeps_its_own_shipped_version():
    hid = [{"*": 0.1}, {"*": 0.1, "sw": 0.7}, {"*": 0.1, "sw": 0.7}]
    d = make(hid, n=1000, seed=2)
    s = seqlib.simulate(d, n_rep=20, policies=["G4"])
    k2 = s[s.k == 2]
    blocked1 = s[s.k == 1].set_index("rep").block
    assert (k2.set_index("rep").shipped_before == np.where(blocked1, "V0", "V1")).all()
    # V2 vs V0 regresses in Swahili; V2 vs V1 does not
    assert (k2.set_index("rep").regression == blocked1).all()


def test_recurrence_calls_only_when_recurrence_runs():
    d = make([{"*": 0.1}, {"*": 0.1, "sw": 0.9}], n=1000, seed=3)
    s = seqlib.simulate(d, n_rep=10, policies=["G4", "lang+rec"])
    blocked_early = s[s.by_lang | s.by_pop]
    assert len(blocked_early) and (blocked_early.cost == 2 * seqlib.N_UNITS).all()
    ran = s[~(s.by_lang | s.by_pop)]
    assert (ran.cost == 2 * seqlib.N_UNITS + 2 * ran.suite_size).all()


def test_clustered_option_calibrates_independent_pool_aa():
    """The same model with independently drawn finite outcome pools (3 gate runs per item, 150 items, so items repeat
    within a decision): averaged over pool realisations, naive tests block far more often than clustered ones."""
    rng = np.random.default_rng(5)
    n = 150
    lang = np.repeat(np.arange(5), n // 5)
    task = np.tile([0, 1], len(lang) // 2)
    nb, cb, tot = 0, 0, 0
    for _ in range(30):
        p = rng.beta(0.6, 2.5, len(lang))
        hid = np.array([rng.random((len(lang), 12)) < p[:, None] for _ in range(2)])
        hid[1][:, 3:] = hid[0][:, 3:]          # identical truth runs: an exact A/A in truth
        dev = np.array([rng.random((len(lang), 6)) < p[:, None]] * 2)
        d = seqlib.SeqData(["V0", "V1"], hid, dev, lang, task, lang, task, LANGS)
        nb += seqlib.simulate(d, n_rep=10, policies=["G3"]).block.sum()
        d.clustered = True
        cb += seqlib.simulate(d, n_rep=10, policies=["G3"]).block.sum()
        tot += 10
    assert nb / tot > 0.15 and cb / tot < 0.06, (nb / tot, cb / tot)
