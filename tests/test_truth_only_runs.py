"""Phase 8: explicit pool assignment by run index. Runs with index >= truth_only_from (mode t) go only to
the truth pool; select and gate pools are the split of the first truth_only_from runs, exactly as before.
Synthetic banks: tests only."""
import sqlite3

import numpy as np
import pandas as pd
import pytest

from replaygate.analysis.world import World, make_pools
from replaygate.bank.store import Bank

FR = (0.25, 0.375, 0.375)


def test_make_pools_truth_only_ours_shape():
    base, ext = make_pools(8, FR), make_pools(12, FR, truth_only_from=8)
    assert list(ext.select) == list(base.select) == [0, 1]
    assert list(ext.gate) == list(base.gate) == [2, 3, 4]
    assert list(base.truth) == [5, 6, 7] and list(ext.truth) == [5, 6, 7, 8, 9, 10, 11]
    assert not ext.deterministic


def test_make_pools_truth_only_external_shape():
    base, ext = make_pools(6, FR), make_pools(10, FR, truth_only_from=6)
    assert list(ext.select) == list(base.select) == [0, 1]
    assert list(ext.gate) == list(base.gate) == [2, 3]
    assert list(ext.truth) == [4, 5, 6, 7, 8, 9]


def test_make_pools_default_unchanged():
    p = make_pools(12, FR)                      # no truth_only_from: plain fractional split of all runs
    assert list(p.select) == [0, 1, 2] and list(p.gate) == [3, 4, 5, 6, 7] and list(p.truth) == [8, 9, 10, 11]
    assert make_pools(8, FR, truth_only_from=8).truth.tolist() == [5, 6, 7]   # nothing extra yet
    with pytest.raises(ValueError):
        make_pools(8, FR, truth_only_from=9)    # more base runs than runs present
    r1 = make_pools(1, FR, truth_only_from=1)
    assert r1.deterministic and list(r1.truth) == [0]


ITEMS = [{"item_id": i, "case_id": i, "task": "arithmetic", "invariant": "x", "language": l, "paraphrase": 0,
          "answer_type": "int", "answer": "26", "question": "q", "context_lines": [], "validated": None}
         for i, l in (("i1", "en"), ("i2", "sw"))]


def _bank(n_runs, truth_only_from=None, seed=0):
    rng = np.random.default_rng(seed)
    items = pd.DataFrame([{"item_id": f"i{k}-{l}", "case_id": f"c{k}", "task": "arithmetic", "invariant": "x",
                           "language": l, "paraphrase": 0, "answer_type": "int", "validated": None}
                          for k in range(30) for l in ("en", "sw")])
    f = (rng.random((2, 60, n_runs)) < 0.3).astype(np.uint8)
    f0 = (rng.random((2, 60, 1)) < 0.3).astype(np.uint8)
    man = {"truth_only_from": {"t": truth_only_from}} if truth_only_from else {}
    return Bank(items=items, configs=[{"name": "b", "family": "q"}, {"name": "c", "family": "q"}],
                groups=[{"name": "g", "baseline": "b", "candidates": ["c"]}],
                fails={"t": f, "t0": f0}, parsed={"t": np.ones_like(f), "t0": np.ones_like(f0)},
                temperatures={"t": 0.7, "t0": 0.0}, manifest=man)


def test_world_reads_truth_only_from_manifest_for_mode_t_only():
    b = _bank(12, truth_only_from=8)
    w = World(b, "t", pool_fractions=FR)
    assert list(w.pools.gate) == [2, 3, 4] and list(w.pools.truth) == list(range(5, 12))
    w0 = World(b, "t0", pool_fractions=FR)
    assert w0.pools.deterministic and list(w0.pools.truth) == [0]


def test_extra_runs_change_truth_but_not_gate_or_select_draws():
    old = _bank(8)
    new = _bank(12, truth_only_from=8)
    new.fails["t"][:, :, :8] = old.fails["t"]          # same first 8 runs, 4 new truth-only runs
    wo, wn = World(old, "t", pool_fractions=FR), World(new, "t", pool_fractions=FR)
    items = np.arange(60)
    for pool in ("select", "gate"):
        a = wo.draw(1, items, np.random.default_rng(7), pool)
        b = wn.draw(1, items, np.random.default_rng(7), pool)
        assert np.array_equal(a, b)
    assert not np.allclose(wo.p_truth(1), wn.p_truth(1))     # labels use the larger truth pool
    assert np.allclose(wn.p_truth(1), new.fails["t"][1][:, 5:12].mean(axis=1))


def test_export_records_truth_only_from(tmp_path):
    import json

    from replaygate.bank.builder import export, regrade
    from replaygate.models.configs import load_configs
    cp = tmp_path / "configs.json"
    cp.write_text(json.dumps({"defaults": {"base_url": "http://x", "max_tokens": 8},
                              "configs": [{"name": "a", "model": "m"}, {"name": "b", "model": "m", "mechanism": "quantization"}],
                              "groups": [{"name": "g", "baseline": "a", "candidates": ["b"]}]}))
    doc = load_configs(cp)
    db = tmp_path / "db.sqlite"
    con = sqlite3.connect(db)                 # layout before grading columns; regrade adds them
    con.executescript("""CREATE TABLE runs (config TEXT, item_id TEXT, temp REAL, run INTEGER, response TEXT,
        parsed TEXT, parse_mode TEXT, fail INTEGER, latency REAL, ts TEXT, PRIMARY KEY (config, item_id, temp, run));
        CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);""")
    for cfg in ("a", "b"):
        for iid in ("i1", "i2"):
            for r in (0, 1):
                con.execute("INSERT INTO runs VALUES (?,?,?,?,?,?,?,?,?,?)", (cfg, iid, 0.7, r, "#### 26", None, "none", 1, 0.1, "t"))
    con.execute("INSERT INTO meta VALUES ('temperature', '0.7')")
    con.commit()
    con.close()
    regrade(db, ITEMS)
    bank = export(db, ITEMS, doc, tmp_path / "b.npz", truth_only_from={"t": 1})
    assert bank.manifest["truth_only_from"] == {"t": 1}
    assert Bank.load(tmp_path / "b.npz").manifest["truth_only_from"] == {"t": 1}
    assert "truth_only_from" not in export(db, ITEMS, doc, tmp_path / "c.npz").manifest
    with pytest.raises(ValueError):
        export(db, ITEMS, doc, tmp_path / "d.npz", truth_only_from={"t": 3})   # only 2 runs in the db
