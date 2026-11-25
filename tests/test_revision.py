"""Revision Phase A (R1-R3): matched-baseline gates, margin variant, sign-flip test, spending schedules.
Synthetic banks: tests only."""
import numpy as np
import pandas as pd
import pytest

from replaygate.analysis.world import World
from replaygate.bank.store import Bank

FR = (0.25, 0.375, 0.375)
TRAFFIC = {"en": 0.8, "es": 0.1, "sw": 0.1}


def _bank(delta_sw=0.0, delta_all=0.0, n=200, runs=8, seed=0):
    """2 configs; candidate worse by delta_all everywhere and by delta_sw more on Swahili."""
    rng = np.random.default_rng(seed)
    langs = ("en", "es", "sw")
    items = pd.DataFrame([{"item_id": f"i{k}-{l}", "case_id": f"c{k}", "task": "arithmetic", "invariant": "x",
                           "language": l, "paraphrase": 0, "answer_type": "int", "validated": None}
                          for k in range(n) for l in langs])
    p0 = np.full(len(items), 0.2)
    p1 = p0 + delta_all + np.where(items["language"] == "sw", delta_sw, 0.0)
    f = np.stack([rng.random((len(items), runs)) < p0[:, None],
                  rng.random((len(items), runs)) < np.clip(p1, 0, 1)[:, None]]).astype(np.uint8)
    return Bank(items=items, configs=[{"name": "b", "family": "q"}, {"name": "c", "family": "q"}],
                groups=[{"name": "g", "baseline": "b", "candidates": ["c"]}],
                fails={"t": f}, parsed={"t": np.ones_like(f)}, temperatures={"t": 0.7})


def _world(**kw):
    return World(_bank(**kw), "t", TRAFFIC, pool_fractions=FR)


# ----------------------------------------------------------------------------- spending schedules
def test_schedules_sum_to_at_most_alpha():
    from replaygate.analysis.revision import schedule_alpha
    for s in ("kk1", "basel", "fixed20"):
        tot = sum(schedule_alpha(0.05, k, s) for k in range(1, 21))
        assert tot <= 0.05 + 1e-12, (s, tot)
    assert schedule_alpha(0.05, 1, "kk1") == pytest.approx(0.025)
    assert schedule_alpha(0.05, 1, "basel") == pytest.approx(6 * 0.05 / np.pi ** 2)
    assert schedule_alpha(0.05, 7, "fixed20") == pytest.approx(0.0025)
    assert schedule_alpha(0.05, 21, "fixed20") == 0.0          # horizon exhausted
    with pytest.raises(ValueError):
        schedule_alpha(0.05, 1, "other")


# ----------------------------------------------------------------------------- R1 gates
def test_g4_prop_allocates_by_traffic():
    from replaygate.analysis.gates import allocation
    from replaygate.analysis.revision import g4_prop
    w = _world()
    g = g4_prop(0.05, 2000, 0.1, 0.3)
    assert g.name == "G4_prop" and g.min_share == 0.0
    q = allocation(w, g.min_share)
    assert q == pytest.approx(w.traffic)                       # q = pi, so importance weights are 1


def test_g3l_corrected_level_and_traffic_sampling():
    from replaygate.analysis.revision import G3LCorrected
    w = _world()
    g = G3LCorrected(0.05, 2000)
    assert g.level(w, k=1) == pytest.approx(0.025 / 3)          # release spending, Bonferroni over languages
    rng = np.random.default_rng(0)
    blocks = [g.decide(w, rng, 0, 0, None, k=1).block for _ in range(200)]
    assert np.mean(blocks) <= 0.05                              # A/A: no more than alpha
    strong = _world(delta_sw=0.5)
    hits = [G3LCorrected(0.05, 2000).decide(strong, rng, 0, 1, None, k=1) for _ in range(20)]
    assert np.mean([h.block for h in hits]) > 0.5               # big Swahili regression is found
    assert all(h.cost == 4000 for h in hits)


