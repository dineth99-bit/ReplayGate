"""E1: replication with independently generated gate outcomes on our benchmark.
The world is the V2 bank exactly as in experiments/main/run_matched.py (mode t, primary exclusions, pools 0.25/0.375/0.375,
truth-only runs from 8), except that the gate pool (stored runs 2-4) is replaced by the three fresh runs 12-14
from data/raw/fresh_ours*.sqlite. Select and truth pools, labels, seeds and replicate design are unchanged: the
random streams are those of run_phaseA.py / run_phaseA2.py, so suites, sampled items and run positions are the
same draws and only the gate outcomes differ. Only groups whose configurations all have complete fresh runs are run.
Writes results/fresh_runs/{matched,ablation,rtm_sim,rtm_pred_stored}.csv and coverage.json.
Usage: .venv/bin/python experiments/fresh_runs/run.py"""
import json
import os
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from replaygate.analysis import revision  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig, _pairs, rtm_table  # noqa: E402
from replaygate.analysis.world import Pools, World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402

FRESH_RUNS = (12, 13, 14)
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load("data/banks/bank_ours.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
names = [c["name"] for c in bank.configs]
iid = {k: i for i, k in enumerate(bank.items["item_id"])}
F = np.full((len(names), len(iid), len(FRESH_RUNS)), 255, dtype=np.uint8)
for db in sorted(Path("data/raw").glob("fresh_ours*.sqlite")):
    for cfg_name, item, run, fail in sqlite3.connect(db).execute(
            "SELECT config, item_id, run, fail FROM runs WHERE temp > 0 AND run IN (12, 13, 14)"):
        if cfg_name in names and item in iid:
            F[names.index(cfg_name), iid[item], FRESH_RUNS.index(run)] = fail
if os.environ.get("RG_FAKE_FRESH"):   # pipeline test only: the stored gate runs stand in for fresh runs
    F = bank.fails["t"][:, :, [2, 3, 4]].copy()
complete = {n: bool((F[i] != 255).all()) for i, n in enumerate(names)}
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
stored_pools = world.pools
assert list(stored_pools.gate) == [2, 3, 4] and list(stored_pools.select) == [0, 1], stored_pools
stored_rtm = []
for group in bank.groups:
    t = rtm_table(world, group, cfg.n_prod)
    stored_rtm.append(t)
n_stored = world.f.shape[2]
world.f = np.concatenate([world.f, F[:, valid, :]], axis=2)
world.pools = Pools(stored_pools.select, np.arange(n_stored, n_stored + len(FRESH_RUNS)), stored_pools.truth, False)
world._p_cache = {}

out = Path(os.environ.get("RG_FRESH_OUT", "results/fresh_runs"))
out.mkdir(parents=True, exist_ok=True)
res = {"matched": [], "ablation": [], "rtm_sim": []}
done_groups = []
ONLY = os.environ.get("RG_GROUPS")
for g_i, group in enumerate(bank.groups):
    if ONLY and group["name"] not in ONLY.split(","):
        continue
    members = [group["baseline"], *group["candidates"]]
    if not all(complete.get(m, False) for m in members):
        print("skip", group["name"], [m for m in members if not complete.get(m, False)], flush=True)
        continue
    rngA = lambda j: np.random.default_rng([cfg.seed, g_i, 100 + j])  # noqa: E731  streams of run_phaseA.py
    res["matched"].append(revision.run_matched(world, group, cfg, rngA(0)))
    res["rtm_sim"].append(revision.run_rtm_sim(world, group, cfg, rngA(3)))
    res["ablation"].append(revision.run_ablation(world, group, cfg, np.random.default_rng([cfg.seed, g_i, 200])))
    done_groups.append(group["name"])
    print("done", group["name"], flush=True)
for k, v in res.items():
    if v:
        pd.concat(v, ignore_index=True).to_csv(out / f"{k}.csv", index=False)
pd.concat(stored_rtm, ignore_index=True).to_csv(out / "rtm_pred_stored.csv", index=False)
json.dump({"complete_configs": complete, "groups": done_groups, "fresh_runs": FRESH_RUNS},
          open(out / "coverage.json", "w"), indent=1)
print("groups", done_groups)
