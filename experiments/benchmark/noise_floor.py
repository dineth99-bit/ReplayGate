"""How low can the decision error of a gate be? The labels are estimates, so even a perfect gate disagrees with some of them.
The values below are estimates for this bank. None of them is a lower bound for every gate.

  noise_floor.csv   the decision error against the released labels of
    separate runs    the rule for harm applied to all runs that are not reference runs (five per item on our dataset, four on
                     the public ones): labels of the same kind, from other responses
    all gate runs    the rule for harm applied to every response that a gate can ever see (three or two per item and version, on all
                     items), without a call budget
    true classes     simulated: the true failure rates are set to those of all stored runs, labels are drawn from as many runs as
                     the reference has, and a gate that knows the true class of every transition is scored against them (mean and
                     95% range of 1,000 draws)

The first two have bootstrap intervals over candidate configurations. Usage: python experiments/benchmark/noise_floor.py"""
import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.world import DATASETS, EPS, EPS_LANG, ROOT, load_world, releases, tag

OUT, DRAWS = ROOT / "results/benchmark", 1000


def harmful(w, rate: np.ndarray, pairs: list) -> np.ndarray:
    """The rule for harm for every transition. rate: failure rate per configuration and item, estimated from some runs."""
    base, cand = (np.array([getattr(r, k) for r in pairs]) for k in ("base", "cand"))
    d = rate[cand] - rate[base]
    language = np.stack([d[:, i] @ w.lang_w[l] for l, i in w.lang_items.items()], axis=1)
    return (d @ w.w > EPS + 1e-12) | (language > EPS_LANG + 1e-12).any(axis=1)


if __name__ == "__main__":
    L = load_labels()
    sc = Scorer(L)
    blocks = {"separate runs": [], "all gate runs": []}
    known, drawn = [], []
    for ds in DATASETS:
        w = load_world(ds)
        pairs = releases(w, "release")
        assert list(L.loc[L["dataset"] == ds, "pair"]) == [r.name for r in pairs]
        assert (harmful(w, w.f[:, :, w.pools.truth].mean(axis=2), pairs) == L.loc[L["dataset"] == ds, "harmful"]).all()
        other = np.setdiff1d(np.arange(w.f.shape[2]), w.pools.truth)
        blocks["separate runs"].append(harmful(w, w.f[:, :, other].mean(axis=2), pairs))
        blocks["all gate runs"].append(harmful(w, w.f[:, :, w.pools.gate].mean(axis=2), pairs))
        p, m, rng = w.f.mean(axis=2), len(w.pools.truth), np.random.default_rng([tag("noise floor"), tag(ds)])
        known.append(harmful(w, p, pairs))
        drawn.append(np.stack([harmful(w, rng.binomial(m, p) / m, pairs) for _ in range(DRAWS)]))
    rows = []
    for name, x in blocks.items():
        d = sc.draws(np.concatenate(x).astype(float))
        rows.append({"labels": name, **{k: v for s in ("decision_error", "shipped_harm", "blocked_harmless", "decision_error_certified")
                                        for k, v in ((s, float(d[s][0])), (f"{s}_lo", interval(d[s])[0]), (f"{s}_hi", interval(d[s])[1]))},
                     "different": int((np.concatenate(x) != sc.m["harmful"]).sum())})
    truth, y = np.concatenate(known), np.concatenate(drawn, axis=1)
    ship, block = (y & ~truth).sum(axis=1) / y.sum(axis=1), (~y & truth).sum(axis=1) / (~y).sum(axis=1)
    row = {"labels": "true classes", "different": float((y != truth).sum(axis=1).mean())}
    for s, v in (("decision_error", (ship + block) / 2), ("shipped_harm", ship), ("blocked_harmless", block)):
        row[s], (row[f"{s}_lo"], row[f"{s}_hi"]) = v.mean(), np.quantile(v, [0.025, 0.975])
    T = pd.DataFrame([*rows, row])
    T.to_csv(OUT / "noise_floor.csv", index=False, float_format="%.6g")
    print(T.round(3).T.to_string())
