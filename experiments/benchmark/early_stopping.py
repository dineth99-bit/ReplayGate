"""A gate that may stop early (examples/early_stopping.py): what does it save, and what does it cost?

  early_stopping.csv   scores of the gate, of the same tests with one look at the end, of `balanced` (one test for all languages, one look)
                       and of a gate that looks after every batch with an ordinary test; and the calls they use on harmful transitions,
                       harmless transitions and unchanged pairs

Usage: python experiments/benchmark/early_stopping.py [--jobs N]"""
import argparse

import numpy as np
import pandas as pd

from replaygate.benchmark import Gate
from replaygate.benchmark.metrics import differences, load_labels, score_table
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.benchmark.world import ROOT
from replaygate.stats import mcnemar_pvalue_worse

OUT, FILE, BUDGETS = ROOT / "results/benchmark", ROOT / "examples/early_stopping.py", (250, 500, 1000, 2000, 4000)


class Peeking(Gate):
    """The mistake that anytime-valid tests avoid: an exact McNemar test for a fixed sample, read after every batch of 100 calls."""
    name = "peeking"

    def decide(self, ctx):
        order = [ctx.rng.permutation(ctx.items(l)) for l in ctx.languages]
        turn = np.concatenate([np.arange(len(o)) for o in order])
        queue = np.concatenate(order)[np.lexsort((ctx.rng.random(len(turn)), turn))][: ctx.pairs_left(2000)]
        worse = better = 0
        for start in range(0, len(queue), 50):
            base, cand = ctx.run_pair(queue[start: start + 50])
            worse, better = worse + int((cand & ~base).sum()), better + int((base & ~cand).sum())
            if mcnemar_pvalue_worse(worse, better) <= ctx.alpha:
                return True
        return False


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=0)
    a = ap.parse_args()
    gate = f"{FILE}:EarlyStopping"
    gates = [gate, {"gate": gate, "label": "one look", "params": {"stop": False}}, "balanced", f"{ROOT / 'experiments/benchmark/early_stopping.py'}:Peeking"]
    D = run_decisions(Settings(gates=gates, n_release=200, n_unchanged=100, jobs=a.jobs), [{"traffic": "english-80", "budgets": BUDGETS}], log=lambda *_: None)
    L = load_labels()
    T = score_table(D, {"english-80": L})
    x = D.merge(L[["dataset", "pair", "harmful"]], on=["dataset", "pair"], how="left")
    x["what"] = x["harmful"].map({True: "calls_harmful", False: "calls_harmless"}).fillna("calls_unchanged")
    T = T.merge(x.pivot_table(index=["gate", "budget"], columns="what", values="calls").reset_index(), on=["gate", "budget"])
    d = differences(D, L, [((g, b), ("one look", b)) for g in ("early stopping",) for b in BUDGETS])
    d = d[d["score"] == "decision_error"].rename(columns={"first": "gate", "first_budget": "budget", "diff": "minus_one_look", "lo": "minus_one_look_lo", "hi": "minus_one_look_hi"})
    T = T.merge(d[["gate", "budget", "minus_one_look", "minus_one_look_lo", "minus_one_look_hi"]], on=["gate", "budget"], how="left")
    T.to_csv(OUT / "early_stopping.csv", index=False, float_format="%.6g")
    print(T[["gate", "budget", "false_block", "false_block_hi", "decision_error", "shipped_harm", "blocked_harmless", "shipped_hidden", "calls_harmful",
             "calls_harmless", "calls_unchanged", "minus_one_look"]].sort_values(["budget", "gate"]).round(3).to_string(index=False))
