"""Phase 6 analysis extras (items 1, 2, 4, 5). Simulated / synthetic banks: tests only."""
import numpy as np
import pandas as pd
import pytest

from replaygate.analysis import experiments
from replaygate.analysis.experiments import AnalysisConfig, run_language_transfer, run_skew
from replaygate.analysis.world import World
from replaygate.bank.sim import simulate_bank
from replaygate.bank.store import Bank
from replaygate.tasks import generate_items


ATTR = {"fp16": {}, "q8": {"quant": "Q8_0"}, "q4": {"quant": "Q4_K_M"}, "q4en": {"quant": "Q4_K_M-en"},
        "small": {"size": "small"}, "cot": {"prompt": "v2"}, "k2": {"retrieval_k": 2}}


@pytest.fixture(scope="module")
def bank():
    b = simulate_bank(generate_items(cases_per_task=20), runs=8, t0_runs=1, seed=0)
    for c in b.configs:                       # simulator configs carry no attributes: add them from the name
        c.update({"size": "large", "quant": "fp16", "prompt": "v1", "retrieval_k": None, **ATTR[c["name"].split("-", 1)[1]]})
    return b


def small_cfg(**kw):
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375), **kw).quick()
    cfg.lt_reps = cfg.skew_reps = 2
    cfg.n_real, cfg.n_aa = 3, 6
    return cfg


# ----------------------------------------------------------------------------- item 1
def test_transfer_suite_default_is_replay():
    assert AnalysisConfig().transfer_suite == "replay"


@pytest.mark.parametrize("fn", [run_language_transfer, run_skew])
def test_transfer_suite_fixed_uses_fixed_incidents(bank, fn, monkeypatch):
    world = World(bank, "t", pool_fractions=(0.25, 0.375, 0.375))
    seen = []
    real = experiments.FreshReplay.decide

    def spy(self, world, rng, b, c, suite, k=1):
        seen.append(suite.policy)
        return real(self, world, rng, b, c, suite, k)

    monkeypatch.setattr(experiments.FreshReplay, "decide", spy)
    for suite in ("replay", "replay_fixed"):
        seen.clear()
        df = fn(world, bank.groups[0], small_cfg(transfer_suite=suite), np.random.default_rng(0))
        assert not df.empty and set(df["suite"]) == {suite}
        native = {"replay": "replay", "replay_fixed": "replay_fixed"}[suite]
        assert native in seen
        if fn is run_skew:
            assert set(seen) == {native}          # G2 sees only that suite type


def test_fixed_transfer_writes_suffixed_files(bank, tmp_path):
    from replaygate.analysis.extras import fixed_transfer
    (tmp_path / "skew.csv").write_text("keep me")
    fixed_transfer(bank, small_cfg(), tmp_path)
    assert (tmp_path / "skew.csv").read_text() == "keep me"
    assert (tmp_path / "skew__replay_fixed.csv").exists()
    assert (tmp_path / "language_transfer__t_native__replay_fixed.csv").exists()
    assert (tmp_path / "language_transfer__t_cross_rendered__replay_fixed.csv").exists()


# ----------------------------------------------------------------------------- item 2
def test_language_specific_selection_and_wilson():
    from replaygate.analysis.extras import language_specific
    truth = pd.DataFrame([
        {"mode": "t", "group": "g", "pair": "a->b", "mechanism": "quantization", "d_pop": -0.05, "d_en": -0.06, "d_sw": 0.05},
        {"mode": "t", "group": "g", "pair": "a->c", "mechanism": "prompt", "d_pop": 0.04, "d_en": 0.03, "d_sw": 0.05},
        {"mode": "t", "group": "g", "pair": "a->d", "mechanism": "model_size", "d_pop": 0.005, "d_en": 0.01, "d_sw": 0.03},
        {"mode": "t", "group": "g", "pair": "a->e", "mechanism": "retriever", "d_pop": 0.0, "d_en": 0.0, "d_sw": 0.0},
    ])
    main = pd.DataFrame([{"mode": "t", "group": "g", "pair": p, "kind": "real", "gate": "G2", "policy": "replay",
                          "block": b} for p in ("a->b", "a->c", "a->d", "a->e") for b in (True, False, False, False)])
    out = language_specific(main, truth, eps=0.01, eps_lang=0.02, always=["a->e"])
    sel = out.drop_duplicates("pair").set_index("pair")
    assert set(sel.index) == {"a->b", "a->d", "a->e"}      # a->c: English worse and d_pop > eps
    assert sel.loc["a->b", "en_not_worse"] and sel.loc["a->b", "pop_not_worse"]
    assert sel.loc["a->d", "pop_not_worse"] and not sel.loc["a->d", "en_not_worse"]
    assert sel.loc["a->e", "requested"] and not sel.loc["a->e", "lang_regression"]   # included only on request
    r = out[out.pair == "a->b"].iloc[0]
    assert r["block_rate"] == pytest.approx(0.25) and r["n"] == 4 and r["ci_low"] < 0.25 < r["ci_high"]


