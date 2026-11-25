"""Summaries of the offline robustness analyses (O3 matched budgets, O4 curated incidents, O5 item split) and O6
(sequential false-block estimates). Pooled metrics use the existing estimators: A/A rate with a Wilson interval
over all replicates; power, non-English miss (mean over non-English languages) and disagreement with the
any-language label pooled over datasets with the configuration bootstrap (replaygate.analysis.pooled).
Writes results/robustness/O3_budget.csv, O4_curated.csv, O4_suites.csv, O5_split.csv, O5_split_pairs.csv, O6_sequential.csv."""
import numpy as np
import pandas as pd

from replaygate.analysis.pooled import config_bootstrap, pooled_release_metrics
from replaygate.stats import wilson_interval

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
A = "results/matched"
O = "results/robustness"
EPS, EPS_L = 0.01, 0.02
TRUTH = {ds: pd.read_csv(f"{A}/{ds}/truth.csv") for ds in DS}


def pooled(tables: dict, label: str) -> pd.DataFrame:
    pool = pooled_release_metrics(tables, EPS, EPS_L, 2000, 0)
    pool = pool[pool["mode"] == "t"]
    rows = []
    allm = pd.concat([m.assign(dataset=ds) for ds, (m, _) in tables.items()])
    for (g, pol), x in allm.groupby(["gate", "policy"]):
        aa = x[x.kind == "aa"]
        k, n = int(aa.block.sum()), len(aa)
        lo, hi = wilson_interval(k, n) if n else (np.nan, np.nan)
        pr = pool[(pool.gate == g) & (pool.policy == pol)]

        def get(metric, lang="-"):
            y = pr[(pr.metric == metric) & (pr.language == lang)]
            return (y.rate.iloc[0], y.ci_low.iloc[0], y.ci_high.iloc[0], int(y.n_pairs.iloc[0])) if len(y) else (np.nan,) * 4
        p, ne, dis = get("power"), get("language_blind_miss", "non-English mean"), get("disagreement_any_language")
        rows.append({"analysis": label, "gate": g, "policy": pol, "aa": k / n if n else np.nan, "aa_lo": lo, "aa_hi": hi,
                     "power": p[0], "power_lo": p[1], "power_hi": p[2], "power_pairs": p[3],
                     "nonen_miss": ne[0], "nonen_lo": ne[1], "nonen_hi": ne[2], "nonen_pairs": ne[3],
                     "anylang": dis[0], "anylang_lo": dis[1], "anylang_hi": dis[2],
                     "mean_cost": x.cost.mean() if "cost" in x else np.nan,
                     "mean_suite": x.suite_size.mean() if "suite_size" in x else np.nan})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- O3
B = {ds: pd.read_csv(f"{O}/{ds}/budget_matched.csv") for ds in DS}
o3 = pooled({ds: (B[ds], TRUTH[ds]) for ds in DS}, "O3")
# reference: the matched run's G2 fixed / G3 / G4 at the paper's settings
M = {ds: pd.read_csv(f"{A}/{ds}/matched.csv") for ds in DS}
ref = pooled({ds: (M[ds][M[ds].gate.isin(["G2_fresh_replay", "G3_representative", "G4_stratified", "G3L_corrected"])], TRUTH[ds])
              for ds in DS}, "reference (matched run)")
pd.concat([ref, o3]).to_csv("results/robustness/O3_budget.csv", index=False)
print(pd.concat([ref, o3])[["analysis", "gate", "policy", "aa", "power", "nonen_miss", "anylang", "mean_cost", "mean_suite"]].round(3).to_string())

# ----------------------------------------------------------------------------- O4
C = {ds: pd.read_csv(f"{O}/{ds}/curated.csv") for ds in DS}
for ds in DS:
    C[ds]["gate"] = np.where(C[ds].gate == "G2_fresh_replay", "G2_" + C[ds].policy, C[ds].gate)
    C[ds]["policy"] = "-"
o4 = pooled({ds: (C[ds], TRUTH[ds]) for ds in DS}, "O4")
o4.to_csv("results/robustness/O4_curated.csv", index=False)
print(o4[["gate", "aa", "power", "nonen_miss", "anylang", "mean_cost", "mean_suite"]].round(3).to_string())
suites = []
for ds in DS:
    x = C[ds][C[ds].gate.str.startswith("G2_")]
    lc = [c for c in x.columns if c.startswith("n_")]
    s = x.groupby("gate")[["suite_size"] + lc].mean()
    s["non_en_share"] = 1 - s["n_en"] / s["suite_size"]
    suites.append(s.reset_index().assign(dataset=ds))
