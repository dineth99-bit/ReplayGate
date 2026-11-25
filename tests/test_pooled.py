"""Pooled estimates across datasets with a bootstrap over configs.
Synthetic per-pair tables: tests only."""
import numpy as np
import pandas as pd
import pytest


def test_config_bootstrap_estimate_is_mean_over_pairs():
    from replaygate.analysis.pooled import config_bootstrap
    rates = np.array([1.0, 1.0, 0.0, 0.5])
    clusters = np.array(["a", "a", "b", "c"])
    est, lo, hi, draws = config_bootstrap(rates, clusters, n_boot=500, seed=0, return_draws=True)
    assert est == pytest.approx(0.625)                       # mean over the 4 pairs, not over 3 configs
    assert lo <= est <= hi and len(draws) == 500


def test_config_bootstrap_resamples_whole_configs():
    from replaygate.analysis.pooled import config_bootstrap
    rates = np.array([1.0, 1.0, 0.0, 0.0])                   # config a: both datasets 1; config b: both 0
    clusters = np.array(["a", "a", "b", "b"])
    _, _, _, draws = config_bootstrap(rates, clusters, n_boot=400, seed=1, return_draws=True)
    assert set(np.round(draws, 6)) <= {0.0, 0.5, 1.0}         # a pair bootstrap would also give 0.25 / 0.75


def test_config_bootstrap_single_config_has_no_interval():
    from replaygate.analysis.pooled import config_bootstrap
    est, lo, hi = config_bootstrap(np.array([0.2, 0.4]), np.array(["a", "a"]), n_boot=50, seed=0)
    assert est == pytest.approx(0.3) and np.isnan(lo) and np.isnan(hi)


def _tables(ds, pairs, worse, blocks, lang=None):
    """main (real replicates) and truth tables for one synthetic dataset."""
    main, truth = [], []
    for p, w, b in zip(pairs, worse, blocks):
        for r in range(10):
            main.append({"mode": "t", "group": "g", "pair": p, "kind": "real", "mechanism": "m", "rep": r,
                         "policy": "-", "gate": "G4_stratified", "block": r < round(10 * b)})
        truth.append({"mode": "t", "group": "g", "pair": p, "mechanism": "m", "d_pop": 0.05 if w else -0.02,
                      "d_en": 0.0, "d_sw": (lang or {}).get(p, 0.0)})
    return pd.DataFrame(main), pd.DataFrame(truth)


def test_pooled_release_metrics_power_and_language_blind():
    from replaygate.analysis.pooled import pooled_release_metrics
    m1, t1 = _tables("d1", ["b->x", "b->y"], [True, False], [0.8, 0.0], lang={"b->y": 0.10})
    m2, t2 = _tables("d2", ["b->x", "b->z"], [True, True], [0.6, 1.0])
    out = pooled_release_metrics({"d1": (m1, t1), "d2": (m2, t2)}, eps=0.01, eps_lang=0.02, n_boot=200, seed=0)
    p = out[(out["metric"] == "power") & (out["gate"] == "G4_stratified")].iloc[0]
    assert p["rate"] == pytest.approx((0.8 + 0.6 + 1.0) / 3) and p["n_pairs"] == 3 and p["n_configs"] == 2
    assert p["n_datasets"] == 2
    lb = out[(out["metric"] == "language_blind_miss") & (out["language"] == "sw")].iloc[0]
    assert lb["rate"] == pytest.approx(1.0) and lb["n_pairs"] == 1           # b->y regresses sw, never blocked
    assert {"metric", "gate", "policy", "language", "rate", "ci_low", "ci_high", "n_pairs", "n_configs",
            "n_datasets", "mode"} <= set(out.columns)


def test_cli_pool(tmp_path):
    from replaygate.cli import main
    for ds, pairs, worse, blocks in (("d1", ["b->x", "b->y"], [True, True], [0.8, 0.2]),
                                     ("d2", ["b->x", "b->y"], [True, False], [0.6, 0.0])):
        m, t = _tables(ds, pairs, worse, blocks)
        (tmp_path / ds / "raw").mkdir(parents=True)
        m.to_csv(tmp_path / ds / "raw" / "main.csv", index=False)
        t.to_csv(tmp_path / ds / "raw" / "truth.csv", index=False)
    main(["pool", "--results", str(tmp_path), "--datasets", "d1,d2", "--n-boot", "50"])
    out = pd.read_csv(tmp_path / "pooled.csv")
    p = out[(out["metric"] == "power")].iloc[0]
    assert p["rate"] == pytest.approx((0.8 + 0.2 + 0.6) / 3) and p["n_pairs"] == 3
