"""Phase A summaries:
R1 paired differences, R2 population-test calibration, R3 positions / FWER / delay, R4 Equation 4 check,
R6 G4 cost. Reads <RG_A>/<ds>/* and <RG_RESULTS>/<ds>/*; writes <RG_A>/summary_R1_paired_differences.csv,
summary_R2_popcheck.csv, summary_R3_{positions,fwer,delay}.csv, summary_R4.csv, r6_g4_cost.csv.
Usage: [RG_A=... RG_RESULTS=...] python experiments/main/summarize_extra.py"""
import os

import numpy as np
import pandas as pd

from replaygate.analysis.pooled import _units, config_bootstrap
from replaygate.stats import wilson_interval

A_DIR = os.environ.get("RG_A", "results/matched")
RES = os.environ.get("RG_RESULTS", "results/main")
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]

# ----------------------------------------------------------------------------- R1 paired differences
U = pd.concat([_units(pd.read_csv(f"{A_DIR}/{ds}/matched.csv"), pd.read_csv(f"{A_DIR}/{ds}/truth.csv"), 0.01, 0.02).assign(dataset=ds)
               for ds in DS])
U = U[U["mode"] == "t"]
rows = []
for metric, lang in (("disagreement_any_language", "-"), ("language_blind_miss", None), ("power", "-")):
    sub = U[(U.metric == metric) & ((U.language != "en") & (U.language != "-") if lang is None else (U.language == lang))]
    piv = sub.pivot_table(index=["dataset", "pair", "language"], columns=["gate", "policy"], values="value")
    for a, b in ((("G4_stratified", "-"), ("G4_prop", "-")), (("G4_stratified", "-"), ("G3_representative", "-")),
                 (("G4_prop", "-"), ("G3_representative", "-")), (("G4_stratified", "-"), ("G3L_corrected", "-")),
                 (("G4_stratified", "-"), ("G2_fresh_replay", "replay_fixed"))):
        d = (piv[a] - piv[b]).dropna()
        clusters = d.index.get_level_values("pair").str.split("->").str[-1].to_numpy()
        est, lo, hi = config_bootstrap(d.to_numpy(), clusters, 2000, 0)
        rows.append({"metric": metric if lang is not None else "language_blind_miss (pair x non-English language units)",
                     "comparison": f"{a[0]} - {b[0]}", "diff": round(est, 3), "ci_low": round(lo, 3), "ci_high": round(hi, 3),
                     "units": len(d)})
pd.DataFrame(rows).to_csv(f"{A_DIR}/summary_R1_paired_differences.csv", index=False)

# ----------------------------------------------------------------------------- R2 calibration
rows = []
P = pd.concat([pd.read_csv(f"{A_DIR}/{ds}/popcheck.csv").assign(dataset=ds) for ds in DS])
for (ds_, alloc), g in list(P.groupby(["dataset", "allocation"])) + [(("pooled", a), P[P.allocation == a]) for a in ("G4", "G4_prop")]:
    r = {"dataset": ds_, "allocation": alloc, "n": len(g)}
    for lvl in (0.0075, 0.025, 0.05):
        for test in ("z", "signflip"):
            k = int((g[f"p_{test}"] <= lvl).sum())
            lo, hi = wilson_interval(k, len(g))
            r[f"{test}@{lvl}"] = f"{k / len(g):.4f} [{lo:.4f},{hi:.4f}]"
    r["corr_p"] = round(np.corrcoef(g.p_z, g.p_signflip)[0, 1], 3)
    rows.append(r)
pd.DataFrame(rows).to_csv(f"{A_DIR}/summary_R2_popcheck.csv", index=False)

# ----------------------------------------------------------------------------- R3
Pp = pd.concat([pd.read_csv(f"{A_DIR}/{ds}/seqpower_positions.csv").assign(dataset=ds) for ds in DS])
T = pd.concat([pd.read_csv(f"{A_DIR}/{ds}/truth.csv").assign(dataset=ds) for ds in DS])
lang = [c for c in T.columns if c.startswith("d_") and c not in ("d_pop", "d_en")]
T["max_nonen"] = T[lang].max(axis=1)
Pp = Pp.merge(T[["dataset", "group", "pair", "max_nonen"]], on=["dataset", "group", "pair"], how="left")
Pp["gate_base"] = np.where(Pp.gate.str.startswith("G4_prop"), "G4-prop", "G4")
rows = []
for (sch, gb, k), g in Pp.groupby(["schedule", "gate_base", "k"]):
    w = g[g.d_pop > 0.01].groupby(["dataset", "pair"]).block.mean()
    ne = g[g.max_nonen > 0.02].groupby(["dataset", "pair"]).block.mean()
    rows.append({"schedule": sch, "gate": gb, "k": k, "power_worse": round(w.mean(), 3), "n_worse": len(w),
                 "block_nonen_regressing": round(ne.mean(), 3), "n_nonen": len(ne)})
