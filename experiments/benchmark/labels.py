"""How certain is the label of each transition? 95% intervals of its changes, overall and per language.

Two sources. The interval comes from a bootstrap over the items of a language and their reference runs. For the 207 labels
that were least certain in release 1.0.0 (data/protocol/VALIDATION_SET.json, fixed before the runs were collected) it comes
from 24 new runs per item instead (data/banks/bank_validation.npz). A change is

  a regression   if its interval lies above the threshold (1 point overall, 2 points in a language)
  an absence     if its interval lies at or below the threshold
  uncertain      otherwise

A transition has a certain label if at least one of its changes is a regression, or if all of them are absences.

  data/benchmark/labels.csv           one row per transition and change; read by replaygate/benchmark/metrics.py
  results/benchmark/label_check.csv   these labels: estimate from the reference runs and from the new runs (206 rows: one
                                      label belongs to a pair that is not part of the benchmark)

Usage: python experiments/benchmark/labels.py"""
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from replaygate.analysis.experiments import AnalysisConfig
from replaygate.analysis.extras import truth_uncertainty
from replaygate.benchmark.world import DATASETS, EPS, EPS_LANG, POOLS, ROOT, load_world

LABELS = json.loads((ROOT / "data/protocol/VALIDATION_SET.json").read_text())["labels"]


def bootstrap(a: np.ndarray, b: np.ndarray, w: np.ndarray, cells: list, rng, draws: int) -> np.ndarray:
    """Change from a to b (items x runs), over new samples of the items of each language and task and of their runs."""
    out, runs = np.empty(draws), a.shape[1]
    for k in range(draws):
        i = np.concatenate([rng.choice(c, size=len(c)) for c in cells])
        ra, rb = rng.integers(0, runs, (len(i), runs)), rng.integers(0, runs, (len(i), runs))
        d = np.take_along_axis(b[i], rb, 1).mean(axis=1) - np.take_along_axis(a[i], ra, 1).mean(axis=1)
        out[k] = w[i] @ d / w[i].sum()
    return out


def new_runs(dataset: str) -> dict[str, np.ndarray]:
    """Configuration -> outcomes of the 24 new runs on the used items (NaN where a language was not collected)."""
    w = load_world(dataset)
    z = np.load(ROOT / "data/banks/bank_validation.npz")
    used = w.bank.items["item_id"].isin(w.items["item_id"]).to_numpy()
    F = np.where(z[dataset] == 255, np.nan, z[dataset])[:, used]
    return dict(zip(json.loads(bytes(z["meta"]).decode())["configs"][dataset], F))


def validated(dataset: str) -> pd.DataFrame:
    """The labels with 24 new runs. Labels of single tasks ("placebo") only checked the procedure and are left out later."""
    w, new, rows = load_world(dataset), new_runs(dataset), []
    names, T = [c["name"] for c in w.bank.configs], w.pools.truth
    rng = np.random.default_rng([4044, DATASETS.index(dataset)])
    for lab in (x for x in LABELS if x["dataset"] == dataset):
        q, (a, b) = lab["quantity"], lab["pair"].split("->")
        if a not in names or b not in names:              # a prompt fix that is not part of the benchmark
            continue
        weight = w.w if q == "d_pop" else np.zeros(w.n)
        if q != "d_pop":
            weight = weight.copy()
            weight[w.lang_items[q[2:]]] = w.lang_w[q[2:]]
        if lab["task"]:
            weight = weight * (w.task_of == lab["task"])
        i = np.flatnonzero(weight > 0)
        weight = weight[i] / weight.sum()
        cell = pd.Series(list(zip(w.lang_of[i], w.task_of[i])))
        cells = list(cell.groupby(cell).indices.values())
        row = {"dataset": dataset, "pair": lab["pair"], "quantity": q, "task": lab["task"], "threshold": EPS if q == "d_pop" else EPS_LANG}
        old = [w.f[names.index(c)][np.ix_(i, T)].astype(float) for c in (a, b)]
        for name, (x, y), draws in (("reference", old, 300), ("new", [new[c][i] for c in (a, b)], 1000)):
            assert not np.isnan(x).any() and not np.isnan(y).any(), (lab, name)
            row[name] = float(weight @ (y.mean(axis=1) - x.mean(axis=1)))
            row[f"{name}_lo"], row[f"{name}_hi"] = np.quantile(bootstrap(x, y, weight, cells, rng, draws), [0.025, 0.975])
        rows.append(row)
    return pd.DataFrame(rows)


def intervals(dataset: str) -> pd.DataFrame:
    w = load_world(dataset)
    used = w.bank.items["item_id"].isin(w.items["item_id"]).to_numpy()
    t = truth_uncertainty(w.bank, AnalysisConfig(pool_fractions=POOLS), 1000, 0, used, resample="items_runs")
    return t[t["mode"] == "t"].assign(dataset=dataset)


if __name__ == "__main__":
    with ProcessPoolExecutor(2 * len(DATASETS)) as ex:
        checked, boot = ex.map(validated, DATASETS), ex.map(intervals, DATASETS)
        C, B = pd.concat(checked, ignore_index=True), pd.concat(boot, ignore_index=True)
    C.to_csv(ROOT / "results/benchmark/label_check.csv", index=False, float_format="%.6g")
    new = C[C["task"].isna()].drop_duplicates(["dataset", "pair", "quantity"]).set_index(["dataset", "pair", "quantity"])
    rows = []
    for r in B.itertuples():
        key, limit = (r.dataset, r.pair, r.quantity), EPS if r.quantity == "d_pop" else EPS_LANG
        lo, hi, source = (new.loc[key, "new_lo"], new.loc[key, "new_hi"], "24 new runs") if key in new.index else (r.ci_low, r.ci_high, "items+runs bootstrap")
        rows.append({"dataset": r.dataset, "pair": r.pair, "quantity": r.quantity, "estimate": r.estimate, "ci_low": lo, "ci_high": hi,
                     "source": source, "class": "regression" if lo > limit else "absence" if hi <= limit else "uncertain"})
    L = pd.DataFrame(rows)
    L.to_csv(ROOT / "data/benchmark/labels.csv", index=False)
    print(L.assign(kind=np.where(L["quantity"] == "d_pop", "overall", "language")).groupby(["kind", "class"]).size().unstack(fill_value=0))
    c = C[C["task"].isna()]
    print(f"{len(c)} labels with new runs; same side of the threshold: {((c['reference'] > c['threshold']) == (c['new'] > c['threshold'])).mean():.3f}")
