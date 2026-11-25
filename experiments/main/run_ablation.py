"""Follow-up analyses (A2 ablation, detection rules) on the Phase 8 banks, mode t.
Writes results/matched/<ds>/{ablation,detection}.csv. Usage: python experiments/main/run_ablation.py <dataset>"""
import os
BANKS = os.environ.get("RG_BANKS", "data/banks")      # RG_BANKS / RG_A / RG_RESULTS select inputs/outputs
A_DIR = os.environ.get("RG_A", "results/matched")
RES = os.environ.get("RG_RESULTS", "results/main")
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.analysis import revision
from replaygate.analysis.experiments import AnalysisConfig
from replaygate.analysis.world import World
from replaygate.bank.store import Bank

ds = sys.argv[1]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(f"{BANKS}/bank_{ds}.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
mask = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=mask, pool_fractions=cfg.pool_fractions)
out = Path(f"{A_DIR}/{ds}")
ab, de = [], []
for g_i, group in enumerate(bank.groups):
    ab.append(revision.run_ablation(world, group, cfg, np.random.default_rng([cfg.seed, g_i, 200])))
    de.append(revision.run_detection(world, group, cfg, np.random.default_rng([cfg.seed, g_i, 201])))
    print(ds, group["name"], "done", flush=True)
pd.concat(ab, ignore_index=True).to_csv(out / "ablation.csv", index=False)
pd.concat(de, ignore_index=True).to_csv(out / "detection.csv", index=False)
print("done", ds)
