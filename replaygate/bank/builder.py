"""Build the outcome bank by calling real models. Resumable and crash-safe.

Every (config, item, temperature, run) answer is written to sqlite as soon as it returns,
so rerunning the same command continues where it stopped. Calls are made config by config
(Ollama and similar servers swap models on demand; interleaving configs would thrash).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sqlite3
import time
import zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd

from ..answers import PARSER_VERSION, grade
from ..models.client import chat, list_models
from ..tasks import sha256_file
from ..tasks.prompts import build_messages
from .store import ITEM_FIELDS, MISSING, Bank

SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
  config TEXT, item_id TEXT, temp REAL, run INTEGER,
  response TEXT, parsed TEXT, parse_mode TEXT, fail INTEGER, latency REAL, ts TEXT,
  parser_version TEXT, format_ok INTEGER, strict_fail INTEGER, strict_parse_mode TEXT,
  PRIMARY KEY (config, item_id, temp, run));
CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT);
"""
# columns added with parser v2; older databases are migrated in place (values NULL until `regrade`)
GRADING_COLUMNS = {"parser_version": "TEXT", "format_ok": "INTEGER", "strict_fail": "INTEGER",
                   "strict_parse_mode": "TEXT"}
_THINK_OPEN = re.compile(r"<think>")
_THINK_EMPTY = re.compile(r"<think>\s*</think>")


def think_nonempty(response: str) -> int:
    """1 if the response contains a <think> block with content (the empty block that the Qwen3
    template prefills and llama-server echoes under --reasoning-format none does not count)."""
    return int(len(_THINK_OPEN.findall(response or "")) > len(_THINK_EMPTY.findall(response or "")))


def run_seed(config: str, item_id: str, temp: float, run: int) -> int:
    return zlib.crc32(f"{config}|{item_id}|{temp}|{run}".encode()) & 0x7FFFFFFF


def open_db(path: str | Path) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)
    have = {r[1] for r in db.execute("PRAGMA table_info(runs)")}
    for col, typ in GRADING_COLUMNS.items():
        if col not in have:
            db.execute(f"ALTER TABLE runs ADD COLUMN {col} {typ}")
    db.commit()
    return db


def plan(db, items, configs, temperature: float, runs: int, t0_runs: int):
    """List the (config, item, temp, run) calls still missing."""
    todo = []
    for cfg in configs:
        for temp, n in ((temperature, runs), (0.0, t0_runs)):
            if n <= 0:
                continue
            have = {(r[0], r[1]) for r in db.execute(
                "SELECT item_id, run FROM runs WHERE config=? AND temp=?", (cfg["name"], temp))}
            for it in items:
                for r in range(n):
                    if (it["item_id"], r) not in have:
                        todo.append((cfg, it, temp, r))
    return todo


