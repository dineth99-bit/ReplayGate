"""How much do the conclusions depend on the choices behind the benchmark? Uses results/benchmark/decisions.csv.

  thresholds.csv   scores when a harmful change is defined by other thresholds (0.5/1 up to 5/10 points)
  weights.csv      weighted decision error if harmful transitions are rarer or more common than one in two
  stability.csv    decision error and missed non-English regressions of the valid gates per dataset and model group, and
                   the rank correlation with the pooled order
  public_only.csv  scores without our own generated items
  by_change.csv    scores per kind of change. Only quantization and another model have harmful and harmless transitions.
  by_change_differences.csv  paired differences between the valid gates for these two kinds
  transfer.csv     how well one dataset agrees with the average of the others: true changes of the same version pairs, and
                   the order of the gates. The row "ours" says how representative the generated items are.
  validity.csv     the rate of blocked unchanged pairs of every gate with its interval, under two criteria: valid (not
                   shown to exceed the error level: the criterion of the leaderboard) and strictly valid (shown to stay
                   within it), the highest rate on one dataset, and the best gate under each criterion
Usage: python experiments/benchmark/sensitivity.py"""
import itertools
import json
from pathlib import Path

import pandas as pd
from scipy.stats import kendalltau, pearsonr, spearmanr

from replaygate.benchmark.metrics import Scorer, differences, load_labels, score_table

OUT = Path(__file__).resolve().parents[2] / "results/benchmark"
VALID = ["replay", "replay x3", "representative", "balanced", "per-language", "language+recurrence", "stratified"]
SHOWN = [250, 1000, 4000]
ALL = pd.read_csv(OUT / "decisions.csv")
ALL = ALL[ALL["traffic"] == "english-80"]
D = ALL[ALL["gate"].isin(VALID)]
L = load_labels()

T = []
for eps, eps_lang in ((0.005, 0.01), (0.01, 0.02), (0.02, 0.04), (0.03, 0.05), (0.05, 0.10)):
    x = score_table(D[D["budget"].isin(SHOWN)], {"english-80": L}, eps, eps_lang, n_boot=1000)
    m = Scorer(L, eps, eps_lang, n_boot=0).m
    T.append(x.assign(eps=eps, eps_lang=eps_lang, harmful_releases=int(m["harmful"].sum()),
                      regressions=int(sum(v.sum() for k, v in m["worse"].items() if k != "en"))))
T = pd.concat(T)
T.to_csv(OUT / "thresholds.csv", index=False, float_format="%.6g")
print(T.pivot_table(index=["budget", "gate"], columns="eps_lang", values="decision_error", sort=False).round(3).to_string())

S = pd.read_csv(OUT / "scores.csv")
S = S[S["traffic"] == "english-80"]
alpha = json.loads((OUT / "run.json").read_text())["config"]["alpha"]
per = ALL[ALL["kind"] == "unchanged"].groupby(["gate", "budget", "dataset"])[["blocks", "n"]].sum()
per = (per["blocks"] / per["n"]).rename("rate").reset_index()
top = per.loc[per.groupby(["gate", "budget"])["rate"].idxmax()].set_index(["gate", "budget"])
V = S[["gate", "budget", "false_block", "false_block_lo", "false_block_hi", "n_unchanged", "decision_error"]].copy()
V["valid"] = V["false_block_lo"] <= alpha                 # not shown to exceed the error level
V["strictly_valid"] = V["false_block_hi"] <= alpha        # shown to stay within it
at = pd.MultiIndex.from_frame(V[["gate", "budget"]])
V["highest_dataset_rate"], V["highest_dataset"] = top["rate"].reindex(at).to_numpy(), top["dataset"].reindex(at).to_numpy()
for rule in ("valid", "strictly_valid"):
    ok = V[V[rule]]
    V[f"best_if_{rule}"] = V["budget"].map(ok.loc[ok.groupby("budget")["decision_error"].idxmin()].set_index("budget")["gate"])
V.to_csv(OUT / "validity.csv", index=False, float_format="%.6g")
print(V[V["gate"].isin(VALID)].pivot(index="gate", columns="budget", values="false_block_hi").round(4).to_string())
print(V.drop_duplicates("budget").set_index("budget")[["best_if_valid", "best_if_strictly_valid"]].to_string())
S = S[S["gate"].isin(VALID)]
W = pd.concat([S[["gate", "budget"]].assign(harmful_share=p, wrong=p * S["shipped_harm"] + (1 - p) * S["blocked_harmless"])
               for p in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)], ignore_index=True)
