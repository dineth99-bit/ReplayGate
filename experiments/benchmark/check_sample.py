"""Replay + check: where do its calls go, and does the split of the sample between languages matter?

  check_calls.csv    per dataset and budget: calls for the suite and for the sample, and the calls of each language in the sample
  check_sample.csv   scores of the gate with three splits of the sample, with the settings of the reference gates (200 and 100
                     replays): the released one (traffic share, at least 1/L before scaling), equal shares, traffic shares;
                     and the difference of each to the released one

Usage: python experiments/benchmark/check_sample.py [--jobs N]"""
import argparse
import importlib.util

import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.benchmark.tools import floor_allocation
from replaygate.benchmark.world import DATASETS, ROOT, Scenario, load_world, releases, tag
from replaygate.stats import wilson_interval

OUT, FILE, BUDGETS = ROOT / "results/benchmark", ROOT / "examples/replay_check.py", (250, 500, 1000, 2000, 4000, 8000)
SPLITS = {"replay + check": {}, "equal shares": {"floor": 1.0}, "traffic shares": {"floor": 0.0}}
SCORES = ("decision_error", "shipped_harm", "blocked_harmless", "shipped_hidden", "miss_nonen")


class Counted(Scenario):
    """A scenario that notes the size of every request. The gate asks for its suite first and for its sample last."""

    def draw(self, version, items, rng):
        self.requests.append(items)
        return super().draw(version, items, rng)


def calls() -> pd.DataFrame:
    spec = importlib.util.spec_from_file_location("replay_check", FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    gate, rows = module.ReplayCheck(), []
    for ds in DATASETS:
        w = load_world(ds)
        shares = floor_allocation(w.traffic, w.langs, 1 / len(w.langs))
        for i, r in enumerate(releases(w, "release")):
            for rep in range(5):
                sc = Counted(w, r, [0, tag(ds), tag("calls of replay + check"), i, rep])
                for b in BUDGETS:
                    sc.requests = []
                    gate.decide(sc.context(gate.name, 0.05, b))
                    *suite, old, new = sc.requests                      # the last two requests are the sample, old and new version
                    language = np.asarray(w.lang_of)[new]
                    rows.append({"dataset": ds, "budget": b, "suite": sum(map(len, suite)), "sample": len(old) + len(new),
                                 **{f"sample_{l}": 2 * int((np.asarray([w.langs[k] for k in language]) == l).sum() if np.issubdtype(language.dtype, np.integer)
                                                          else (language == l).sum()) for l in w.langs},
                                 **{f"share_{l}": s for l, s in zip(w.langs, shares)}})
    return pd.DataFrame(rows).groupby(["dataset", "budget"], sort=False).mean().reset_index()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=0)
    a = ap.parse_args()
    C = calls()
    C.to_csv(OUT / "check_calls.csv", index=False, float_format="%.6g")
    print(C.round(2).to_string(index=False))
    gates = [{"gate": f"{FILE}:ReplayCheck", "label": k, "params": p} for k, p in SPLITS.items()]
    D = run_decisions(Settings(gates=gates, n_release=200, n_unchanged=100, jobs=a.jobs), [{"traffic": "english-80", "budgets": BUDGETS}], log=lambda *_: None)
    sc, rows = Scorer(load_labels()), []
    for b in BUDGETS:
        x = {g: D[(D["gate"] == g) & (D["budget"] == b)] for g in SPLITS}
        d = {g: sc.draws(sc.align(v[v["kind"] == "release"])) for g, v in x.items()}
        for g, v in x.items():
            same = v[v["kind"] == "unchanged"]
            k, n = int(same["blocks"].sum()), int(same["n"].sum())
            row = {"split": g, "budget": b, "false_block": k / n, "false_block_lo": wilson_interval(k, n)[0], "false_block_hi": wilson_interval(k, n)[1]}
            for s in SCORES:
                e = d[g][s] - d["replay + check"][s]
                row[s], (row[f"{s}_lo"], row[f"{s}_hi"]) = float(d[g][s][0]), interval(d[g][s])
                row[f"{s}_diff"], (row[f"{s}_diff_lo"], row[f"{s}_diff_hi"]) = float(e[0]), interval(e)
            rows.append(row)
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "check_sample.csv", index=False, float_format="%.6g")
    print(T[["split", "budget", "false_block", "decision_error", "decision_error_diff", "decision_error_diff_lo", "decision_error_diff_hi", "shipped_harm",
             "blocked_harmless", "shipped_hidden"]].round(3).to_string(index=False))