pd.concat(suites).to_csv("results/robustness/O4_suites.csv", index=False)
print(pd.concat(suites).round(2).to_string())

# ----------------------------------------------------------------------------- O5
halves = {}
for h in ("A", "B"):
    halves[h] = pooled({ds: (pd.read_csv(f"{O}/{ds}/split_{h}_matched.csv"), pd.read_csv(f"{O}/{ds}/split_{h}_truth.csv"))
                        for ds in DS}, f"half {h}")
o5 = pd.concat([halves["A"], halves["B"]])
o5.to_csv("results/robustness/O5_split.csv", index=False)
print(o5[["analysis", "gate", "policy", "aa", "power", "nonen_miss", "anylang"]].round(3).to_string())
# per-pair agreement between halves: block rates and labels
rows = []
for ds in DS:
    ma, mb = (pd.read_csv(f"{O}/{ds}/split_{h}_matched.csv").query("kind=='real'") for h in ("A", "B"))
    ta, tb = (pd.read_csv(f"{O}/{ds}/split_{h}_truth.csv") for h in ("A", "B"))
    ba = ma.groupby(["pair", "gate", "policy"]).block.mean()
    bb = mb.groupby(["pair", "gate", "policy"]).block.mean()
    j = pd.concat([ba.rename("A"), bb.rename("B")], axis=1).reset_index()
    lc = [c for c in ta.columns if c.startswith("d_")]
    lab = ta.set_index("pair")[lc].join(tb.set_index("pair")[lc], lsuffix="_A", rsuffix="_B")
    j = j.merge(lab.reset_index(), on="pair")
    rows.append(j.assign(dataset=ds))
P = pd.concat(rows)
P.to_csv("results/robustness/O5_split_pairs.csv", index=False)
agree = P.groupby(["gate", "policy"]).apply(lambda g: pd.Series({
    "mean_abs_diff": (g.A - g.B).abs().mean(), "corr": g[["A", "B"]].corr().iloc[0, 1], "pairs": len(g)}), include_groups=False)
print(agree.round(3))
lab = P.drop_duplicates(["dataset", "pair"])
print("d_pop corr halves", np.corrcoef(lab.d_pop_A, lab.d_pop_B)[0, 1],
      "worse-label agreement", ((lab.d_pop_A > EPS) == (lab.d_pop_B > EPS)).mean())

# ----------------------------------------------------------------------------- O6
rows = []
for ds in DS:
    s = pd.read_csv(f"results/main/{ds}/sequences.csv").query("mode=='t' and gate=='G4_stratified'").iloc[0]
    rows.append({"estimate": "main sequences (30% unchanged steps, mixed with real releases)", "dataset": ds,
                 "any_false_block": s.fwer, "n_sequences": int(s.n_sequences), "aa_steps": int(s.n_aa_steps),
                 "unchanged_steps_per_sequence": s.n_aa_steps / s.n_sequences})
seq = pd.DataFrame(rows)
k = int(round((seq.any_false_block * seq.n_sequences).sum()))
n = int(seq.n_sequences.sum())
lo, hi = wilson_interval(k, n)
rows.append({"estimate": "main sequences, pooled", "dataset": "all", "any_false_block": k / n, "ci_low": lo, "ci_high": hi,
             "n_sequences": n, "aa_steps": int(seq.aa_steps.sum()), "unchanged_steps_per_sequence": seq.aa_steps.sum() / n})
r3 = pd.read_csv(f"{A}/summary_R3_fwer.csv")
for r in r3.itertuples():
    v = r.fwer.split()
    lo, hi = (float(z) for z in v[1].strip("[]").split(","))
    rows.append({"estimate": f"R3: 20 unchanged releases in a row, schedule {r.schedule}", "dataset": "all",
                 "any_false_block": float(v[0]), "ci_low": lo, "ci_high": hi, "n_sequences": r.n_seq,
                 "unchanged_steps_per_sequence": 20})
pd.DataFrame(rows).to_csv("results/robustness/O6_sequential.csv", index=False)
print(pd.DataFrame(rows).round(4).to_string())