# ----------------------------------------------------------------------------- item 4
def test_single_change_label():
    from replaygate.analysis.extras import single_change_label
    base = {"family": "q", "size": "8B", "quant": "BF16", "prompt": "v1", "retrieval_k": None}
    assert single_change_label(base, {**base, "quant": "Q4_K_M"}) == "quantization"
    assert single_change_label(base, {**base, "size": "4B"}) == "model_size"
    assert single_change_label(base, {**base, "prompt": "v2"}) == "prompt"
    assert single_change_label(base, {**base, "retrieval_k": 2}) == "retriever"
    assert single_change_label(base, {**base, "family": "g", "size": "12B"}) == "model_swap"
    assert single_change_label(base, {**base, "size": "4B", "quant": "Q4_K_M"}) == "composite"
    assert single_change_label(base, {**base, "family": "g", "size": "12B", "quant": "Q8_0"}) == "composite"
    assert single_change_label(base, dict(base)) == "no_difference"
    no_prompt = {k: v for k, v in base.items() if k not in ("prompt", "retrieval_k")}
    assert single_change_label(no_prompt, {**base, "quant": "Q8_0"}) == "quantization"   # defaults v1 / None


def test_ordered_pairs_dedup_across_groups(bank):
    from replaygate.analysis.extras import ordered_pairs
    pairs = ordered_pairs(bank)
    keys = [(p["base"], p["cand"]) for p in pairs]
    assert len(keys) == len(set(keys))
    for g in bank.groups:
        names = [g["baseline"], *g["candidates"]]
        for a in names:
            for b in names:
                if a != b:
                    assert (a, b) in keys


def test_config_bootstrap():
    from replaygate.analysis.extras import config_bootstrap
    per_pair = pd.DataFrame([{"group": "g", "base": a, "cand": b, "value": float(a == "x")}
                             for a in "xyz" for b in "xyz" if a != b])
    m, lo, hi = config_bootstrap(per_pair, {"g": ["x", "y", "z"]}, n_boot=500, rng=np.random.default_rng(0))
    assert m == pytest.approx(2 / 6)
    assert lo <= m <= hi and lo >= 0 and hi <= 1 and hi > lo
    m1, lo1, hi1 = config_bootstrap(per_pair.assign(value=0.5), {"g": ["x", "y", "z"]}, n_boot=200,
                                    rng=np.random.default_rng(0))
    assert (m1, lo1, hi1) == (0.5, 0.5, 0.5)


# ----------------------------------------------------------------------------- item 5
def _tiny_bank(diff_sw):
    """2 configs, 40 items (en, sw), 6 runs; cand is worse on sw by diff_sw in expectation."""
    rng = np.random.default_rng(1)
    items = pd.DataFrame([{"item_id": f"i{k}-{l}", "case_id": f"c{k}", "task": "arithmetic", "invariant": "x",
                           "language": l, "paraphrase": 0, "answer_type": "int", "validated": None}
                          for k in range(20) for l in ("en", "sw")])
    p_base = np.full(40, 0.2)
    p_cand = p_base + np.where(items.language == "sw", diff_sw, 0.0)
    f = np.stack([rng.random((40, 6)) < p_base[:, None], rng.random((40, 6)) < p_cand[:, None]]).astype(np.uint8)
    cfgs = [{"name": "b", "family": "q"}, {"name": "c", "family": "q", "mechanism": "quantization"}]
    return Bank(items=items, configs=cfgs, groups=[{"name": "g", "baseline": "b", "candidates": ["c"]}],
                fails={"t": f}, parsed={"t": np.ones_like(f)}, temperatures={"t": 0.7})


