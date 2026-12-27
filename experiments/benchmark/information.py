"""Why does replay need so few calls, and why does it block harmless transitions? Compares what one paired run (one call per
version) tells a gate when its item comes from the replay suite, from the balanced test set, or from traffic.

For every transition and every source of items, information.csv gives the share of paired runs in which exactly one version
fails (only these move a paired test), the expected change on these items next to the reference estimate of the change for users, and the
number of paired runs that a one-sided test at 5% needs for 80% power (infinite if the expected change is not a
worsening). Failure rates come from all runs that did not select the suites. Suites are averaged over 50 draws.
Usage: python experiments/benchmark/information.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm

from replaygate.benchmark.world import DATASETS, Scenario, load_world, release_table, releases, tag

OUT = Path(__file__).resolve().parents[2] / "results/benchmark"
Z = norm.ppf(0.95) + norm.ppf(0.80)
T = release_table().set_index(["dataset", "pair"])
rows = []
for ds in DATASETS:
    w = load_world(ds)
    rate = w.f[:, :, np.setdiff1d(np.arange(w.f.shape[2]), w.pools.select)].mean(axis=2)
    size = np.bincount(w.lang_of)
    for i, r in enumerate(releases(w, "release")):
        a, b = rate[r.base], rate[r.cand]
        one, change = a * (1 - b) + b * (1 - a), b - a            # per item: exactly one version fails; expected change
        suites = [Scenario(w, r, [0, tag(ds), 7, i, k]).suite("fixed").items for k in range(50)]
        weights = {"replay suite": np.mean([np.bincount(s, minlength=w.n) / len(s) for s in suites], axis=0),
                   "balanced test set": 1 / size[w.lang_of] / len(size), "traffic sample": w.w}
        for source, q in weights.items():
            m, v = q @ change, q @ one - (q @ change) ** 2
            t = T.loc[(ds, r.name)]
            rows.append({"dataset": ds, "pair": r.name, "harmful": bool(t["harmful"]), "true_change": t["d_pop"], "source": source,
                         "one_fails": q @ one, "change": m, "pairs_for_80_power": (Z * np.sqrt(v) / m) ** 2 if m > 0 else np.inf})
D = pd.DataFrame(rows)
D.to_csv(OUT / "information.csv", index=False, float_format="%.6g")
for name, H in (("harmful", D[D["harmful"]]), ("harmless", D[~D["harmful"]]), ("better by more than 1 point", D[D["true_change"] < -0.01])):
    print(name)
    print(H.groupby("source", sort=False).agg(releases=("pair", "size"), one_fails=("one_fails", "mean"), change=("change", "mean"),
                                              looks_worse=("change", lambda x: float((x > 0).mean())),
                                              median_pairs=("pairs_for_80_power", "median"),
                                              never=("pairs_for_80_power", lambda x: float(np.isinf(x).mean()))).round(3).to_string())