W.to_csv(OUT / "weights.csv", index=False, float_format="%.6g")
print(W.loc[W.groupby(["budget", "harmful_share"])["wrong"].idxmin()].pivot(index="budget", columns="harmful_share", values="gate").to_string())

rows = []
for b in SHOWN:
    x = D[(D["budget"] == b) & (D["kind"] == "release")]
    for score in ("decision_error", "miss_nonen"):
        sc = Scorer(L, n_boot=0)
        pooled = {g: float(sc.draws(sc.align(x[x["gate"] == g]))[score][0]) for g in VALID}
        for by in ("dataset", "group"):
            for k in sorted(L[by].unique()):
                part = L[L[by] == k]
                sk = Scorer(part, n_boot=0)
                v = {g: float(sk.draws(sk.align(x[(x["gate"] == g) & (x[by] == k)]))[score][0]) for g in VALID}
                tau = kendalltau([pooled[g] for g in VALID], [v[g] for g in VALID]).statistic
                rows.append({"budget": b, "score": score, "by": by, "part": k, "releases": len(part), "harmless": int((~part["harmful"]).sum()),
                             **v, "best": min(v, key=v.get), "kendall_tau_with_pooled": tau})
S = pd.DataFrame(rows)
S.to_csv(OUT / "stability.csv", index=False, float_format="%.6g")
print(S.round(3).to_string())

P = score_table(D[(D["dataset"] != "ours") & D["budget"].isin(SHOWN)], {"english-80": L}, n_boot=1000)
P.to_csv(OUT / "public_only.csv", index=False, float_format="%.6g")
print(P.pivot_table(index="gate", columns="budget", values="decision_error", sort=False).round(3).to_string())

rows, F = [], []
for ch in ("quantization", "model_swap", "model_size", "retriever", "prompt"):
    part = L[L["change"] == ch]
    x = D[(D["kind"] == "unchanged") | (D["change"] == ch)]
    rows.append(score_table(x, {"english-80": part}).assign(change=ch, harmful=int(part["harmful"].sum()), harmless=int((~part["harmful"]).sum())))
    if part["harmful"].nunique() == 2:
        F.append(differences(x, part, [((g, b), (h, b)) for b in SHOWN for g, h in itertools.combinations(VALID, 2)]).assign(change=ch))
keep = ["change", "harmful", "harmless", "gate", "budget"] + [m + e for m in ("decision_error", "shipped_harm", "blocked_harmless") for e in ("", "_lo", "_hi")]
C = pd.concat(rows)[keep]
C.to_csv(OUT / "by_change.csv", index=False, float_format="%.6g")
F = pd.concat(F)
F = F[F["score"].isin(["decision_error", "shipped_harm", "blocked_harmless"])]
F[["change", *(c for c in F if c != "change")]].to_csv(OUT / "by_change_differences.csv", index=False, float_format="%.6g")
print(C.pivot_table(index=["budget", "gate"], columns="change", values=["shipped_harm", "blocked_harmless"], sort=False).round(3).to_string())

change = L.pivot(index="pair", columns="dataset", values="d_pop").dropna()          # version pairs tested on every dataset
error = S[(S["score"] == "decision_error") & (S["by"] == "dataset")].set_index(["budget", "part"])[VALID].astype(float)
rows = []
for k in change.columns:
    rest = change.drop(columns=k).mean(axis=1)
    row = {"dataset": k, "pairs": len(change), "pearson": pearsonr(change[k], rest).statistic, "spearman": spearmanr(change[k], rest).statistic,
           "same_direction": float(((change[k] > 0) == (rest > 0)).mean()), "mean_abs_change": change[k].abs().mean(),
           "harmful_share": L.loc[L["dataset"] == k, "harmful"].mean()}
    for b in SHOWN:
        row[f"kendall_tau_gates_{b}"] = kendalltau(error.loc[(b, k)], error.loc[b].drop(index=k).mean()).statistic
    rows.append(row)
T = pd.DataFrame(rows)
T.to_csv(OUT / "transfer.csv", index=False, float_format="%.6g")
print(T.round(3).to_string())