def test_truth_bootstrap_labels():
    from replaygate.analysis.extras import truth_uncertainty
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375), traffic={"en": 0.8, "sw": 0.2})
    big = truth_uncertainty(_tiny_bank(0.6), cfg, n_boot=300, seed=0)
    r = big[big.quantity == "d_sw"].iloc[0]
    assert r["label"] == "worse" and r["flip_share"] <= 0.1 and r["stable"] and r["ci_low"] > cfg.eps_lang
    small = truth_uncertainty(_tiny_bank(0.0), cfg, n_boot=300, seed=0)
    s = small[small.quantity == "d_sw"].iloc[0]
    assert s["ci_low"] < 0 < s["ci_high"]
    assert set(big.columns) >= {"mode", "group", "pair", "quantity", "estimate", "ci_low", "ci_high", "label",
                                "flip_share", "stable"}


def test_all_pairs_runs_every_ordered_pair(bank):
    from replaygate.analysis.extras import all_pairs, all_pairs_summary, ordered_pairs
    cfg = small_cfg()
    main, truth = all_pairs(bank, cfg)
    want = {f"{p['base']}->{p['cand']}" for p in ordered_pairs(bank)}
    for mode in bank.modes:
        assert set(main[main["mode"] == mode]["pair"]) == want
        assert set(truth[truth["mode"] == mode]["pair"]) == want
    assert (main["kind"] == "real").all()                        # no A/A replicates in this variant
    labels = dict(zip(truth["pair"], truth["mechanism"]))
    assert "composite" in labels.values() and "quantization" in labels.values()
    s = all_pairs_summary(main, truth, bank, cfg, n_boot=50)
    assert {"all", "single_change", "composite"} <= set(s["subset"])
    assert {"power", "disagreement_population", "language_blind_miss"} <= set(s["metric"])
    assert (s["ci_low"].dropna() <= s["rate"][s["ci_low"].notna()] + 1e-12).all()


def test_stable_label_tables_drop_unstable_pairs():
    from replaygate.analysis.extras import stable_label_tables
    truth = pd.DataFrame([
        {"mode": "t", "group": "g", "pair": "a->b", "mechanism": "q", "d_pop": 0.05, "d_en": 0.05, "d_sw": 0.05},
        {"mode": "t", "group": "g", "pair": "a->c", "mechanism": "p", "d_pop": 0.05, "d_en": 0.05, "d_sw": 0.05}])
    main = pd.DataFrame([{"mode": "t", "group": "g", "pair": p, "mechanism": m, "kind": "real", "gate": "G2",
                          "policy": "replay", "block": False} for p, m in (("a->b", "q"), ("a->c", "p"))
                         for _ in range(4)])
    tu = pd.DataFrame([{"mode": "t", "group": "g", "pair": p, "quantity": q, "stable": not (p == "a->c" and q == "d_sw")}
                       for p in ("a->b", "a->c") for q in ("d_pop", "d_en", "d_sw")])
    dis, lb = stable_label_tables(main, truth, tu, eps=0.01, eps_lang=0.02)
    pop = dis[dis["truth_label"] == "population"].iloc[0]
    anyl = dis[dis["truth_label"] == "any_language"].iloc[0]
    assert pop["n_pairs"] == 2 and anyl["n_pairs"] == 1
    assert lb[lb["language"] == "sw"].iloc[0]["n_pairs"] == 1 and lb[lb["language"] == "en"].iloc[0]["n_pairs"] == 2


