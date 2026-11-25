"""Offline robustness analyses O3 (matched budgets), O4 (curated incidents), O5 (item split) on the V2 banks,
mode t, primary template exclusions, pool fractions 0.25/0.375/0.375 (as experiments/main/run_matched.py).
Writes results/robustness/<ds>/{budget_matched,curated,split_A_matched,split_B_matched,split_A_truth,split_B_truth}.csv.
Usage: .venv/bin/python experiments/robustness/run_offline.py <dataset> [o3,o4,o5]"""
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from replaygate.analysis import robustness as r3lib  # noqa: E402
from replaygate.analysis import revision  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig, truth_table  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402

ds = sys.argv[1]
which = sys.argv[2].split(",") if len(sys.argv) > 2 else ["o3", "o4", "o5"]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(f"data/banks/bank_{ds}.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
out = Path(f"results/robustness/{ds}")
out.mkdir(parents=True, exist_ok=True)
res = {}
for g_i, group in enumerate(bank.groups):
    t0 = time.time()
    rng = lambda j: np.random.default_rng([cfg.seed, g_i, 300 + j])  # noqa: E731
    if "o3" in which:
        res.setdefault("budget_matched", []).append(r3lib.run_budget_matched(world, group, cfg, rng(0)))
    if "o4" in which:
        res.setdefault("curated", []).append(r3lib.run_curated(world, group, cfg, rng(1)))
    if "o5" in which:
        half = r3lib.split_mask(world)
        for tag, m in (("A", half), ("B", ~half)):
            full_mask = valid.copy()
            full_mask[np.flatnonzero(valid)] = m
            w = World(bank, "t", cfg.traffic, item_mask=full_mask, pool_fractions=cfg.pool_fractions)
            t = truth_table(w, group)
            t.insert(0, "group", group["name"]); t.insert(0, "mode", "t")
            res.setdefault(f"split_{tag}_truth", []).append(t)
            res.setdefault(f"split_{tag}_matched", []).append(revision.run_matched(w, group, cfg, rng(2 if tag == "A" else 3)))
    print(f"{ds} {group['name']} done in {time.time() - t0:.0f}s", flush=True)
for k, v in res.items():
    pd.concat(v, ignore_index=True).to_csv(out / f"{k}.csv", index=False)
print("done", ds, which)
