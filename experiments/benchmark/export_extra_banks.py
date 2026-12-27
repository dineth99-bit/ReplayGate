"""Export two small outcome banks from the graded raw responses, so that the benchmark needs no raw data:

  data/banks/bank_sequential.npz   the two development histories (base model and five prompt proposals each): outcomes on
                                   828 hidden items (12 runs) and 839 development items (6 runs)
  data/banks/bank_ours_fresh.npz   three later, separately collected runs per item of our benchmark (runs 12-14)

Outcomes are 1 = wrong answer, 0 = right, 255 = not collected. Usage: python experiments/benchmark/export_extra_banks.py
[--raw data/raw]"""
import argparse
import json
import sqlite3
from pathlib import Path

import numpy as np

from replaygate import sequential_dev as dev
from replaygate.bank.store import Bank

ROOT = Path(__file__).resolve().parents[2]
LANGS, TASKS = ["en", "es", "zh", "hi", "sw"], ["arithmetic", "lookup"]
ap = argparse.ArgumentParser()
ap.add_argument("--raw", default=str(ROOT / "data/raw"))
raw = Path(ap.parse_args().raw)

# ---- development histories
items = {"hidden": dev.read_items(ROOT / "data/items/r4_hidden.jsonl"), "dev": dev.read_items(ROOT / "data/items/r4_dev.jsonl")}
runs = {"hidden": list(dev.HIDDEN_RUNS), "dev": list(dev.DEV_RUNS)}
versions = [v for v in json.loads((ROOT / "data/protocol/versions.json").read_text()) if not v.get("withdrawn")]
arrays, models = {}, {}
for model in ("qwen3", "llama31"):
    vs = [v for v in versions if v["model"] == model]
    models[model] = {"versions": [v["name"] for v in vs], "adopted": [bool(v.get("adopted", v["parent"] is None)) for v in vs],
                     "target": [v["target_category"] for v in vs]}
    for part in ("hidden", "dev"):
        idx = {it["item_id"]: i for i, it in enumerate(items[part])}
        F = np.full((len(vs), len(idx), len(runs[part])), 255, dtype=np.uint8)
        con = sqlite3.connect(raw / f"r4_{part}_{model}.sqlite")
        for vi, v in enumerate(vs):
            for iid, r, fail in con.execute("SELECT item_id, run, fail FROM runs WHERE config=? AND temp=0.7", (v["name"],)):
                if iid in idx and r in runs[part]:
                    F[vi, idx[iid], runs[part].index(r)] = fail
        assert (F != 255).all(), (model, part)
        arrays[f"{model}__{part}"] = F
for part in ("hidden", "dev"):
    arrays[f"{part}_language"] = np.array([LANGS.index(it["language"]) for it in items[part]], dtype=np.uint8)
    arrays[f"{part}_task"] = np.array([TASKS.index(it["task"]) for it in items[part]], dtype=np.uint8)
meta = {"languages": LANGS, "tasks": TASKS, "models": models, "runs": runs,
        "item_ids": {p: [it["item_id"] for it in items[p]] for p in items}}
np.savez_compressed(ROOT / "data/banks/bank_sequential.npz", meta=np.frombuffer(json.dumps(meta).encode(), dtype=np.uint8), **arrays)
print({k: v.shape for k, v in arrays.items()})

# ---- separately collected runs of our benchmark
bank = Bank.load(ROOT / "data/banks/bank_ours.npz")
names, iid = [c["name"] for c in bank.configs], {k: i for i, k in enumerate(bank.items["item_id"])}
F = np.full((len(names), len(iid), 3), 255, dtype=np.uint8)
for db in sorted(raw.glob("fresh_ours*.sqlite")):
    for c, item, run, fail in sqlite3.connect(db).execute(
            "SELECT config, item_id, run, fail FROM runs WHERE temp > 0 AND run IN (12, 13, 14)"):
        if c in names and item in iid:
            F[names.index(c), iid[item], run - 12] = fail
meta = {"configs": names, "runs": [12, 13, 14], "complete": [n for i, n in enumerate(names) if (F[i] != 255).all()]}
np.savez_compressed(ROOT / "data/banks/bank_ours_fresh.npz", fails=F,
                    meta=np.frombuffer(json.dumps(meta).encode(), dtype=np.uint8))
print("fresh runs", F.shape, "complete configurations", len(meta["complete"]), "collected", int((F != 255).sum()))
