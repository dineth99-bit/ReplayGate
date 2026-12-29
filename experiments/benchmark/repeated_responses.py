"""How many different stored responses does a decision see, and how many of its calls return one that it has seen before?

The bank holds three gate runs per item and version on our dataset and two on the public datasets. A call returns one of
them at random, so at large budgets some calls return a stored response again. Such a call brings nothing new.

  repeated_responses.csv   per pool of runs, dataset, gate and budget: the stored gate responses of a pair of versions (all items,
                           both versions), the calls of a decision, and the share of its calls that repeat a response

Usage: python experiments/benchmark/repeated_responses.py"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.benchmark import gates  # noqa: F401  (registers the reference gates)
from replaygate.benchmark.api import make_gate
from replaygate.benchmark.world import DATASETS, ROOT, Scenario, load_later_world, load_world, releases, tag

OUT = ROOT / "results/benchmark"
CHECK = str(ROOT / "examples/replay_check.py") + ":ReplayCheck"
GATES = ["replay", {"gate": "replay", "label": "replay x3", "params": {"repeats": 3}}, "representative", "balanced", "per-language",
         "language+recurrence", "stratified", CHECK]
WORLDS = {"stored": load_world, "later": load_later_world}          # the usual gate pool; 24 later runs per item (later_runs.py)
BUDGETS, REPLICATES = (250, 500, 1000, 2000, 4000, 8000), 10


class Counted(Scenario):
    """A scenario that notes which stored response every call returned."""

    def draw(self, version, items, rng):
        runs = self.runs[version]
        pick = runs[rng.integers(0, len(runs), size=len(items))]
        self.seen.append(np.stack([np.full(len(items), self.config[version]), items, pick], axis=1))
        return self.world.f[self.config[version], items, pick].astype(bool)


def one(job: tuple[str, str, int]) -> list[dict]:
    pool, dataset, index = job
    w = WORLDS[pool](dataset)
    r, rows = releases(w, "release")[index], []
    for rep in range(REPLICATES):
        sc = Counted(w, r, [0, tag(dataset), tag("repeated responses"), index, rep])
        for b in BUDGETS:
            for label, gate in map(make_gate, GATES):
                sc.seen = []
                ctx = sc.context(label, 0.05, b)
                gate.decide(ctx)
                seen = np.concatenate(sc.seen) if sc.seen else np.zeros((0, 3))
                rows.append({"pool": pool, "dataset": dataset, "gate": label, "budget": b, "calls": ctx.calls, "different": len(np.unique(seen, axis=0))})
    return rows


if __name__ == "__main__":
    jobs = [(pool, ds, i) for pool, load in WORLDS.items() for ds in DATASETS for i in range(len(releases(load(ds), "release")))]
    with ProcessPoolExecutor(32) as ex:
        D = pd.DataFrame([x for part in ex.map(one, jobs) for x in part])
    D["repeated"] = 1 - D["different"] / D["calls"].clip(lower=1)
    T = D.groupby(["pool", "dataset", "gate", "budget"], sort=False)[["calls", "different", "repeated"]].mean().reset_index()
    T.insert(2, "stored", [2 * WORLDS[p](ds).n * len(WORLDS[p](ds).pools.gate) for p, ds in zip(T["pool"], T["dataset"])])
    T.to_csv(OUT / "repeated_responses.csv", index=False, float_format="%.6g")
    print(T.pivot_table(index=["pool", "dataset", "gate"], columns="budget", values="repeated", sort=False).round(3).to_string())