def test_margin_variant_needs_more_than_the_margin():
    from replaygate.analysis.revision import G4Margin
    rng = np.random.default_rng(1)
    g = G4Margin(0.05, 2000, 0.15, 0.1, 0.3, eps=0.01, eps_lang=0.02)
    small = _world(delta_all=0.005)                             # worse, but below the 1-point margin
    assert np.mean([g.decide(small, rng, 0, 1, None).block for _ in range(40)]) < 0.1
    big = _world(delta_all=0.08)
    assert np.mean([g.decide(big, rng, 0, 1, None).block for _ in range(20)]) > 0.8


# ----------------------------------------------------------------------------- R2 sign-flip test
def test_signflip_pvalue():
    from replaygate.analysis.revision import signflip_pvalue
    rng = np.random.default_rng(2)
    null = [signflip_pvalue(rng.choice([-1.0, 0.0, 1.0], size=300, p=[0.1, 0.8, 0.1]), 499, rng) for _ in range(200)]
    assert 0.02 <= np.mean(np.array(null) <= 0.05) <= 0.10      # roughly uniform under a symmetric null
    shifted = rng.choice([-1.0, 0.0, 1.0], size=300, p=[0.05, 0.75, 0.2])
    assert signflip_pvalue(shifted, 499, rng) < 0.01
    assert signflip_pvalue(np.zeros(50), 99, rng) == 1.0        # no non-zero differences: never rejects


def test_population_component_pvalues():
    from replaygate.analysis.revision import population_component
    w = _world()
    rng = np.random.default_rng(3)
    out = population_component(w, rng, 0, 0, n=2000, min_share=0.15, b=199)
    assert set(out) >= {"p_z", "p_signflip", "est"} and 0 <= out["p_z"] <= 1 and 0 < out["p_signflip"] <= 1


# ----------------------------------------------------------------------------- experiment functions (smoke)
def _sim_bank():
    from replaygate.bank.sim import simulate_bank
    from replaygate.tasks import generate_items
    b = simulate_bank(generate_items(cases_per_task=12), runs=8, t0_runs=1, seed=0)
    for c in b.configs:
        c.update({"size": "large", "quant": "fp16", "prompt": "v1", "retrieval_k": None})
    return b


def _cfg():
    from replaygate.analysis.experiments import AnalysisConfig
    cfg = AnalysisConfig(pool_fractions=FR).quick()
    cfg.n_aa, cfg.n_real = 6, 2
    return cfg


def test_run_matched_rows():
    from replaygate.analysis.revision import run_matched
    b = _sim_bank()
    w = World(b, "t", pool_fractions=FR)
    df = run_matched(w, b.groups[0], _cfg(), np.random.default_rng(0))
    assert {"G2_fresh_replay", "G3_representative", "G3L_per_language", "G4_stratified", "G4_prop",
            "G3L_corrected", "G4_margin"} == set(df["gate"])
    assert set(df["kind"]) == {"aa", "real"} and (df.loc[df["gate"] == "G2_fresh_replay", "policy"] == "replay_fixed").all()


def test_run_seqpower_and_rtm_sim():
    from replaygate.analysis.revision import run_rtm_sim, run_seqpower
    b = _sim_bank()
    w = World(b, "t", pool_fractions=FR)
    out = run_seqpower(w, b.groups[0], _cfg(), np.random.default_rng(0), positions=(1, 5), n_rep=2, n_seq=3, seq_len=5)
    assert set(out["seqpower_positions"]["schedule"]) == {"kk1", "basel", "fixed20"}
    assert set(out["seqpower_positions"]["k"]) == {1, 5} and len(out["seqpower_fwer"]) == 9
    d = out["seqpower_delay"]
    assert ((d["detected_at"] == 0) | (d["detected_at"] >= d["start"])).all()
    r = run_rtm_sim(w, b.groups[0], _cfg(), np.random.default_rng(0), n_windows=3)
    assert set(r["policy"]) == {"replay", "replay_fixed"} and (r["suite_size"] <= 300).all()
    assert (r["rerun_fails"] <= r["suite_size"]).all()


