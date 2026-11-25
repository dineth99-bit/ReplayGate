"""Runner: curation vs suite size on the V2 banks (declared weights), mode t, primary exclusions,
pool fractions 0.25/0.375/0.375, as experiments/robustness/run_offline.py. Writes results/curation/<ds>/curation_vs_size.csv.
Usage: .venv/bin/python experiments/curation/run.py <dataset>"""
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from replaygate.analysis import curation as p5lib  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402

ds = sys.argv[1]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(f"data/banks/bank_{ds}.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
out = Path(f"results/curation/{ds}")
out.mkdir(parents=True, exist_ok=True)
res = []
for g_i, group in enumerate(bank.groups):
    t0 = time.time()
    res.append(p5lib.run_curation_vs_size(world, group, cfg, np.random.default_rng([cfg.seed, g_i, 500])))
    print(f"{ds} {group['name']} done in {time.time() - t0:.0f}s", flush=True)
pd.concat(res, ignore_index=True).to_csv(out / "curation_vs_size.csv", index=False)
print("done", ds)
