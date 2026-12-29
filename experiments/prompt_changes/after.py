"""Further comparisons on the prompt track. They were chosen after its outcomes were known and are not part of the protocol.

  after.csv   part "leave out":  the nine comparisons of the predictions without each dataset and without each deployed model
              part "comparison": other pairs of gates, among them the main finding of the benchmark at 4,000 calls

Reads results/prompt_changes/decisions.csv, so score.py runs first. Usage: python experiments/prompt_changes/after.py"""
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval
from replaygate.benchmark.world import DATASETS, ROOT, release_table, traffic_mix
from score import FEWEST, FILES, OUT, PREDICTIONS

SIZE = {"decision_error": "harmless", "shipped_harm": "harmful", "blocked_harmless": "harmless", "shipped_hidden": "hidden"}
OTHERS = [("replay", "stratified", 4000), ("replay x3", "stratified", 4000), ("replay", "balanced", 4000), ("replay + check", "replay x3", 4000),
          ("fixed questions", "replay x3", 4000), ("replay + check", "fixed questions", 4000), ("replay", "balanced", 250), ("replay", "language+recurrence", 250),
          ("replay + check", "replay", 250), ("replay", "balanced", 1000), ("replay + check", "stratified", 1000)]


def compare(L: pd.DataFrame, D: pd.DataFrame, first: str, second: str, budget: int, score: str) -> dict:
    sc = Scorer(L)
    x, y = (sc.draws(sc.align(D[(D["gate"] == g) & (D["budget"] == budget)]))[score] for g in (first, second))
    n = {"harmful": sc.m["harmful"].sum(), "harmless": (~sc.m["harmful"]).sum(), "hidden": sc.m["hidden"].sum()}
    return {"first": first, "second": second, "budget": budget, "score": score, "transitions": int(n[SIZE[score]]), "first_value": float(x[0]),
            "second_value": float(y[0]), "difference": float(x[0] - y[0]), **dict(zip(("lo", "hi"), interval(x - y)))}


if __name__ == "__main__":
    L, D = release_table(FILES, traffic_mix(0.80)), pd.read_csv(OUT / "decisions.csv")
    D, rows = D[D["kind"] == "release"], []
    cuts = [("dataset", f"prompts_{d}") for d in DATASETS] + [("group", g) for g in L["group"].unique()]
    for by, value in cuts:
        for k, first, others, b, score, sign in PREDICTIONS:
            for other in others:
                r = compare(L[L[by] != value], D[D[by] != value], first, other, b, score)
                clear = r["lo"] * sign > 0 and r["hi"] * sign > 0
                verdict = "not tested" if r["transitions"] < FEWEST else "does not hold" if r["difference"] * sign <= 0 else "clear" if clear else "holds"
                rows.append({"part": "leave out", "without": value.removeprefix("prompts_"), "prediction": k, **r, "verdict": verdict})
    rows += [{"part": "comparison", "without": "", "prediction": "", **compare(L, D, g, h, b, "decision_error"), "verdict": ""} for g, h, b in OTHERS]
    A = pd.DataFrame(rows)
    A.to_csv(OUT / "after.csv", index=False, float_format="%.6g")
    print(A.round(3).to_string(index=False))