def test_cli_analyze_extras(bank, tmp_path):
    from replaygate.cli import main
    bank.save(tmp_path / "bank.npz")
    common = ["--quick", "--pool-fractions", "0.25,0.375,0.375", "--n-aa", "6", "--n-real", "3"]
    main(["analyze", "--bank", str(tmp_path / "bank.npz"), "--out", str(tmp_path / "res"), "--experiments", "main",
          *common])
    main(["analyze-extras", "--bank", str(tmp_path / "bank.npz"), "--out", str(tmp_path / "res"), "--n-boot", "30",
          "--what", "fixed_transfer,language_specific,truth,all_pairs,cross_lingual", *common])
    for f in ("skew__replay_fixed.csv", "language_specific_regressions.csv", "truth_uncertainty.csv",
              "cross_lingual_correlation.csv", "cross_lingual_correlation__summary.csv",
              "raw/cross_lingual_correlation__draws.csv",
              "disagreement__stable_labels.csv", "language_blind_miss__stable_labels.csv",
              "all_pairs__comparison.csv", "all_pairs__truth.csv"):
        assert (tmp_path / "res" / f).exists(), f
    comp = pd.read_csv(tmp_path / "res" / "all_pairs__comparison.csv")
    assert {"baseline_only", "all_pairs"} <= set(comp["variant"])


# ----------------------------------------------------------------------------- Phase 7 items 2 and 3
def test_truth_runs_only_bootstrap():
    from replaygate.analysis.extras import truth_uncertainty
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375), traffic={"en": 0.8, "sw": 0.2})
    runs = truth_uncertainty(_tiny_bank(0.0), cfg, n_boot=200, seed=0, resample="runs")
    both = truth_uncertainty(_tiny_bank(0.0), cfg, n_boot=200, seed=0, resample="items_runs")
    assert set(runs["resample"]) == {"runs"} and set(both["resample"]) == {"items_runs"}
    pd.testing.assert_series_equal(runs["estimate"], both["estimate"])     # same point estimates
    w_runs = (runs["ci_high"] - runs["ci_low"]).to_numpy()
    w_both = (both["ci_high"] - both["ci_low"]).to_numpy()
    assert (w_runs <= w_both + 1e-12).mean() >= 0.75                      # items add variation
    with pytest.raises(ValueError):
        truth_uncertainty(_tiny_bank(0.0), cfg, n_boot=10, resample="cases")


def test_truth_runs_only_with_one_truth_run_is_degenerate():
    from replaygate.analysis.extras import truth_uncertainty
    b = _tiny_bank(0.3)
    b.fails["t"] = b.fails["t"][:, :, :1]                 # one run: pools coincide, nothing to resample
    b.parsed["t"] = b.parsed["t"][:, :, :1]
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375), traffic={"en": 0.8, "sw": 0.2})
    t = truth_uncertainty(b, cfg, n_boot=50, seed=0, resample="runs")
    assert np.allclose(t["ci_low"], t["estimate"]) and np.allclose(t["ci_high"], t["estimate"])
    assert (t["flip_share"] == 0).all()


def test_cross_rendered_fixed_keeps_only_verified_renderings(bank):
    from replaygate.analysis.suites import build_suite, cross_rendered_into, fixed_incidents
    world = World(bank, "t", pool_fractions=(0.25, 0.375, 0.375))
    base = bank.cidx(bank.groups[0]["baseline"])
    rng = np.random.default_rng(0)
    inc = fixed_incidents(world, base, bank.cidx(bank.groups[0]["candidates"][3]), 3000, rng)
    seen = []
    real = world.draw

    def spy(c, items, rng, pool="gate"):
        out = real(c, items, rng, pool)
        if pool == "select":
            seen.append((items.copy(), out.copy()))
        return out

    world.draw = spy
    s = cross_rendered_into(world, base, inc, "sw", 50, np.random.default_rng(1), verify=True)
    assert s.policy == "cross_rendered_fixed" and not s.stale.any()
    passed = set(np.concatenate([i[~o] for i, o in seen]))
    assert set(s.items) <= passed                                          # every kept rendering passed verification
    assert (world.lang_of[s.items] == world.langs.index("sw")).all()
    full = build_suite("cross_rendered_fixed", world, base, inc, 60, np.random.default_rng(2))
    assert full.policy == "cross_rendered_fixed" and not full.stale.any() and len(full.items) > 0


