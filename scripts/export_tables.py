"""Export the outcome bank as open tables, for use without this package.

  data/tables/outcomes.parquet     one row per graded response: dataset, configuration, item, run, pool, wrong, parsed, ...
  data/tables/items.csv            one row per item: dataset, language, task, case, traffic weight, whether it is used
  data/tables/release_pairs.csv    one row per release pair: versions, kind of change, true change overall and per language
  data/tables/split_manifest.csv   which runs of each dataset belong to the select, gate and truth pools
Needs pyarrow for the parquet file. Usage: python scripts/export_tables.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.bank.store import MISSING, Bank
from replaygate.benchmark.world import DATASETS, load_world, release_table

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/tables"
OUT.mkdir(parents=True, exist_ok=True)
outcomes, items, splits = [], [], []
for ds in DATASETS:
    bank, world = Bank.load(ROOT / f"data/banks/bank_{ds}.npz"), load_world(ds)
    pools = {"select": world.pools.select, "gate": world.pools.gate, "truth": world.pools.truth}
    pool_of = {int(r): p for p, rs in pools.items() for r in rs}
    splits += [{"dataset": ds, "temperature": bank.temperatures["t"], "run": r, "pool": p} for r, p in sorted(pool_of.items())]
    used = bank.items["validated"].astype(object).ne(False).to_numpy()
    weight = np.zeros(len(used))
    weight[used] = world.w
    items.append(bank.items[["item_id", "case_id", "language", "task", "answer_type"]].assign(
        dataset=ds, category=bank.items["invariant"], used=used, traffic_weight=weight))
    names = np.array([c["name"] for c in bank.configs])
    for mode in bank.modes:
        F = bank.fails[mode]
        c, i, r = np.nonzero(F != MISSING)
        outcomes.append(pd.DataFrame({
            "dataset": ds, "configuration": names[c], "item_id": bank.items["item_id"].to_numpy()[i],
            "language": bank.items["language"].to_numpy()[i], "temperature": np.float32(bank.temperatures[mode]), "run": r.astype(np.int8),
            "pool": [pool_of[x] for x in r] if mode == "t" else "greedy", "wrong": F[c, i, r].astype(bool),
            "parsed": bank.parsed[mode][c, i, r].astype(bool)}))
O = pd.concat(outcomes, ignore_index=True)
for col in ("dataset", "configuration", "language", "pool"):
    O[col] = O[col].astype("category")
O.to_parquet(OUT / "outcomes.parquet", index=False, compression="zstd")
I = pd.concat(items, ignore_index=True)[["dataset", "item_id", "case_id", "language", "task", "category", "answer_type", "used", "traffic_weight"]]
I.to_csv(OUT / "items.csv", index=False, float_format="%.8g")
release_table().to_csv(OUT / "release_pairs.csv", index=False, float_format="%.6g")
pd.DataFrame(splits).to_csv(OUT / "split_manifest.csv", index=False)
print(f"{len(O):,} outcomes, {len(I):,} items, {len(O) and O['configuration'].nunique()} configurations")
for f in sorted(OUT.iterdir()):
    print(f"  {f.name}: {f.stat().st_size / 1e6:.2f} MB")
