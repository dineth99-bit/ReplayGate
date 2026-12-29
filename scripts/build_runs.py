"""Model runs. Writes graded responses for chosen run indices into a sqlite
file with the bank schema, using the bank builder's own seeds (run_seed), client and grader, so the rows are
interchangeable with the main build's. Resumable: rows already present are skipped.

  E1 fresh gate runs:   --db data/raw/fresh_ours.sqlite --config qwen3-8b-q8 --runs 12,13,14
  E2 fix release:       --db data/raw/bank_ours_r3.sqlite --config llama31-8b-bf16-fix --runs 0-11 --t0-runs 0

--port-offset 100 targets the GPU 0 servers (scripts/serve.sh with GPU=0). Usage from the repository root:
  .venv/bin/python scripts/build_runs.py --db ... --configs configs/ours_extended.json --config NAME --runs ...
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from replaygate.answers import grade  # noqa: E402
from replaygate.bank.builder import open_db, run_seed, think_nonempty  # noqa: E402
from replaygate.models.client import chat, list_models  # noqa: E402
from replaygate.models.configs import load_configs  # noqa: E402
from replaygate.tasks.prompts import build_messages  # noqa: E402


def idx_list(s: str) -> list[int]:
    out = []
    for part in filter(None, s.split(",")):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b) + 1)) if b else [int(a)]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True)
    ap.add_argument("--items", default="data/items/ours.jsonl")
    ap.add_argument("--configs", default="configs/ours_extended.json")
    ap.add_argument("--config", required=True)
    ap.add_argument("--runs", default="")
    ap.add_argument("--t0-runs", default="")
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--workers", type=int, default=24)
    ap.add_argument("--port-offset", type=int, default=0)
    ap.add_argument("--used-only", action="store_true", help="skip the items that the translation review excluded")
    ap.add_argument("--sample", type=int, default=0, help="a random part of this many items (seed 0)")
    a = ap.parse_args()

    items = [json.loads(l) for l in open(ROOT / a.items)]
    items = [it for it in items if not a.used_only or it.get("validated") is not False]
    items = random.Random(0).sample(items, a.sample) if a.sample else items
    doc = load_configs(ROOT / a.configs)
    cfg = dict(next(c for c in doc["configs"] if c["name"] == a.config))
    if a.port_offset:
        cfg["base_url"] = re.sub(r":(\d+)", lambda m: f":{int(m.group(1)) + a.port_offset}", cfg["base_url"], count=1)
    db = open_db(ROOT / a.db)
    todo = []
    for temp, runs in ((a.temperature, idx_list(a.runs)), (0.0, idx_list(a.t0_runs))):
        have = {(r[0], r[1]) for r in db.execute("SELECT item_id, run FROM runs WHERE config=? AND temp=?", (cfg["name"], temp))}
        todo += [(it, temp, r) for it in items for r in runs if (it["item_id"], r) not in have]
    print(f"[{dt.datetime.now().isoformat(timespec='seconds')}] {cfg['name']} -> {a.db}: {len(todo):,} calls "
          f"({cfg['base_url']})", flush=True)
    if not todo:
        return
    db.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT)")
    db.execute("INSERT OR REPLACE INTO meta VALUES (?, ?)", (f"server_models::{cfg['name']}", json.dumps(list_models(cfg))[:20000]))
    db.execute("INSERT OR REPLACE INTO meta VALUES (?, ?)", (f"config::{cfg['name']}", json.dumps(cfg)))
    db.commit()

    def call(t):
        it, temp, r = t
        t0 = time.time()
        resp = chat(cfg, build_messages(it, cfg), temp, run_seed(cfg["name"], it["item_id"], temp, r))
        g = grade(it, resp)
        return (cfg["name"], it["item_id"], temp, r, resp, g["parsed"], g["parse_mode"], g["fail"], time.time() - t0,
                g["parser_version"], g["format_ok"], g["strict_fail"], g["strict_parse_mode"])

    done, think, start = 0, 0, time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        futs = [ex.submit(call, t) for t in todo]
        for fut in as_completed(futs):
            row = fut.result()
            think += think_nonempty(row[4])
            db.execute("INSERT OR REPLACE INTO runs (config, item_id, temp, run, response, parsed, parse_mode, fail, latency, "
                       "parser_version, format_ok, strict_fail, strict_parse_mode, ts) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                       (*row, dt.datetime.now().isoformat()))
            done += 1
            if done % 100 == 0:
                db.commit()
            if done % 1000 == 0:
                rate = done / (time.time() - start)
                print(f"  {done:,}/{len(todo):,} {rate:.1f} calls/s ETA {(len(todo) - done) / rate / 60:.0f} min "
                      f"think_nonempty={think}", flush=True)
    db.commit()
    print(f"[{dt.datetime.now().isoformat(timespec='seconds')}] {cfg['name']} done: {done:,} calls, "
          f"think_nonempty={think}, {(time.time() - start) / 60:.1f} min", flush=True)
    if think:
        sys.exit(f"{think} non-empty reasoning blocks in {cfg['name']}")


if __name__ == "__main__":
    main()