def test_skew_on_cross_rendered_fixed(bank, monkeypatch):
    world = World(bank, "t", pool_fractions=(0.25, 0.375, 0.375))
    seen = []
    real = experiments.FreshReplay.decide

    def spy(self, world, rng, b, c, suite, k=1):
        seen.append(suite.policy)
        return real(self, world, rng, b, c, suite, k)

    monkeypatch.setattr(experiments.FreshReplay, "decide", spy)
    df = run_skew(world, bank.groups[0], small_cfg(transfer_suite="cross_rendered_fixed"), np.random.default_rng(0))
    assert not df.empty and set(df["suite"]) == {"cross_rendered_fixed"} and set(seen) == {"cross_rendered_fixed"}


def test_fixed_transfer_language_uses_verified_cross_renderings(bank, monkeypatch):
    from replaygate.analysis import suites
    calls = []
    real = suites.cross_rendered_into

    def spy(*a, **kw):
        calls.append(kw.get("verify", False))
        return real(*a, **kw)

    monkeypatch.setattr(experiments, "cross_rendered_into", spy)
    world = World(bank, "t", pool_fractions=(0.25, 0.375, 0.375))
    run_language_transfer(world, bank.groups[0], small_cfg(transfer_suite="replay_fixed"), np.random.default_rng(0))
    assert calls and all(calls)
    calls.clear()
    run_language_transfer(world, bank.groups[0], small_cfg(transfer_suite="replay"), np.random.default_rng(0))
    assert calls and not any(calls)


def test_fixed_transfer_writes_cross_rendered_fixed_skew(bank, tmp_path):
    from replaygate.analysis.extras import fixed_transfer
    fixed_transfer(bank, small_cfg(), tmp_path)
    assert (tmp_path / "skew__cross_rendered_fixed.csv").exists()


# ----------------------------------------------------------------------------- float noise at label thresholds
def _offset_bank(n=150):
    """1 run; base and cand fail on the same number of sw items, different ones: d_sw is exactly 0,
    but the weighted sum leaves 8.7e-19 of float noise without rounding."""
    items = pd.DataFrame([{"item_id": f"i{k}-{l}", "case_id": f"c{k}", "task": ("arithmetic", "lookup")[k % 2],
                           "invariant": "x", "language": l, "paraphrase": 0, "answer_type": "int", "validated": None}
                          for k in range(n) for l in ("en", "sw")])
    f = np.zeros((2, 2 * n, 1), np.uint8)
    f[0, [2 * k + 1 for k in range(0, n, 7)], 0] = 1
    f[1, [2 * k + 1 for k in range(1, n, 7)], 0] = 1
    cfgs = [{"name": "b", "family": "q"}, {"name": "c", "family": "q", "mechanism": "quantization"}]
    return Bank(items=items, configs=cfgs, groups=[{"name": "g", "baseline": "b", "candidates": ["c"]}],
                fails={"t": f}, parsed={"t": np.ones_like(f)}, temperatures={"t": 0.7})


def test_truth_differences_have_no_float_noise():
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375), traffic={"en": 0.8, "sw": 0.2})
    w = World(_offset_bank(), "t", cfg.traffic, pool_fractions=cfg.pool_fractions)
    assert w.d_lang(1, 0)["sw"] == 0.0 and w.d_pop(1, 0) == 0.0


def test_truth_label_exact_zero_is_not_worse_and_stable():
    from replaygate.analysis.extras import truth_uncertainty
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375), traffic={"en": 0.8, "sw": 0.2})
    t = truth_uncertainty(_offset_bank(), cfg, n_boot=20, seed=0, resample="runs")
    r = t[t.quantity == "d_sw"].iloc[0]
    assert r["label"] == "not_worse" and r["flip_share"] == 0 and r["stable"]
    assert r["estimate"] == 0.0 and r["ci_low"] == 0.0 and r["ci_high"] == 0.0


