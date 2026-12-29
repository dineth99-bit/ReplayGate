"""Do the results at large budgets hold when the bank does not run out of new responses?

The gate pool holds two runs per item on a public dataset, so many calls of a large budget return a response that the gate has
seen. For 52 of the 82 transitions on public datasets, 24 later runs per item exist in every language and for both versions
(data/banks/bank_validation.npz, new seeds). Here the gates draw from these runs instead. The same transitions are also
replayed with the usual gate pool. Suites, labels and all settings are the same; the labels rest on the reference runs alone.

  later_runs.csv              per pool (stored, later), gate and budget: false-block rate and scores with intervals
  later_runs_differences.csv  per gate and budget: later minus stored; and in each pool the difference to stratified

The transitions with later runs are not a random part: the runs were collected where a label was close to a threshold.
Compare the two pools, not the levels with the main table.
Usage: python experiments/benchmark/later_runs.py [--jobs N]"""
import argparse

import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.benchmark.world import NEW_RUNS, ROOT, load_later_world, releases
from replaygate.stats import wilson_interval

OUT, PUBLIC, BUDGETS = ROOT / "results/benchmark", ("belebele", "mgsm", "global_mmlu", "xquad"), (250, 1000, 4000, 8000)
CHECK, FIXED = str(ROOT / "examples/replay_check.py") + ":ReplayCheck", str(ROOT / "examples/fixed_questions.py") + ":FixedQuestions"
ARM = NEW_RUNS // 2       # the fixed-questions gate has to know the smallest pool of an arm: an unchanged pair shares the 24 runs
GATES = ["replay", {"gate": "replay", "label": "replay x3", "params": {"repeats": 3}}, "representative", "balanced", "per-language",
         "language+recurrence", "stratified", CHECK]
SCORES = ("decision_error", "shipped_harm", "blocked_harmless")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=0)
    a = ap.parse_args()
    plan, D = [{"traffic": "english-80", "budgets": BUDGETS}], {}
    for pool, later in (("stored", False), ("later", True)):
        fixed = {"gate": FIXED, "label": "fixed questions", "params": {"stored": ARM if later else 2}}
        D[pool] = run_decisions(Settings(gates=[*GATES, fixed], datasets=PUBLIC, later_runs=later, n_release=200, n_unchanged=100, jobs=a.jobs), plan,
                                log=lambda *_: None)
    keep = {(ds, r.kind, r.name) for ds in PUBLIC for kind in ("release", "unchanged") for r in releases(load_later_world(ds), kind)}
    D = {k: d[[x in keep for x in zip(d["dataset"], d["kind"], d["pair"])]] for k, d in D.items()}
    L = load_labels(PUBLIC)
    L = L[[(ds, "release", p) in keep for ds, p in zip(L["dataset"], L["pair"])]]
    sc, draws, rows = Scorer(L), {}, []
    for pool, d in D.items():
        for (g, b), x in d.groupby(["gate", "budget"]):
            same = x[x["kind"] == "unchanged"]
            k, n = int(same["blocks"].sum()), int(same["n"].sum())
            draws[pool, g, b] = sc.draws(sc.align(x[x["kind"] == "release"]))
            row = {"pool": pool, "gate": g, "budget": b, "false_block": k / n, "false_block_lo": wilson_interval(k, n)[0], "false_block_hi": wilson_interval(k, n)[1],
                   "transitions": len(L), "harmful": int(sc.m["harmful"].sum()), "unchanged_pairs": int(same["pair"].size)}
            for s in SCORES:
                v = draws[pool, g, b][s]
                row[s], (row[f"{s}_lo"], row[f"{s}_hi"]) = float(v[0]), interval(v)
            rows.append(row)
    T, diffs = pd.DataFrame(rows), []
    for g in T["gate"].unique():
        for b in BUDGETS:
            for what, x, y in (("later minus stored", ("later", g, b), ("stored", g, b)),
                               *((f"minus stratified, {p}", (p, g, b), (p, "stratified", b)) for p in D)):
                for s in SCORES:
                    v = draws[x][s] - draws[y][s]
                    lo, hi = interval(v)
                    diffs.append({"gate": g, "budget": b, "what": what, "score": s, "diff": float(v[0]), "lo": lo, "hi": hi})
    F = pd.DataFrame(diffs)
    T.to_csv(OUT / "later_runs.csv", index=False, float_format="%.6g")
    F.to_csv(OUT / "later_runs_differences.csv", index=False, float_format="%.6g")
    print(T[["pool", "transitions", "harmful", "unchanged_pairs"]].drop_duplicates().to_string(index=False))
    print(T.pivot_table(index="gate", columns=["budget", "pool"], values=["decision_error"], sort=False).mul(100).round(1).to_string())
    print(T.pivot_table(index="gate", columns=["budget", "pool"], values=["false_block"], sort=False).mul(100).round(1).to_string())
    x = F[(F["score"] == "decision_error") & F["budget"].isin([1000, 4000])]
    print(x.assign(v=[f"{100 * d:.1f} [{100 * lo:.1f}, {100 * hi:.1f}]" for d, lo, hi in zip(x["diff"], x["lo"], x["hi"])]).pivot(
        index="gate", columns=["budget", "what"], values="v").to_string())
