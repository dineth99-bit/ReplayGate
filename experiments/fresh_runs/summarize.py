"""E1 summary: stored vs fresh gate outcomes on our benchmark, for the groups run by experiments/fresh_runs/run.py.
Both runs use identical random draws (verified: with the stored runs in place of the fresh ones, run_fresh.py's
world reproduces results/matched/ours/matched.csv exactly), so differences come only from the gate outcomes.
Writes results/fresh_runs/summary.json, pair_agreement.csv, metrics.csv, metric_diffs.csv, rtm_oos.csv."""
import json
import os

import numpy as np
import pandas as pd

from replaygate.analysis.pooled import _units, config_bootstrap, pooled_release_metrics
from replaygate.stats import wilson_interval

F = os.environ.get("RG_FRESH_OUT", "results/fresh_runs")
cov = json.load(open(f"{F}/coverage.json"))
groups = cov["groups"]
T = pd.read_csv("results/matched/ours/truth.csv")
T = T[T.group.isin(groups)]
src = {"stored": {k: pd.read_csv(f"results/matched/ours/{k}.csv") for k in ("matched", "ablation", "rtm_sim")},
       "fresh": {k: pd.read_csv(f"{F}/{k}.csv") for k in ("matched", "ablation", "rtm_sim")}}
for v in src.values():
    for k in v:
        v[k] = v[k][v[k].group.isin(groups)]
assert len(src["stored"]["matched"]) == len(src["fresh"]["matched"])
GATES = [("G2_fresh_replay", "replay_fixed"), ("G3_representative", "-"), ("G3L_per_language", "-"), ("G3L_corrected", "-"),
         ("G4_stratified", "-"), ("G4_prop", "-"), ("G4_margin", "-"), ("abl_floor_lang", "-"), ("abl_floor_lang+rec", "-")]


def table(kind):
    m = pd.concat([src[kind]["matched"], src[kind]["ablation"][src[kind]["ablation"].gate.isin(["abl_floor_lang", "abl_floor_lang+rec"])]])
    return m


M = {k: table(k) for k in ("stored", "fresh")}
# per-pair agreement
rows = []
for g, pol in GATES:
    a = M["stored"].query("kind == 'real' and gate == @g and policy == @pol").groupby("pair").block.mean()
    b = M["fresh"].query("kind == 'real' and gate == @g and policy == @pol").groupby("pair").block.mean()
    d = (b - a).dropna()
    rows.append({"gate": g, "policy": pol, "pairs": len(d), "mean_abs_diff": d.abs().mean(), "max_abs_diff": d.abs().max(),
                 "corr": np.corrcoef(a[d.index], b[d.index])[0, 1], "mean_diff": d.mean()})
PA = pd.DataFrame(rows)
PA.to_csv(f"{F}/pair_agreement.csv", index=False)

# metrics on our benchmark (pooled over the groups), stored vs fresh, with paired configuration-bootstrap differences
met = []
pools = {k: pooled_release_metrics({"ours": (M[k], T)}, 0.01, 0.02, 2000, 0) for k in M}
for g, pol in GATES:
    for k in M:
        aa = M[k].query("kind == 'aa' and gate == @g and policy == @pol")
        lo, hi = wilson_interval(int(aa.block.sum()), len(aa))
        pr = pools[k][(pools[k]["mode"] == "t") & (pools[k].gate == g) & (pools[k].policy == pol)]
        get = lambda m_, l_="-": pr[(pr.metric == m_) & (pr.language == l_)].iloc[0]  # noqa: E731
        p_, ne, dis = get("power"), get("language_blind_miss", "non-English mean"), get("disagreement_any_language")
        met.append({"outcomes": k, "gate": g, "policy": pol, "aa": aa.block.mean(), "aa_lo": lo, "aa_hi": hi, "power": p_.rate,
                    "nonen_miss": ne.rate, "nonen_lo": ne.ci_low, "nonen_hi": ne.ci_high, "anylang": dis.rate,
                    "n_power_pairs": int(p_.n_pairs), "n_nonen_pairs": int(ne.n_pairs)})
MET = pd.DataFrame(met)
MET.to_csv(f"{F}/metrics.csv", index=False)