def test_clean_rounds_float_noise_at_thresholds():
    from replaygate.analysis.world import clean
    assert clean(8.673617379884035e-19) == 0.0 and clean(-1.7e-18) == 0.0
    assert clean(0.02 + 3.5e-18) == 0.02 and not clean(0.020000000000000004) > 0.02
    assert clean(0.0200001) > 0.02                                   # real differences are kept
    assert np.array_equal(clean(np.array([1e-18, 0.5])), np.array([0.0, 0.5]))


# ----------------------------------------------------------------------------- Phase 8: cross-lingual correlation
def _corr_bank(same=True, n=40, runs=6, seed=0, shuffle=False):
    """Baseline per-case failure probability shared across languages (same=True) or independent."""
    rng = np.random.default_rng(seed)
    langs = ("en", "sw", "hi")
    p_case = rng.uniform(0.05, 0.95, n)
    rows, probs = [], []
    for l in langs:
        p_l = p_case if same else rng.uniform(0.05, 0.95, n)
        for k in range(n):
            rows.append({"item_id": f"i{k}-{l}", "case_id": f"c{k}", "task": "arithmetic", "invariant": "x",
                         "language": l, "paraphrase": 0, "answer_type": "int", "validated": None})
            probs.append(p_l[k])
    items = pd.DataFrame(rows)
    order = rng.permutation(len(items)) if shuffle else np.arange(len(items))
    items = items.iloc[order].reset_index(drop=True)
    probs = np.asarray(probs)[order]
    f_base = (rng.random((len(items), runs)) < probs[:, None]).astype(np.uint8) if not same else \
        np.repeat((probs[:, None] > np.linspace(0, 1, runs)[None, :]).astype(np.uint8), 1, axis=0)
    f = np.stack([f_base, f_base])
    return Bank(items=items, configs=[{"name": "b", "family": "q"}, {"name": "c", "family": "q"}],
                groups=[{"name": "g", "baseline": "b", "candidates": ["c"]}],
                fails={"t": f}, parsed={"t": np.ones_like(f)}, temperatures={"t": 0.7})


def test_cross_lingual_correlation_identical_profiles():
    from replaygate.analysis.extras import cross_lingual_correlation
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
    pairs, summ, draws = cross_lingual_correlation(_corr_bank(same=True, shuffle=True), cfg, n_boot=50, seed=0)
    assert set(pairs["lang_pair"]) == {"en-sw", "en-hi", "sw-hi"} or len(pairs) == 3
    assert (pairs["n_cases"] == 40).all()
    assert np.allclose(pairs["r"], 1.0)                      # truth-pool p identical across languages
    s = summ.iloc[0]
    assert s["mean_r"] == pytest.approx(1.0) and s["n_lang_pairs"] == 3 and s["ci_low"] <= 1.0 + 1e-9


def test_cross_lingual_correlation_independent_profiles():
    from replaygate.analysis.extras import cross_lingual_correlation
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
    pairs, summ, draws = cross_lingual_correlation(_corr_bank(same=False, n=300, runs=40), cfg, n_boot=100, seed=0)
    s = summ.iloc[0]
    assert abs(s["mean_r"]) < 0.2 and s["ci_low"] < 0 < s["ci_high"] or abs(s["mean_r"]) < 0.1
    assert set(summ.columns) >= {"mode", "group", "baseline", "mean_r", "ci_low", "ci_high", "n_lang_pairs"}
    assert len(draws) == 100 and set(draws.columns) >= {"mode", "group", "draw", "mean_r"}


def test_cross_lingual_correlation_constant_language_excluded():
    from replaygate.analysis.extras import cross_lingual_correlation
    cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
    b = _corr_bank(same=True)
    b.fails["t"][:, (b.items["language"] == "hi").to_numpy(), :] = 0     # hi: baseline never fails
    pairs, summ, draws = cross_lingual_correlation(b, cfg, n_boot=20, seed=0)
    assert pairs.set_index("lang_pair")["r"].isna().sum() == 2              # en-hi, sw-hi undefined
    assert summ.iloc[0]["n_lang_pairs"] == 1 and summ.iloc[0]["mean_r"] == pytest.approx(1.0)
