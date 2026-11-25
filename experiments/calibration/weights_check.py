"""Check: traffic mass of every language-task cell under the declared weights, per dataset (V2 banks,
primary exclusions). Each language's tasks must carry equal mass. Writes results/calibration/weights_check.csv."""
import numpy as np
import pandas as pd

from replaygate.analysis.experiments import AnalysisConfig
from replaygate.analysis.world import World
from replaygate.bank.store import Bank

cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
rows = []
for ds in ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]:
    b = Bank.load(f"data/banks/bank_{ds}.npz")
    b.fill_missing(np.random.default_rng(0))
    v = b.items["validated"].astype(object).ne(False).to_numpy()
    w = World(b, "t", cfg.traffic, item_mask=v, pool_fractions=cfg.pool_fractions)
    df = pd.DataFrame({"language": [w.langs[i] for i in w.lang_of], "task": w.task_of, "w": w.w})
    t = df.groupby(["language", "task"]).agg(mass=("w", "sum"), n_items=("w", "size")).reset_index().assign(dataset=ds)
    t["equal_within_language"] = t.groupby("language").mass.transform(lambda m: np.allclose(m, m.iloc[0]))
    rows.append(t)
R = pd.concat(rows)
from pathlib import Path  # noqa: E402
Path("results/calibration").mkdir(parents=True, exist_ok=True)
R.to_csv("results/calibration/weights_check.csv", index=False)
assert R.equal_within_language.all()
print(R.round(4).to_string(index=False))
