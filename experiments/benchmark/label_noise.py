"""How often does the rule for harm call a model harmful when it is compared with itself?

The label of a transition is an estimate from the reference runs (seven per item on our dataset, six on the public ones).
Here both versions are the same configuration: two sets of reference runs are drawn from the failure rates of its items
(all stored runs), and the rule for harm is applied to their difference. Every "harmful" is then a false label.

  label_noise.csv   per dataset, and as the mean over all 85 pairs: how often the overall change exceeds 1 point, a
                    language 2 points, or one of the two (harmful), and the lowest and highest rate of one configuration

A real transition differs from this case: most changes lie far from the thresholds. The benchmark therefore also reports the
decision error on the transitions whose label is certain (data/benchmark/labels.csv).
Usage: python experiments/benchmark/label_noise.py"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.benchmark.world import DATASETS, EPS, EPS_LANG, load_world, releases, tag

OUT = Path(__file__).resolve().parents[2] / "results/benchmark"
DRAWS = 2000


def one(dataset: str) -> pd.DataFrame:
    w, rows = load_world(dataset), []
    runs, rate = len(w.pools.truth), w.f.mean(axis=2)
    for r in releases(w, "unchanged"):
        rng = np.random.default_rng([tag(dataset), r.base])
        p = rate[r.base]
        d = (rng.binomial(runs, p, (DRAWS, w.n)) - rng.binomial(runs, p, (DRAWS, w.n))) / runs
        overall = d @ w.w > EPS
        language = np.any([d[:, i] @ w.lang_w[l] > EPS_LANG for l, i in w.lang_items.items()], axis=0)
        rows.append({"dataset": dataset, "configuration": r.name, "items": w.n, "reference_runs": runs, "overall": overall.mean(),
                     "language": language.mean(), "harmful": (overall | language).mean()})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    with ProcessPoolExecutor(len(DATASETS)) as ex:
        D = pd.concat(ex.map(one, DATASETS), ignore_index=True)
    size = {"pairs": ("harmful", "size"), "items": ("items", "first"), "reference_runs": ("reference_runs", "first")}
    rate = {"overall": ("overall", "mean"), "language": ("language", "mean"), "harmful": ("harmful", "mean"),
            "lowest": ("harmful", "min"), "highest": ("harmful", "max")}
    T = D.groupby("dataset", sort=False).agg(**size, **rate).reset_index()
    T = pd.concat([T, D.assign(dataset="all").groupby("dataset").agg(**rate, pairs=("harmful", "size")).reset_index()])
    T.to_csv(OUT / "label_noise.csv", index=False, float_format="%.6g")
    print(T.round(3).to_string(index=False))
