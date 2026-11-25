"""Revision Phase A runs on the final (Phase 8) banks, mode t only, primary template exclusions.
Writes results/matched/<ds>/{matched,popcheck,seqpower_positions,seqpower_fwer,seqpower_delay,rtm_sim,budget_prop}.csv
and truth.csv. Usage: python experiments/main/run_matched.py <dataset>"""
import os
BANKS = os.environ.get("RG_BANKS", "data/banks")      # RG_BANKS / RG_A / RG_RESULTS select inputs/outputs
A_DIR = os.environ.get("RG_A", "results/matched")
RES = os.environ.get("RG_RESULTS", "results/main")
import copy
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.analysis import revision
from replaygate.analysis.experiments import AnalysisConfig, run_budget, truth_table
from replaygate.analysis.world import World
from replaygate.bank.store import Bank

ds = sys.argv[1]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(f"{BANKS}/bank_{ds}.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
mask = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=mask, pool_fractions=cfg.pool_fractions)
out = Path(f"{A_DIR}/{ds}")
out.mkdir(parents=True, exist_ok=True)
res = {k: [] for k in ("matched", "popcheck", "seqpower_positions", "seqpower_fwer", "seqpower_delay", "rtm_sim",
                       "budget_prop", "truth")}
for g_i, group in enumerate(bank.groups):
    t0 = time.time()
    rng = lambda j: np.random.default_rng([cfg.seed, g_i, 100 + j])  # noqa: E731  separate streams per analysis
    t = truth_table(world, group)
    t.insert(0, "group", group["name"]); t.insert(0, "mode", "t")
    res["truth"].append(t)
    res["matched"].append(revision.run_matched(world, group, cfg, rng(0)))
    res["popcheck"].append(revision.run_popcheck(world, group, cfg, rng(1)))
    for k, v in revision.run_seqpower(world, group, cfg, rng(2)).items():
        res[k].append(v)
    res["rtm_sim"].append(revision.run_rtm_sim(world, group, cfg, rng(3)))
    c2 = copy.deepcopy(cfg)
    c2.floor_grid = (0.0,)
    res["budget_prop"].append(run_budget(world, group, c2, rng(4)))
    print(f"{ds} {group['name']} done in {time.time() - t0:.0f}s", flush=True)
for k, v in res.items():
    pd.concat(v, ignore_index=True).to_csv(out / f"{k}.csv", index=False)
print("done", ds)
