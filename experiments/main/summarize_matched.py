"""Summaries for revision Phase A (R1-R5) from results/matched/<ds>/*.csv. Writes results/matched/summary_*.csv
and prints markdown-ready tables. Usage: python experiments/main/summarize_matched.py"""
import os
BANKS = os.environ.get("RG_BANKS", "data/banks")      # RG_BANKS / RG_A / RG_RESULTS select inputs/outputs
A_DIR = os.environ.get("RG_A", "results/matched")
RES = os.environ.get("RG_RESULTS", "results/main")
import numpy as np
import pandas as pd

from replaygate.analysis import report
from replaygate.analysis.pooled import pooled_release_metrics

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
DSN = {"ours": "Ours", "belebele": "Belebele", "mgsm": "MGSM-Rev2", "global_mmlu": "Global-MMLU", "xquad": "XQuAD"}
EPS, EPS_L = 0.01, 0.02
GATES = [("G2_fresh_replay", "replay_fixed", "G2 fixed replay"), ("G3_representative", "-", "G3"),
         ("G3L_per_language", "-", "G3L (uncorrected)"), ("G3L_corrected", "-", "G3L-corrected"),
         ("G4_stratified", "-", "G4"), ("G4_prop", "-", "G4-prop"), ("G4_margin", "-", "G4-margin")]
f3 = lambda x: "--" if pd.isna(x) else f"{x:.3f}"  # noqa: E731


def ci(r):
    return f"{f3(r['rate'])} [{f3(r['ci_low'])}, {f3(r['ci_high'])}]"


M = {ds: pd.read_csv(f"{A_DIR}/{ds}/matched.csv") for ds in DS}
T = {ds: pd.read_csv(f"{A_DIR}/{ds}/truth.csv") for ds in DS}
rows = []
for ds in DS:
    m, t = M[ds], T[ds]
    ty, pw = report.type1(m), report.power(m, EPS)
    di, lb = report.disagreement(m, t, EPS, EPS_L), report.language_blind(m, t, EPS_L)
    for g, pol, name in GATES:
        a = ty[(ty.gate == g) & (ty.policy == pol)].iloc[0]
        p = pw[(pw.gate == g) & (pw.policy == pol)]
        d = di[(di.gate == g) & (di.policy == pol) & (di.truth_label == "any_language")]
        dp = di[(di.gate == g) & (di.policy == pol) & (di.truth_label == "population")]
        l = lb[(lb.gate == g) & (lb.policy == pol) & (lb.language != "en")]
        rows.append({"dataset": ds, "gate": name, "aa": a["rate"], "aa_lo": a["ci_low"], "aa_hi": a["ci_high"],
                     "power": p["rate"].iloc[0] if len(p) else np.nan, "power_lo": p["ci_low"].iloc[0] if len(p) else np.nan,
                     "power_hi": p["ci_high"].iloc[0] if len(p) else np.nan, "power_n": p["n_pairs"].iloc[0] if len(p) else 0,
                     "nonen_miss": l["rate"].mean() if len(l) else np.nan,
                     "anylang_dis": d["rate"].iloc[0], "anylang_lo": d["ci_low"].iloc[0], "anylang_hi": d["ci_high"].iloc[0],
                     "anylang_n": d["n_pairs"].iloc[0], "pop_dis": dp["rate"].iloc[0]})
R1 = pd.DataFrame(rows)
R1.to_csv(f"{A_DIR}/summary_R1_per_dataset.csv", index=False)
pool = pooled_release_metrics({ds: (M[ds], T[ds]) for ds in DS}, EPS, EPS_L, n_boot=2000, seed=0)
pool.to_csv(f"{A_DIR}/summary_R1_pooled.csv", index=False)
aa_pool = []
for g, pol, name in GATES:
    x = pd.concat([M[ds][(M[ds].kind == "aa") & (M[ds].gate == g) & (M[ds].policy == pol)] for ds in DS])
    from replaygate.stats import wilson_interval
    lo, hi = wilson_interval(int(x.block.sum()), len(x))
    pr = pool[(pool["mode"] == "t") & (pool.gate == g) & (pool.policy == pol)]
    def pick(metric, lang="-"):
        y = pr[(pr.metric == metric) & (pr.language == lang)]
        return y.iloc[0] if len(y) else None
    pwr, dis, ne = pick("power"), pick("disagreement_any_language"), pick("language_blind_miss", "non-English mean")
    aa_pool.append({"gate": name, "aa": f"{f3(x.block.mean())} [{f3(lo)}, {f3(hi)}]",
                    "power": ci(pwr) + f" ({int(pwr['n_pairs'])})" if pwr is not None else "--",
                    "nonen_miss": ci(ne) if ne is not None else "--",
                    "anylang_dis": ci(dis) + f" ({int(dis['n_pairs'])})" if dis is not None else "--"})
P1 = pd.DataFrame(aa_pool)
P1.to_csv(f"{A_DIR}/summary_R1_pooled_table.csv", index=False)
print("== R1 pooled (A/A: Wilson over all A/A replicates of 5 datasets; others: config bootstrap)")
print(P1.to_string(index=False))
print("\n== R1 per dataset")
for ds in DS:
    x = R1[R1.dataset == ds]
    print(ds)
    print(x[["gate", "aa", "power", "power_n", "nonen_miss", "anylang_dis", "anylang_n", "pop_dis"]].round(3).to_string(index=False))
