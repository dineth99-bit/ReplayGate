"""Replay + check: is it the past failures that help, or only the check for harm?

  alarm.csv   the gate with its replay alarm, with the alarm replaced by a test of the overall change on the multilingual sample
              ("sample alarm": the calls for the suite go to the sample, everything else is equal), and without any alarm; for the
              released split of the sample and for equal language shares; with the difference to the gate with the replay alarm

Usage: python experiments/benchmark/alarm.py [--jobs N]"""
import argparse

import pandas as pd

from replaygate.benchmark import Decision, Gate
from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.benchmark.tools import clustered_test, stratified_units
from replaygate.benchmark.world import ROOT
from replaygate.stats import wilson_interval

OUT, BUDGETS = ROOT / "results/benchmark", (250, 500, 1000, 2000, 4000)
SCORES = ("decision_error", "shipped_harm", "blocked_harmless", "shipped_hidden")


class SampleAlarm(Gate):
    """examples/replay_check.py with the alarm from a test on the sample itself. weighted: test the change under the traffic of the
    users; otherwise the plain mean over the sample. alarm=False: only the tests per language, at the level they have there."""
    name = "sample alarm"

    def __init__(self, floor: float | None = None, weighted: bool = True, alarm: bool = True, n: int = 2000, harm: float = 0.01, harm_language: float = 0.02):
        self.floor, self.weighted, self.alarm, self.n, self.harm, self.harm_language = floor, weighted, alarm, n, harm, harm_language

    def decide(self, ctx):
        languages = range(len(ctx.languages))
        floor = 1 / len(languages) if self.floor is None else self.floor
        items, language, weight = stratified_units(ctx, ctx.pairs_left(default=self.n), floor=floor)
        base, cand = ctx.run_pair(items)
        change = cand.astype(float) - base
        for j in languages:
            mine = language == j
            if mine.any() and clustered_test(change[mine], items[mine]) <= ctx.alpha / 2 / len(languages):
                return Decision(True, f"regression in {ctx.languages[j]}")
        if not self.alarm or clustered_test(weight * change if self.weighted else change, items) > ctx.alpha / 2:
            return False
        return (weight * change).mean() > self.harm or any(change[language == j].mean() > self.harm_language for j in languages if (language == j).any())


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=0)
    a = ap.parse_args()
    replay, sample = f"{ROOT / 'examples/replay_check.py'}:ReplayCheck", f"{ROOT / 'experiments/benchmark/alarm.py'}:SampleAlarm"
    variants = [("released split", "past failures", replay, {}), ("released split", "sample, traffic weights", sample, {}),
                ("released split", "sample, equal weights", sample, {"weighted": False}), ("released split", "none", sample, {"alarm": False}),
                ("equal shares", "past failures", replay, {"floor": 1.0}), ("equal shares", "sample, traffic weights", sample, {"floor": 1.0}),
                ("equal shares", "sample, equal weights", sample, {"floor": 1.0, "weighted": False}), ("equal shares", "none", sample, {"floor": 1.0, "alarm": False})]
    label = lambda split, alarm: "replay + check" if (split, alarm) == ("released split", "past failures") else f"{split} / {alarm}"  # noqa: E731
    gates = [{"gate": g, "label": label(s, k), "params": p} for s, k, g, p in variants]
    D = run_decisions(Settings(gates=gates, n_release=200, n_unchanged=100, jobs=a.jobs), [{"traffic": "english-80", "budgets": BUDGETS}], log=lambda *_: None)
    sc, rows = Scorer(load_labels()), []
    for b in BUDGETS:
        x = {(s, k): D[(D["gate"] == label(s, k)) & (D["budget"] == b)] for s, k, *_ in variants}
        d = {key: sc.draws(sc.align(v[v["kind"] == "release"])) for key, v in x.items()}
        for (s, k), v in x.items():
            aa = v[v["kind"] == "unchanged"]
            m, n = int(aa["blocks"].sum()), int(aa["n"].sum())
            row = {"split": s, "alarm": k, "budget": b, "false_block": m / n, "false_block_lo": wilson_interval(m, n)[0], "false_block_hi": wilson_interval(m, n)[1]}
            for q in SCORES:
                row[q], (row[f"{q}_lo"], row[f"{q}_hi"]) = float(d[(s, k)][q][0]), interval(d[(s, k)][q])
            e = d[(s, k)]["decision_error"] - d[(s, "past failures")]["decision_error"]
            rows.append({**row, "minus_past_failures": float(e[0]), "minus_past_failures_lo": interval(e)[0], "minus_past_failures_hi": interval(e)[1]})
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "alarm.csv", index=False, float_format="%.6g")
    print(T[["split", "alarm", "budget", "false_block", *SCORES, "minus_past_failures", "minus_past_failures_lo", "minus_past_failures_hi"]].round(3).to_string(index=False))