def build(db_path, items, configs_doc, configs, temperature=0.7, runs=24, t0_runs=3, workers=8,
          dry_run=False, items_path=None, log=print):
    db = open_db(db_path)
    todo = plan(db, items, configs, temperature, runs, t0_runs)
    per_cfg: dict[str, int] = {}
    for cfg, *_ in todo:
        per_cfg[cfg["name"]] = per_cfg.get(cfg["name"], 0) + 1
    log(f"{len(todo):,} model calls to make " + ", ".join(f"{k}: {v:,}" for k, v in per_cfg.items()))
    if dry_run or not todo:
        return len(todo)

    meta = {"configs_sha256": configs_doc["sha256"], "configs": json.dumps(configs_doc["configs"]),
            "groups": json.dumps(configs_doc["groups"]), "temperature": str(temperature),
            "runs": str(runs), "t0_runs": str(t0_runs)}
    if items_path:
        meta["items_sha256"] = sha256_file(items_path)
    for cfg in configs:
        meta[f"server_models::{cfg['name']}"] = json.dumps(list_models(cfg))[:20000]
    meta.setdefault("started", dt.datetime.now().isoformat())
    for k, v in meta.items():
        db.execute("INSERT OR REPLACE INTO meta VALUES (?, ?)", (k, v))
    db.commit()

    def call(task):
        cfg, it, temp, r = task
        t0 = time.time()
        resp = chat(cfg, build_messages(it, cfg), temp, run_seed(cfg["name"], it["item_id"], temp, r))
        g = grade(it, resp)
        return (cfg["name"], it["item_id"], temp, r, resp, g["parsed"], g["parse_mode"], g["fail"], time.time() - t0,
                g["parser_version"], g["format_ok"], g["strict_fail"], g["strict_parse_mode"])

    done, start = 0, time.time()
    for cfg in configs:
        tasks = [t for t in todo if t[0]["name"] == cfg["name"]]
        if not tasks:
            continue
        log(f"[{cfg['name']}] {len(tasks):,} calls")
        try:
            with ThreadPoolExecutor(workers) as ex:
                futures = [ex.submit(call, t) for t in tasks]
                for fut in as_completed(futures):
                    row = fut.result()
                    db.execute("INSERT OR REPLACE INTO runs (config, item_id, temp, run, response, parsed, parse_mode, "
                               "fail, latency, parser_version, format_ok, strict_fail, strict_parse_mode, ts) "
                               "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (*row, dt.datetime.now().isoformat()))
                    done += 1
                    if done % 100 == 0:
                        db.commit()
                    if done % 1000 == 0:
                        rate = done / (time.time() - start)
                        log(f"  {done:,}/{len(todo):,}  {rate:.1f} calls/s  ETA {(len(todo) - done) / rate / 60:.0f} min")
        finally:
            db.commit()
    db.execute("INSERT OR REPLACE INTO meta VALUES (?, ?)", ("finished", dt.datetime.now().isoformat()))
    db.commit()
    return 0


def regrade(db_path, items, log=print) -> dict:
    """Recompute every grading field from the stored responses with the current parser
    (rows whose item is not in `items` are left untouched). Returns counts of what changed."""
    db = open_db(db_path)
    by_id = {it["item_id"]: it for it in items}
    rows = db.execute("SELECT rowid, item_id, response, fail, parse_mode, parser_version FROM runs").fetchall()
    stats = {"rows": 0, "fail_changed": 0, "parse_mode_changed": 0, "skipped_unknown_item": 0}
    for rowid, iid, resp, fail, pmode, _ in rows:
        it = by_id.get(iid)
        if it is None:
            stats["skipped_unknown_item"] += 1
            continue
        g = grade(it, resp)
        stats["rows"] += 1
        stats["fail_changed"] += int(fail != g["fail"])
        stats["parse_mode_changed"] += int(pmode != g["parse_mode"])
        db.execute("UPDATE runs SET parsed=?, parse_mode=?, fail=?, parser_version=?, format_ok=?, strict_fail=?, "
                   "strict_parse_mode=? WHERE rowid=?", (g["parsed"], g["parse_mode"], g["fail"], g["parser_version"],
                                                         g["format_ok"], g["strict_fail"], g["strict_parse_mode"], rowid))
    db.execute("INSERT OR REPLACE INTO meta VALUES (?, ?)", (f"regraded::{PARSER_VERSION}", dt.datetime.now().isoformat()))
    db.commit()
    log(json.dumps(stats))
    return stats


def export(db_path, items, configs_doc, out_path, items_path=None, grading="lenient",
           truth_only_from: dict | None = None) -> Bank:
    """grading: 'lenient' = parser v3 (primary); 'strict' = v1 rule (sensitivity analysis).
    truth_only_from: {mode: k} records that runs k.. of that mode are truth-pool-only (Phase 8 extra
    runs); the analysis then splits only runs 0..k-1 into select / gate / truth (world.make_pools)."""
    if grading not in ("lenient", "strict"):
        raise ValueError(f"grading must be 'lenient' or 'strict', got {grading!r}")
    db = open_db(db_path)
    meta = dict(db.execute("SELECT key, value FROM meta").fetchall())
    temperature = float(meta.get("temperature", 0.7))
    names = [c["name"] for c in configs_doc["configs"]]
    configs = [c for c in configs_doc["configs"]]
    item_index = {it["item_id"]: k for k, it in enumerate(items)}
    cidx = {n: k for k, n in enumerate(names)}
    fail_col, mode_col = ("fail", "parse_mode") if grading == "lenient" else ("strict_fail", "strict_parse_mode")
    fails, parsed, fmt, think, temps = {}, {}, {}, {}, {}
    versions, think_per_cfg = set(), {n: 0 for n in names}
    for mode, temp in (("t", temperature), ("t0", 0.0)):
        rows = [r for r in db.execute(f"SELECT config, item_id, run, {fail_col}, {mode_col}, format_ok, parser_version, "
                                      "response FROM runs WHERE temp=?", (temp,)) if r[0] in cidx and r[1] in item_index]
        if not rows:
            continue
        if any(r[6] is None for r in rows):
            raise ValueError(f"{sum(r[6] is None for r in rows)} rows have no grading fields; run `regrade` first")
        n_runs = max(r[2] for r in rows) + 1
        f = np.full((len(names), len(items), n_runs), MISSING, dtype=np.uint8)
        p, fo, th = np.full_like(f, MISSING), np.full_like(f, MISSING), np.full_like(f, MISSING)
        for cfg, iid, run, fail, pmode, fok, ver, resp in rows:
            c, i = cidx[cfg], item_index[iid]
            f[c, i, run], p[c, i, run], fo[c, i, run] = fail, int(pmode != "none"), fok
            th[c, i, run] = think_nonempty(resp)
            think_per_cfg[cfg] += int(th[c, i, run])
            versions.add(ver)
        fails[mode], parsed[mode], fmt[mode], think[mode], temps[mode] = f, p, fo, th, temp
    manifest = {"source": "models", "db": Path(db_path).name, "exported": dt.datetime.now().isoformat(),
                "items_sha256": sha256_file(items_path) if items_path else meta.get("items_sha256"),
                "configs_sha256": configs_doc["sha256"],
                "server_models": {k.split("::", 1)[1]: v for k, v in meta.items() if k.startswith("server_models::")},
                "build_meta": {k: v for k, v in meta.items() if not k.startswith("server_models::")},
                "grading": grading, "parser_versions": sorted(versions), "think_nonempty": think_per_cfg}
    if truth_only_from:
        for mode, k in truth_only_from.items():
            if mode not in fails or int(k) > fails[mode].shape[2]:
                raise ValueError(f"truth_only_from {mode}={k}: the bank has "
                                 f"{fails[mode].shape[2] if mode in fails else 0} runs in that mode")
        manifest["truth_only_from"] = {m: int(k) for m, k in truth_only_from.items()}
    bank = Bank(items=pd.DataFrame([{k: it.get(k) for k in ITEM_FIELDS} for it in items]), configs=configs,
                groups=configs_doc["groups"], fails=fails, parsed=parsed, temperatures=temps, manifest=manifest,
                format_ok=fmt, think=think)
    bank.save(out_path)
    return bank
