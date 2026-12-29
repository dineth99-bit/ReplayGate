"""Which harmless transitions does a gate block? Only 31 of the 105 transitions are harmless, so a few of them can decide a rate.

  harmless.csv           per gate and budget: the mean and the median rate at which harmless transitions are blocked, the share of all such blocks
                         that comes from the three transitions blocked most, and the rate for the transitions that are certainly harmless
  harmless_without.csv   per gate and budget: decision error and blocked harmless transitions without one deployed model, with intervals and with
                         the difference to `stratified`
  harmless_pairs.csv     per gate and budget: the rate of every harmless transition

Uses the stored decisions. Usage: python experiments/benchmark/harmless.py"""
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.world import ROOT

OUT = ROOT / "results/benchmark"
GATES = ["replay", "replay x3", "representative", "balanced", "per-language", "language+recurrence", "stratified", "replay + check", "fixed questions"]
BUDGETS = [250, 500, 1000, 2000, 4000]

if __name__ == "__main__":
    L = load_labels()
    files = [OUT / "decisions.csv", *(ROOT / f"results/gates/{g}/decisions.csv" for g in ("replay_check", "fixed_questions"))]
    D = pd.concat([pd.read_csv(f) for f in files]).query("traffic == 'english-80' and kind == 'release' and gate in @GATES and budget in @BUDGETS")
    D = D.merge(L[["dataset", "pair", "baseline", "candidate"]], on=["dataset", "pair"]).assign(rate=lambda x: x["blocks"] / x["n"])
    sc = Scorer(L)
    certain = pd.MultiIndex.from_frame(L.loc[sc.m["harmless_certified"], ["dataset", "pair"]])
    H = D.merge(L.loc[~L["harmful"], ["dataset", "pair"]], on=["dataset", "pair"])
    rows = []
    for g in GATES:
        for b in BUDGETS:
            x = H[(H["gate"] == g) & (H["budget"] == b)].sort_values("rate", ascending=False)
            d = sc.draws(sc.align(D[(D["gate"] == g) & (D["budget"] == b)]))["blocked_harmless"]
            sure = x.set_index(["dataset", "pair"])["rate"].reindex(certain)
            rows.append({"gate": g, "budget": b, "harmless": len(x), "mean": float(d[0]), "lo": interval(d)[0], "hi": interval(d)[1], "median": x["rate"].median(),
                         "share_of_top_3": x["rate"][:3].sum() / x["rate"].sum(), "top_5_deployed": ", ".join(sorted(set(x["baseline"][:5]))),
                         "never_blocked": int((x["blocks"] == 0).sum()), "certain": len(certain), "mean_certain": sure.mean()})
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "harmless.csv", index=False, float_format="%.6g")
    H[["gate", "budget", "dataset", "pair", "baseline", "candidate", "rate"]].sort_values(["gate", "budget", "rate"], ascending=[True, True, False]).to_csv(OUT / "harmless_pairs.csv", index=False, float_format="%.6g")
    rows = []
    for left_out in ["none", *sorted(L["baseline"].unique())]:
        part = L[L["baseline"] != left_out]
        s = Scorer(part)
        for b in BUDGETS:
            d = {g: s.draws(s.align(D[(D["gate"] == g) & (D["budget"] == b)])) for g in GATES}
            for g in GATES:
                row = {"without": left_out, "transitions": len(part), "harmless": int((~part["harmful"]).sum()), "gate": g, "budget": b}
                for q in ("decision_error", "blocked_harmless"):
                    e = d[g][q] - d["stratified"][q]
                    row[q], (row[f"{q}_lo"], row[f"{q}_hi"]) = float(d[g][q][0]), interval(d[g][q])
                    row[f"{q}_minus_stratified"], (row[f"{q}_minus_stratified_lo"], row[f"{q}_minus_stratified_hi"]) = float(e[0]), interval(e)
                rows.append(row)
    W = pd.DataFrame(rows)
    W.to_csv(OUT / "harmless_without.csv", index=False, float_format="%.6g")
    print(T.round(3).to_string(index=False))
    print(W[W["budget"].isin([250, 1000, 4000]) & W["without"].isin(["none", "qwen3-8b-bf16"])].round(3).to_string(index=False))