U = {k: _units(M[k], T, 0.01, 0.02) for k in M}
diffs = []
for metric, lang in (("language_blind_miss", None), ("power", "-"), ("disagreement_any_language", "-")):
    sel = lambda u: u[(u.metric == metric) & (((u.language != "en") & (u.language != "-")) if lang is None else (u.language == lang))]  # noqa: E731
    piv = {k: sel(U[k]).pivot_table(index=["pair", "language"], columns=["gate", "policy"], values="value") for k in U}
    for g, pol in GATES:
        d = (piv["fresh"][(g, pol)] - piv["stored"][(g, pol)]).dropna()
        cl = d.index.get_level_values("pair").str.split("->").str[-1].to_numpy()
        est, lo, hi = config_bootstrap(d.to_numpy(), cl, 2000, 0)
        diffs.append({"metric": metric, "gate": g, "policy": pol, "fresh_minus_stored": est, "ci_low": lo, "ci_high": hi, "units": len(d)})
    # the comparison the paper rests on: G4 - G3 (and G4 - G2 fixed) under each outcome set
    for a, b in ((("G4_stratified", "-"), ("G3_representative", "-")), (("G4_stratified", "-"), ("G2_fresh_replay", "replay_fixed"))):
        for k in piv:
            d = (piv[k][a] - piv[k][b]).dropna()
            cl = d.index.get_level_values("pair").str.split("->").str[-1].to_numpy()
            est, lo, hi = config_bootstrap(d.to_numpy(), cl, 2000, 0)
            diffs.append({"metric": metric, "gate": f"{a[0]} - {b[0]}", "policy": k, "fresh_minus_stored": est, "ci_low": lo,
                          "ci_high": hi, "units": len(d)})
DF = pd.DataFrame(diffs)
DF.to_csv(f"{F}/metric_diffs.csv", index=False)

# Equation 4 out of sample: prediction from the stored pools, observation from fresh reruns (and from stored reruns)
pred = pd.read_csv(f"{F}/rtm_pred_stored.csv")
pred = pred[pred.group.isin(groups)]
rr = []
for k in ("stored", "fresh"):
    x = src[k]["rtm_sim"].query("suite_size > 0").assign(rate=lambda d: d.rerun_fails / d.suite_size)
    obs = x.groupby(["group", "config", "policy"]).rate.mean().rename(f"obs_{k}").reset_index()
    rr.append(obs)
R = rr[0].merge(rr[1], on=["group", "config", "policy"])
pl = pred.melt(id_vars=["group", "config"], value_vars=["predicted_rerun_fail_rate_on_replay", "predicted_rerun_fail_rate_on_fixed"],
               var_name="policy", value_name="pred")
pl["policy"] = pl.policy.map({"predicted_rerun_fail_rate_on_replay": "replay", "predicted_rerun_fail_rate_on_fixed": "replay_fixed"})
R = R.merge(pl, on=["group", "config", "policy"])
R["gap_fresh"] = (R.obs_fresh - R.pred).abs()
R["gap_stored"] = (R.obs_stored - R.pred).abs()
R.to_csv(f"{F}/rtm_oos.csv", index=False)

case = {}
for k in M:
    x = M[k].query("kind == 'real' and pair == 'qwen3-8b-bf16->qwen3-8b-q4'")
    case[k] = {f"{g}/{p}": float(x[(x.gate == g) & (x.policy == p)].block.mean()) for g, p in GATES if len(x[(x.gate == g) & (x.policy == p)])}
summary = {"groups": groups, "fresh_runs": cov["fresh_runs"],
           "n_configs": int(sum(cov["complete_configs"].values())),
           "pairs": int(PA.pairs.max()), "rtm_max_gap_fresh": float(R.gap_fresh.max()), "rtm_max_gap_stored": float(R.gap_stored.max()),
           "rtm_mean_gap_fresh": float(R.gap_fresh.mean()), "case": case}
json.dump(summary, open(f"{F}/summary.json", "w"), indent=1)
pd.set_option("display.width", 200)
print(PA.round(3).to_string())
print(MET.round(3).to_string())
print(DF.round(3).to_string())
print(R.round(3).to_string())
print(json.dumps(summary, indent=1))
