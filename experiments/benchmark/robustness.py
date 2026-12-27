"""Checks of the benchmark's conclusions under other conditions.

  fresh.csv            our benchmark with gate runs that were collected later with new seeds
  strict.csv           all datasets, graded by the strict grader (answers must follow the requested format)
  returns.csv          the 20 transitions that go back to the earlier version, judged by a suite of that version's own bugs
  histories_check.csv  the development histories, for the gate of the case study and the reference gates
Usage: python experiments/benchmark/robustness.py [--jobs N]"""
import argparse
from pathlib import Path

import pandas as pd

from replaygate.benchmark.metrics import history_table, load_labels, score_table
from replaygate.benchmark.runner import Settings, run_decisions, run_histories

OUT = Path(__file__).resolve().parents[2] / "results/benchmark"
CHECK = str(OUT.parents[1] / "examples/replay_check.py") + ":ReplayCheck"
GATES = ["replay", {"gate": "replay", "label": "replay x3", "params": {"repeats": 3}}, "representative", "balanced", "per-language",
         "language+recurrence", "stratified", CHECK]
ap = argparse.ArgumentParser()
ap.add_argument("--jobs", type=int, default=0)
jobs = ap.parse_args().jobs
plan = [{"traffic": "english-80", "budgets": [250, 1000, 4000]}]
show = ["gate", "budget", "false_block", "decision_error", "decision_error_lo", "decision_error_hi", "shipped_harm", "blocked_harmless", "miss_nonen"]
quiet = lambda *_: None  # noqa: E731

for name, kw, grading in (("fresh", {"fresh_runs": True, "datasets": ("ours",)}, "primary"), ("strict", {"grading": "strict"}, "strict")):
    s = Settings(gates=GATES, n_release=100, n_unchanged=100, jobs=jobs, **kw)
    t = score_table(run_decisions(s, plan, log=quiet), {"english-80": load_labels(s.datasets, grading=grading)}, n_boot=1000)
    t.to_csv(OUT / f"{name}.csv", index=False, float_format="%.6g")
    print(name)
    print(t[show].sort_values(["budget", "decision_error"]).round(3).to_string(index=False))
r = run_decisions(Settings(gates=GATES, n_release=100, jobs=jobs, returns=True), plan, log=quiet)
r = r.assign(shipped=1 - r["blocks"] / r["n"]).groupby(["gate", "budget"], sort=False).agg(releases=("pair", "size"), shipped=("shipped", "mean")).reset_index()
r.to_csv(OUT / "returns.csv", index=False, float_format="%.6g")
print("back to the earlier version")
print(r.pivot(index="gate", columns="budget", values="shipped").round(3).to_string())
h = history_table(run_histories(Settings(gates=GATES, n_sequences=200, jobs=jobs), log=quiet))
h.to_csv(OUT / "histories_check.csv", index=False, float_format="%.6g")
print(h.round(3).to_string(index=False))
