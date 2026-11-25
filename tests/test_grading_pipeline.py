"""Grading fields in the sqlite bank: build-bank stores them, `regrade` recomputes them from
stored responses, `export-bank --grading lenient|strict` uses them, and the bank summary
(bank_fail_rates.csv) reports format_ok rates and non-empty <think> counts."""
import json
import sqlite3

import numpy as np
import pytest

from replaygate.answers import PARSER_VERSION
from replaygate.bank import builder
from replaygate.bank.builder import build, export, open_db, regrade
from replaygate.models.configs import load_configs

ITEMS = [
    {"item_id": "i1", "case_id": "c1", "task": "arithmetic", "invariant": "x", "language": "hi", "paraphrase": 0,
     "answer_type": "int", "answer": "260", "question": "q", "context_lines": [], "validated": None},
    {"item_id": "i2", "case_id": "c2", "task": "arithmetic", "invariant": "x", "language": "en", "paraphrase": 0,
     "answer_type": "int", "answer": "26", "question": "q", "context_lines": [], "validated": None},
]
RESPONSES = {  # (item, run) -> response
    ("i1", 0): "13 * 20 = 260\n\n####",              # v2 pass (before marker), v1 fail, format not ok
    ("i1", 1): "#### 260",                            # pass both, format ok
    ("i2", 0): "<think>\nlet me think\n</think>\n#### 26",  # pass, non-empty think block
    ("i2", 1): "<think>\n\n</think>\n\n#### 25",      # fail both, empty prefix only
}


@pytest.fixture
def doc(tmp_path):
    p = tmp_path / "configs.json"
    p.write_text(json.dumps({"defaults": {"base_url": "http://x", "max_tokens": 8},
                             "configs": [{"name": "a", "model": "m"}, {"name": "b", "model": "m", "mechanism": "quantization"}],
                             "groups": [{"name": "g", "baseline": "a", "candidates": ["b"]}]}))
    return load_configs(p)


def _old_style_db(path):
    """A database written before the grading columns existed (Phase 1 layout)."""
    db = sqlite3.connect(path)
    db.executescript("""CREATE TABLE runs (config TEXT, item_id TEXT, temp REAL, run INTEGER, response TEXT,
        parsed TEXT, parse_mode TEXT, fail INTEGER, latency REAL, ts TEXT, PRIMARY KEY (config, item_id, temp, run));
        CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);""")
    for cfg in ("a", "b"):
        for (iid, r), resp in RESPONSES.items():
            db.execute("INSERT INTO runs VALUES (?,?,?,?,?,?,?,?,?,?)", (cfg, iid, 0.7, r, resp, None, "none", 1, 0.1, "t"))
    db.execute("INSERT INTO meta VALUES ('temperature', '0.7')")
    db.commit()
    db.close()


def test_open_db_migrates_old_layout(tmp_path):
    _old_style_db(tmp_path / "old.sqlite")
    cols = {r[1] for r in open_db(tmp_path / "old.sqlite").execute("PRAGMA table_info(runs)")}
    assert {"parser_version", "format_ok", "strict_fail", "strict_parse_mode"} <= cols


def test_export_refuses_ungraded_rows(tmp_path, doc):
    _old_style_db(tmp_path / "old.sqlite")
    with pytest.raises(ValueError, match="regrade"):
        export(tmp_path / "old.sqlite", ITEMS, doc, tmp_path / "bank.npz")


def test_regrade_then_export_lenient_and_strict(tmp_path, doc):
    db_path = tmp_path / "old.sqlite"
    _old_style_db(db_path)
    stats = regrade(db_path, ITEMS)
    assert stats["rows"] == 8 and stats["fail_changed"] == 6    # stored fail=1 everywhere; 3 rows per config pass under v2
    rows = open_db(db_path).execute(
        "SELECT item_id, run, fail, strict_fail, format_ok, parse_mode, parser_version FROM runs WHERE config='a'"
        " ORDER BY item_id, run").fetchall()
    assert rows == [("i1", 0, 0, 1, 0, "before_marker", PARSER_VERSION), ("i1", 1, 0, 0, 1, "marker", PARSER_VERSION),
                    ("i2", 0, 0, 0, 1, "marker", PARSER_VERSION), ("i2", 1, 1, 1, 1, "marker", PARSER_VERSION)]

    lenient = export(db_path, ITEMS, doc, tmp_path / "lenient.npz")
    strict = export(db_path, ITEMS, doc, tmp_path / "strict.npz", grading="strict")
    assert lenient.fails["t"][0].tolist() == [[0, 0], [0, 1]]
    assert strict.fails["t"][0].tolist() == [[1, 0], [0, 1]]
    assert strict.parsed["t"][0].tolist() == [[0, 1], [1, 1]]
    assert lenient.manifest["grading"] == "lenient" and strict.manifest["grading"] == "strict"
    assert lenient.manifest["parser_versions"] == [PARSER_VERSION]
    assert lenient.format_ok["t"][0].tolist() == [[0, 1], [1, 1]]
    assert lenient.think["t"][0].tolist() == [[0, 0], [1, 0]]          # empty prefix does not count

    s = lenient.summary().set_index(["mode", "config", "language"])
    assert s.loc[("t", "a", "hi"), "format_ok_rate"] == pytest.approx(0.5)
    assert s.loc[("t", "a", "en"), "think_nonempty"] == 1
    assert lenient.manifest["think_nonempty"] == {"a": 1, "b": 1}


def test_build_stores_grading_fields(tmp_path, doc, monkeypatch):
    monkeypatch.setattr(builder, "chat", lambda cfg, msgs, temp, seed: "13 * 20 = 260\n\n####")
    monkeypatch.setattr(builder, "list_models", lambda cfg: {})
    build(tmp_path / "b.sqlite", ITEMS[:1], doc, doc["configs"][:1], runs=2, t0_runs=0, workers=2, log=lambda *_: None)
    rows = sqlite3.connect(tmp_path / "b.sqlite").execute(
        "SELECT fail, strict_fail, format_ok, parse_mode, strict_parse_mode, parser_version FROM runs").fetchall()
    assert rows == [(0, 1, 0, "before_marker", "none", PARSER_VERSION)] * 2


def test_sim_bank_summary_has_new_columns_as_nan():
    from replaygate.bank.sim import simulate_bank
    from replaygate.tasks import generate_items
    s = simulate_bank(generate_items(cases_per_task=5), runs=3, t0_runs=0, seed=0).summary()
    assert {"format_ok_rate", "think_nonempty"} <= set(s.columns) and np.isnan(s.format_ok_rate).all()


def test_cli_regrade_and_export_grading(tmp_path, doc, capsys):
    from replaygate.cli import main
    from replaygate.tasks import write_items
    _old_style_db(tmp_path / "db.sqlite")
    write_items(ITEMS, tmp_path / "items.jsonl", {})
    cfg = tmp_path / "configs.json"
    main(["regrade", "--db", str(tmp_path / "db.sqlite"), "--items", str(tmp_path / "items.jsonl")])
    for g in ("lenient", "strict"):
        main(["export-bank", "--db", str(tmp_path / "db.sqlite"), "--items", str(tmp_path / "items.jsonl"),
              "--configs", str(cfg), "--out", str(tmp_path / f"{g}.npz"), "--grading", g])
    out = capsys.readouterr().out
    assert "grading=strict" in out and "WARNING: non-empty <think>" in out
    from replaygate.bank.store import Bank
    assert Bank.load(tmp_path / "strict.npz").manifest["grading"] == "strict"
