"""Do the gates decide well for questions that they never saw?

In the main tracks, a gate samples the same questions that define the true change. It never sees the reference runs, but a gate
that treats the questions as fixed, and not as a sample of what users ask, can gain from this. Here the questions are split
into two random halves (all languages of a question stay together). The gates see one half: their test items and the bugs
behind their suites come from it. Every decision is scored twice, with the labels of the same half ("same") and with those
of the other half ("unseen"). Four splits, both directions. The labels of a half rest on half as many questions, so all
errors are higher than in the main results. Compare the two columns, not the levels with the main table.

examples/fixed_questions.py is a gate that is written to gain from fixed questions. It runs every question of a language at
least twice, as far as the budget allows, and counts only the variation between runs as noise.

  unseen_questions.csv         per gate, budget and questions (same, unseen; and all = the official setting): scores with intervals
                               (bootstrap over candidate configurations), and the false-block rate
  unseen_questions_splits.csv  per split: decision error of every gate, and the share of transitions with the same label in both halves
  unseen_questions_differences.csv  replay + check against stratified and the best reference gate, paired

Usage: python experiments/benchmark/unseen_questions.py [--gate path/to/my_gate.py:MyGate] [--jobs N] [--out DIR]"""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.benchmark.world import ROOT, release_table
from replaygate.stats import wilson_interval

SPLITS, BUDGETS = 4, (250, 1000, 4000)
CHECK, FIXED = str(ROOT / "examples/replay_check.py") + ":ReplayCheck", str(ROOT / "examples/fixed_questions.py") + ":FixedQuestions"
GATES = ["replay", "representative", "balanced", "per-language", "language+recurrence", "stratified", CHECK, FIXED]
SCORES = ("decision_error", "shipped_harm", "blocked_harmless")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gate", action="append", default=[], help="another gate to test, as in `replaygate benchmark --gate`")
    ap.add_argument("--jobs", type=int, default=0)
    ap.add_argument("--replicates", type=int, default=50)
    ap.add_argument("--out", type=Path, default=ROOT / "results/benchmark")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    plan, gates = [{"traffic": "english-80", "budgets": BUDGETS}], GATES + a.gate
    halves = [(split, side) for split in range(SPLITS) for side in (0, 1)]
    D = {h: run_decisions(Settings(gates=gates, half=h, n_release=a.replicates, n_unchanged=a.replicates, jobs=a.jobs), plan, log=lambda *_: None)
         for h in [None, *halves]}
    labels = {h: release_table(half=h) for h in halves}
    scorer = {h: Scorer(t) for h, t in labels.items()} | {None: Scorer(load_labels())}
    names = [g for g in D[None]["gate"].unique()]
    draws = {}                                                      # (gate, budget, questions, half) -> score -> bootstrap draws
    for h, d in D.items():
        for (g, b), x in d[d["kind"] == "release"].groupby(["gate", "budget"]):
            if h is None:
                draws[g, b, "all", h] = scorer[h].draws(scorer[h].align(x))
            else:
                other = (h[0], 1 - h[1])
                for q, s in (("same", scorer[h]), ("unseen", scorer[other])):
                    draws[g, b, q, h] = s.draws(s.align(x))

    def mean(g, b, q, score, hs):
        return np.mean([draws[g, b, q, h][score] for h in hs], axis=0)

    rows, splits, diffs = [], [], []
    for b in BUDGETS:
        for g in names:
            for q, hs in (("same", halves), ("unseen", halves), ("all", [None])):
                same = pd.concat([D[h] for h in hs]).query("kind == 'unchanged' and gate == @g and budget == @b")
                k, n = int(same["blocks"].sum()), int(same["n"].sum())
                row = {"gate": g, "budget": b, "questions": q, "false_block": k / n, "false_block_lo": wilson_interval(k, n)[0]}
                for s in SCORES:
                    v = mean(g, b, q, s, hs)
                    row[s], (row[f"{s}_lo"], row[f"{s}_hi"]) = float(v[0]), interval(v)
                rows.append(row)
    T = pd.DataFrame(rows)
    for split in range(SPLITS):
        x, y = (labels[split, side].set_index(["dataset", "pair"])["harmful"] for side in (0, 1))
        for b in BUDGETS:
            for g in names:
                hs = [(split, 0), (split, 1)]
                splits.append({"split": split + 1, "same_label": float((x == y).mean()), "gate": g, "budget": b,
                               **{q: float(mean(g, b, q, "decision_error", hs)[0]) for q in ("same", "unseen")}})
    ours = "replay + check"
    for b in BUDGETS:
        valid = T[(T["budget"] == b) & (T["questions"] == "same") & (T["false_block_lo"] <= 0.05) & ~T["gate"].isin([ours, "fixed questions"])]
        best = valid.loc[valid["decision_error"].idxmin(), "gate"]
        for first, second in dict.fromkeys([(ours, "stratified"), (ours, best), ("fixed questions", "stratified"), (ours, "fixed questions")]):
            for q, hs in (("same", halves), ("unseen", halves), ("all", [None])):
                v = mean(first, b, q, "decision_error", hs) - mean(second, b, q, "decision_error", hs)
                lo, hi = interval(v)
                diffs.append({"first": first, "second": second, "budget": b, "questions": q, "diff": float(v[0]), "lo": lo, "hi": hi})
    P, F = pd.DataFrame(splits), pd.DataFrame(diffs)
    for t, f in ((T, "unseen_questions"), (P, "unseen_questions_splits"), (F, "unseen_questions_differences")):
        t.to_csv(a.out / f"{f}.csv", index=False, float_format="%.6g")
    print(T.pivot_table(index=["budget", "gate"], columns="questions", values=["decision_error", "false_block"], sort=False).mul(100).round(1).to_string())
    print(P[P["budget"] == 4000].pivot_table(index="gate", columns="split", values=["same", "unseen"], sort=False).mul(100).round(1).to_string())
    print(P.groupby("split")["same_label"].first().round(3).to_dict())
    print(F.round(3).to_string(index=False))