# ----------------------------------------------------------------------------- Follow-up analyses
def test_ablation_levels_renormalise():
    from replaygate.analysis.revision import ablation_levels
    full = ablation_levels(0.025, ("pop", "lang", "rec"), n_lang=3)
    assert full == pytest.approx({"pop": 0.0075, "lang": 0.015 / 3, "rec": 0.0025})
    pl = ablation_levels(0.025, ("pop", "lang"), n_lang=3)
    assert pl["pop"] == pytest.approx(0.025 * 0.3 / 0.9) and pl["lang"] == pytest.approx(0.025 * 0.6 / 0.9 / 3)
    assert ablation_levels(0.025, ("rec",), n_lang=3) == pytest.approx({"rec": 0.025})
    for comps in (("pop",), ("lang",), ("pop", "lang"), ("lang", "rec"), ("pop", "lang", "rec")):
        lv = ablation_levels(0.025, comps, n_lang=3)
        assert sum(v * (3 if c == "lang" else 1) for c, v in lv.items()) == pytest.approx(0.025)


def test_component_decisions_are_or_of_components():
    from replaygate.analysis.revision import SUBSETS, component_pvalues, subset_decisions
    w = _world(delta_sw=0.3)
    rng = np.random.default_rng(5)
    pv = component_pvalues(w, rng, 0, 1, None, n=2000, min_share=0.15)
    assert set(pv) == {"pop", "lang", "rec"} and set(pv["lang"]) == set(w.langs) and pv["rec"] == 1.0
    dec = subset_decisions(pv, 0.025, n_lang=3)
    assert set(dec) == set(SUBSETS)
    assert dec["lang"]["block"] and dec["full"]["block"]                       # big Swahili regression
    assert dec["full"]["block"] == (dec["full"]["pop"] or dec["full"]["lang"] or dec["full"]["rec"])
    assert dec["rec"]["block"] is False                                       # no suite: recurrence never blocks


def test_detection_rules():
    from replaygate.analysis.revision import run_detection
    b = _sim_bank()
    w = World(b, "t", pool_fractions=FR)
    d = run_detection(w, b.groups[0], _cfg(), np.random.default_rng(0), n_seq=4, seq_len=5)
    assert {"best_case", "deployed"} == set(d["rule"])
    dep = d[d["rule"] == "deployed"]
    assert ((dep["detected_at"] == 0) | (dep["detected_at"] == dep["start"])).all()   # only at first appearance
    best = d[d["rule"] == "best_case"]
    assert ((best["detected_at"] == 0) | (best["detected_at"] >= best["start"])).all()


# ----------------------------------------------------------------------------- Phase 4: B2 fix release
def test_fix_replay_detects_improvement_and_per_language_changes():
    from replaygate.analysis.revision import run_fix_replay
    rng = np.random.default_rng(7)
    better = _world(delta_all=-0.15)                           # candidate fails 15 points less everywhere
    d = run_fix_replay(better, 0, 1, _cfg(), rng, n_suites=20)
    overall = d[d["scope"] == "all"]
    assert len(overall) == 20 and overall["improve_reject"].mean() > 0.8
    assert (overall["base_rate"] >= overall["cand_rate"]).mean() > 0.8
    assert set(d["scope"]) >= {"all", "lang:en", "lang:es", "lang:sw"}
    same = _world()
    s = run_fix_replay(same, 0, 0, _cfg(), rng, n_suites=40)
    assert s.loc[s["scope"] == "all", "improve_reject"].mean() <= 0.15      # A/A: no spurious improvement
    worse_sw = _world(delta_sw=0.4, delta_all=-0.1)
    w = run_fix_replay(worse_sw, 0, 1, _cfg(), rng, n_suites=20)
    assert w.loc[w["scope"] == "lang:sw", "worse_reject"].mean() > w.loc[w["scope"] == "lang:en", "worse_reject"].mean()