pd.DataFrame(rows).to_csv(f"{A_DIR}/summary_R3_positions.csv", index=False)
F = pd.concat([pd.read_csv(f"{A_DIR}/{ds}/seqpower_fwer.csv").assign(dataset=ds) for ds in DS])
fr = []
for sch, g in F.groupby("schedule"):
    k = int(g.any_block.sum())
    lo, hi = wilson_interval(k, len(g))
    fr.append({"schedule": sch, "fwer": f"{k / len(g):.4f} [{lo:.4f},{hi:.4f}]", "n_seq": len(g)})
pd.DataFrame(fr).to_csv(f"{A_DIR}/summary_R3_fwer.csv", index=False)
D = pd.concat([pd.read_csv(f"{A_DIR}/{ds}/seqpower_delay.csv").assign(dataset=ds) for ds in DS])
D["regressing"] = (D.d_pop > 0.01) | (D.max_d_lang > 0.02)
dr = []
for sch, g in D[D.regressing].groupby("schedule"):
    det = g.detected_at > 0
    dr.append({"schedule": sch, "sequences": len(g), "detected_by_20": round(det.mean(), 3), "delay_0": round((g.delay == 0).mean(), 3),
               "median_delay_if_detected": g.delay.median(), "mean_delay_if_detected": round(g.delay.mean(), 2),
               "false_block_before_regression": round(g.false_block_before.mean(), 4)})
pd.DataFrame(dr).to_csv(f"{A_DIR}/summary_R3_delay.csv", index=False)

# ----------------------------------------------------------------------------- R4 (grouped by model group: fixed sources differ)
rows = []
for ds in DS:
    s = pd.read_csv(f"{A_DIR}/{ds}/rtm_sim.csv")
    r = pd.read_csv(f"{RES}/{ds}/rtm.csv")
    r = r[r["mode"] == "t"]
    for (grp, cfg, pol), g in s.groupby(["group", "config", "policy"]):
        g2 = g[g.suite_size > 0]
        col = "replay" if pol == "replay" else "fixed"
        rr = r[(r.config == cfg) & (r.group == grp)].iloc[0]
        rows.append({"dataset": ds, "group": grp, "config": cfg, "suite": pol, "eq4_predicted": rr[f"predicted_rerun_fail_rate_on_{col}"],
                     "fig2_observed": rr[f"observed_rerun_fail_rate_on_{col}"], "sim_per_suite_mean": (g2.rerun_fails / g2.suite_size).mean(),
                     "sim_pooled": g2.rerun_fails.sum() / g2.suite_size.sum(), "mean_unique_incidents": g.unique_incidents.mean(),
                     "share_capped_at_300": (g.unique_incidents > 300).mean(), "mean_suite_size": g.suite_size.mean(),
                     "windows_empty_suite": int((g.suite_size == 0).sum())})
d = pd.DataFrame(rows)
for a in ("fig2_observed", "sim_per_suite_mean", "sim_pooled"):
    d[f"|{a}-eq4|"] = (d[a] - d.eq4_predicted).abs()
d["|per_suite-pooled|"] = (d.sim_per_suite_mean - d.sim_pooled).abs()
d.to_csv(f"{A_DIR}/summary_R4.csv", index=False)

# ----------------------------------------------------------------------------- R6 cost
rows = []
for ds in DS:
    m = pd.read_csv(f"{RES}/{ds}/raw/main.csv", usecols=["mode", "kind", "gate", "policy", "block", "cost", "reason"])
    g = m[(m["mode"] == "t") & (m.gate == "G4_stratified")]
    ran = g.reason.fillna("").isin(["", "recurrence"])
    sz = ((g.cost - 4000) / 2)[ran]
    rows.append({"dataset": ds, "decisions": len(g), "mean_calls": round(g.cost.mean(), 1), "share_recurrence_ran": round(ran.mean(), 3),
                 "mean_fixed_suite_size_when_ran": round(sz.mean(), 1), "min_suite": int(sz.min()), "max_suite": int(sz.max()),
                 "share_block_by_recurrence": round((g.reason == "recurrence").mean(), 4),
                 "aa_mean_calls": round(g[g.kind == "aa"].cost.mean(), 1), "real_mean_calls": round(g[g.kind == "real"].cost.mean(), 1)})
pd.DataFrame(rows).to_csv(f"{A_DIR}/r6_g4_cost.csv", index=False)
print("done", A_DIR)
