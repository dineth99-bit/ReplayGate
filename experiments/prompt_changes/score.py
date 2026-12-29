"""The prompt track: 45 changes of the prompt that played no part in the design of any gate (data/protocol/PROMPT_TRACK.md).

  labels.csv       the estimated change of every transition, overall and per language, with its interval and class
  decisions.csv    how often every gate blocks every transition and every unchanged pair
  scores.csv       the scores of the benchmark on these transitions
  predictions.csv  the five predictions that were fixed before the responses existed: the difference, its interval, and the verdict

Usage: python experiments/prompt_changes/score.py [--jobs N]"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from replaygate.analysis.experiments import AnalysisConfig
from replaygate.analysis.extras import truth_uncertainty
from replaygate.benchmark.metrics import Scorer, interval, score_table
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.benchmark.world import DATASETS, EPS, EPS_LANG, POOLS, ROOT, load_world, release_table, traffic_mix

OUT = ROOT / "results/prompt_changes"
FILES = tuple(str(ROOT / f"data/banks/prompts_{d}.npz") for d in DATASETS)
BUDGETS, FEWEST = (250, 1000, 4000), 5                         # a prediction about fewer transitions than this is not tested
SUBMITTED = [f"{ROOT / 'examples'}/{f}" for f in ("replay_check.py:ReplayCheck", "fixed_questions.py:FixedQuestions", "early_stopping.py:EarlyStopping")]
# (number, first gate, gates to compare it with, calls, score, sign of first - second)
PREDICTIONS = [(1, "replay + check", ("stratified",), 4000, "decision_error", -1), (2, "fixed questions", ("stratified",), 4000, "decision_error", -1),
               (3, "replay", ("representative", "balanced", "per-language"), 250, "shipped_harm", -1),
               (4, "replay", ("representative", "balanced", "per-language"), 4000, "blocked_harmless", 1),
               (5, "representative", ("stratified",), 4000, "shipped_hidden", 1)]


def intervals(file: str) -> pd.DataFrame:
    t = truth_uncertainty(load_world(file).bank, AnalysisConfig(pool_fractions=POOLS), 1000, 0, None, resample="items_runs")
    limit = np.where(t["quantity"] == "d_pop", EPS, EPS_LANG)
    kind = np.where(t["ci_low"] > limit, "regression", np.where(t["ci_high"] <= limit, "absence", "uncertain"))
    return t.assign(dataset=file.rsplit("/", 1)[1][:-4], **{"class": kind})[["dataset", "pair", "quantity", "estimate", "ci_low", "ci_high", "class"]]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--jobs", type=int, default=0)
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(len(FILES)) as ex:
        C = pd.concat(ex.map(intervals, FILES), ignore_index=True)
    C.to_csv(OUT / "labels.csv", index=False, float_format="%.6g")
    wide = C.pivot(index=["dataset", "pair"], columns="quantity", values="class").rename(columns=lambda q: "c_" + q[2:]).reset_index()
    L = release_table(FILES, traffic_mix(0.80)).merge(wide, on=["dataset", "pair"])
    gates = json.loads((ROOT / "configs/benchmark/default.json").read_text())["gates"] + SUBMITTED
    D = run_decisions(Settings(gates=gates, datasets=FILES, n_release=200, n_unchanged=100, jobs=a.jobs), [{"traffic": "english-80", "budgets": BUDGETS}])
    D.to_csv(OUT / "decisions.csv", index=False, float_format="%.6g")
    S = score_table(D, {"english-80": L})
    S.to_csv(OUT / "scores.csv", index=False, float_format="%.6g")
    sc, rows = Scorer(L), []
    size = {"decision_error": min(sc.m["harmful"].sum(), (~sc.m["harmful"]).sum()), "shipped_harm": sc.m["harmful"].sum(),
            "blocked_harmless": (~sc.m["harmful"]).sum(), "shipped_hidden": sc.m["hidden"].sum()}
    for k, first, others, b, score, sign in PREDICTIONS:
        for other in others:
            x, y = (sc.draws(sc.align(D[(D["kind"] == "release") & (D["gate"] == g) & (D["budget"] == b)]))[score] for g in (first, other))
            d, (lo, hi) = float(x[0] - y[0]), interval(x - y)
            verdict = "not tested" if size[score] < FEWEST else "does not hold" if d * sign <= 0 else "clear" if lo * sign > 0 and hi * sign > 0 else "holds"
            rows.append({"prediction": k, "first": first, "second": other, "budget": b, "score": score, "transitions": int(size[score]),
                         "first_value": float(x[0]), "second_value": float(y[0]), "difference": d, "lo": lo, "hi": hi, "verdict": verdict})
    P = pd.DataFrame(rows)
    P.to_csv(OUT / "predictions.csv", index=False, float_format="%.6g")
    m = sc.m
    print(f"{len(L)} transitions: {int(m['harmful'].sum())} harmful ({int(m['harmful_certified'].sum())} certain), {int((~m['harmful']).sum())} harmless "
          f"({int(m['harmless_certified'].sum())} certain), {int(m['hidden'].sum())} with hidden harm")
    print(L.assign(model=L["group"], what=L["candidate"].str.rsplit("-", n=1).str[1]).pivot_table(index=["model", "what"], columns="dataset", values="d_pop").mul(100).round(1).to_string())
    print(S[["gate", "budget", "false_block", "decision_error", "shipped_harm", "blocked_harmless", "shipped_hidden", "calls"]].sort_values(["budget", "decision_error"]).round(3).to_string(index=False))
    print(P.round(3).to_string(index=False))
