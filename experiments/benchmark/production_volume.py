"""How many graded production answers does a replay suite need?

A replay suite holds failures that were found in production. The benchmark simulates this with 4,000 production answers whose
correctness is known, and this work is not part of the calls that it counts. Here the number of answers varies.

  production_volume.csv   scores of the gates that use a suite, for 250 to 40,000 graded production answers with at most 300 tests, and for
                          40,000 answers with at most 5,000 tests; the size of the suite, the calls for its verification, and the
                          difference to the best gate that needs no suite (from results/benchmark/decisions.csv)

The rows with 4,000 answers use the settings and random numbers of the reference run. Usage: python experiments/benchmark/production_volume.py [--jobs N]"""
import argparse
import os
from concurrent.futures import ProcessPoolExecutor

import pandas as pd

from replaygate.benchmark.api import make_gate
from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.runner import KINDS, decide
from replaygate.benchmark.world import DATASETS, N_QUERIES, ROOT, SUITE_SIZE, Scenario, load_world, releases, tag, traffic_mix, with_mix
from replaygate.stats import wilson_interval

OUT, BUDGETS, MIX = ROOT / "results/benchmark", (250, 1000, 4000), "english-80"
VOLUMES = [(q, SUITE_SIZE) for q in (250, 500, 1000, 2000, N_QUERIES, 10000, 40000)] + [(40000, 5000)]
GATES = ["replay", {"gate": "replay", "label": "replay x3", "params": {"repeats": 3}}, "language+recurrence", "stratified",
         f"{ROOT / 'examples/replay_check.py'}:ReplayCheck"]
NO_SUITE = ("representative", "balanced", "per-language")
SCORES = ("decision_error", "shipped_harm", "blocked_harmless", "shipped_hidden")


def one(task: tuple) -> list[dict]:
    ds, kind, i, n = task
    w = with_mix(load_world(ds), traffic_mix(0.80))
    rel, gates, rows = releases(w, kind)[i], [make_gate(g) for g in GATES], []
    for answers, size in VOLUMES:
        blocks, tests, checks = {(g, b): 0 for g, _ in gates for b in BUDGETS}, 0, 0
        for rep in range(n):
            sc = Scenario(w, rel, [0, tag(ds), tag(MIX), KINDS.index(kind), i, rep], answers, size)
            for g, gate in gates:
                for b in BUDGETS:
                    blocks[(g, b)] += decide(gate, sc.context(g, 0.05, b))[0]
            tests, checks = tests + len(sc.suite("fixed")), checks + sc.setup_calls["fixed"]
        rows += [{"answers": answers, "largest_suite": size, "dataset": ds, "kind": kind, "pair": rel.name, "gate": g, "budget": b, "blocks": k, "n": n,
                  "tests": tests / n, "setup_calls": checks / n} for (g, b), k in blocks.items()]
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=0)
    a = ap.parse_args()
    tasks = [(ds, kind, i, n) for ds in DATASETS for kind, n in zip(KINDS, (100, 200)) for i in range(len(releases(load_world(ds), kind)))]
    with ProcessPoolExecutor(a.jobs or max(1, (os.cpu_count() or 2) - 2)) as ex:
        D = pd.DataFrame([r for rows in ex.map(one, tasks) for r in rows])
    ref = pd.read_csv(OUT / "decisions.csv").query("traffic == @MIX and kind == 'release'")
    same = D[(D["answers"] == N_QUERIES) & (D["kind"] == "release") & D["gate"].isin(ref["gate"])].merge(ref, on=["dataset", "pair", "gate", "budget"], suffixes=("", "_ref"))
    assert len(same) and (same["blocks"] == same["blocks_ref"]).all(), "4,000 answers must give the decisions of the reference run"
    sc, rows = Scorer(load_labels()), []
    for b in BUDGETS:
        plain = {g: sc.draws(sc.align(ref[(ref["gate"] == g) & (ref["budget"] == b)])) for g in NO_SUITE}
        best = min(plain, key=lambda g: plain[g]["decision_error"][0])
        for (answers, size, g), x in D[D["budget"] == b].groupby(["answers", "largest_suite", "gate"], sort=False):
            real, aa = x[x["kind"] == "release"], x[x["kind"] == "unchanged"]
            d, k, n = sc.draws(sc.align(real)), int(aa["blocks"].sum()), int(aa["n"].sum())
            row = {"budget": b, "answers": answers, "largest_suite": size, "gate": g, "tests": real["tests"].mean(), "setup_calls": real["setup_calls"].mean(),
                   "false_block": k / n, "false_block_lo": wilson_interval(k, n)[0], "false_block_hi": wilson_interval(k, n)[1]}
            for s in SCORES:
                row[s], (row[f"{s}_lo"], row[f"{s}_hi"]) = float(d[s][0]), interval(d[s])
            e = d["decision_error"] - plain[best]["decision_error"]
            rows.append({**row, "best_without_suite": best, "best_without_suite_error": float(plain[best]["decision_error"][0]), "difference": float(e[0]),
                         "difference_lo": interval(e)[0], "difference_hi": interval(e)[1]})
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "production_volume.csv", index=False, float_format="%.6g")
    for m in ("decision_error", "shipped_harm", "blocked_harmless", "false_block"):
        print(m)
        print(T.pivot_table(index=["budget", "gate"], columns=["answers", "largest_suite"], values=m, sort=False).mul(100).round(1).to_string())
    print(T[["answers", "largest_suite", "tests", "setup_calls"]].drop_duplicates(["answers", "largest_suite"]).round(0).to_string(index=False))
    print(T.drop_duplicates("budget")[["budget", "best_without_suite", "best_without_suite_error"]].to_string(index=False))
