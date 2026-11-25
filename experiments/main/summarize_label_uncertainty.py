"""R5: label uncertainty for the any-language target. (1) any-language disagreement on pairs whose
every label is stable (runs-only bootstrap, results/<ds>/truth_uncertainty.csv); (2) joint bootstrap
over truth-pool runs (all datasets, one draw recomputes every label) for the differences G4 - G3 and
G4 - G4_prop in pooled any-language disagreement; (3) language-blind miss split by regression size
(near-threshold 2-5 points vs strong > 5 points). Usage: python experiments/main/summarize_label_uncertainty.py"""
import os
BANKS = os.environ.get("RG_BANKS", "data/banks")      # RG_BANKS / RG_A / RG_RESULTS select inputs/outputs
A_DIR = os.environ.get("RG_A", "results/matched")
RES = os.environ.get("RG_RESULTS", "results/main")
import numpy as np
import pandas as pd

from replaygate.analysis import report
from replaygate.analysis.experiments import AnalysisConfig, _pairs
from replaygate.analysis.world import World
from replaygate.bank.store import Bank

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
EPS, EPS_L = 0.01, 0.02
G = [("G2_fresh_replay", "replay_fixed", "G2 fixed"), ("G3_representative", "-", "G3"), ("G4_stratified", "-", "G4"),
     ("G4_prop", "-", "G4-prop"), ("G3L_corrected", "-", "G3L-corrected")]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
out = []
# (1) stable labels
for ds in DS:
    m = pd.read_csv(f"{A_DIR}/{ds}/matched.csv")
    t = pd.read_csv(f"{A_DIR}/{ds}/truth.csv")
    tu = pd.read_csv(f"{RES}/{ds}/truth_uncertainty.csv").query("mode == 't'")
    allst = tu.groupby("pair")["stable"].all()
    ok = allst[allst].index
    for sub, name in ((t, "all pairs"), (t[t["pair"].isin(ok)], "all labels stable")):
        d = report.disagreement(m[m["pair"].isin(sub["pair"]) | (m["kind"] == "aa")], sub, EPS, EPS_L)
        for g, pol, gn in G:
            x = d[(d.gate == g) & (d.policy == pol) & (d.truth_label == "any_language")]
            if len(x):
                out.append({"dataset": ds, "subset": name, "gate": gn, "rate": x.rate.iloc[0], "ci_low": x.ci_low.iloc[0],
                            "ci_high": x.ci_high.iloc[0], "n_pairs": x.n_pairs.iloc[0]})
S = pd.DataFrame(out)
S.to_csv(f"{A_DIR}/summary_R5_stable.csv", index=False)
print(S.pivot_table(index=["dataset", "subset"], columns="gate", values="rate").round(3).to_string())
print(S.pivot_table(index=["dataset", "subset"], columns="gate", values="n_pairs").iloc[:, :1].to_string())

# (2) joint bootstrap over truth runs
B = 500
rng = np.random.default_rng(0)
units = []   # one row per (dataset, pair): per-gate block rate, and how to recompute its labels
worlds = {}
for ds in DS:
    bank = Bank.load(f"{BANKS}/bank_{ds}.npz")
    bank.fill_missing(np.random.default_rng(cfg.seed))
    mask = bank.items["validated"].astype(object).ne(False).to_numpy()
    w = World(bank, "t", cfg.traffic, item_mask=mask, pool_fractions=cfg.pool_fractions)
    worlds[ds] = w
    m = pd.read_csv(f"{A_DIR}/{ds}/matched.csv").query("kind == 'real'")
    br = m.groupby(["pair", "gate", "policy"])["block"].mean()
    for group in bank.groups:
        base, pairs = _pairs(w, group)
        for _, cand, _ in pairs:
            pair = f"{bank.configs[base]['name']}->{bank.configs[cand]['name']}"
            units.append({"ds": ds, "base": base, "cand": cand, "pair": pair,
                          **{gn: br.loc[(pair, g, pol)] for g, pol, gn in G}})
U = pd.DataFrame(units)


def labels(w, base, cand, runs_b, runs_c):
    pb = w.f[base][np.arange(w.n)[:, None], runs_b].mean(axis=1)
    pc = w.f[cand][np.arange(w.n)[:, None], runs_c].mean(axis=1)
    d = pc - pb
    dpop = float(w.w @ d)
    dl = max(float(w.lang_w[l] @ d[idx]) for l, idx in w.lang_items.items())
    return dpop, dl


def any_dis(should, clear, rates):
    wrong = np.where(should, 1 - rates, rates)
    return wrong[clear].mean() if clear.any() else np.nan


point = []
for u in U.itertuples():
    w = worlds[u.ds]
    tr = np.asarray(w.pools.truth)
    full = np.tile(tr, (w.n, 1))
    point.append(labels(w, u.base, u.cand, full, full))
pt = np.array(point)
should0 = (pt[:, 0] > EPS) | (pt[:, 1] > EPS_L)
clear0 = should0 | ((pt[:, 0] <= 0) & (pt[:, 1] <= 0))
est = {gn: any_dis(should0, clear0, U[gn].to_numpy()) for _, _, gn in G}
draws = {k: [] for k in ("G4-G3", "G4-G4prop", "G4-G2fixed", "G4prop-G3")}
for b in range(B):
    lab = []
    rb = {}
    for u in U.itertuples():
        w = worlds[u.ds]
        tr = np.asarray(w.pools.truth)
        key = (u.ds, u.base), (u.ds, u.cand)
        for kk, cfg_i in zip(key, (u.base, u.cand)):
            if kk not in rb:
                rb[kk] = tr[rng.integers(0, len(tr), (w.n, len(tr)))]
        lab.append(labels(w, u.base, u.cand, rb[key[0]], rb[key[1]]))
    lab = np.array(lab)
    sh = (lab[:, 0] > EPS) | (lab[:, 1] > EPS_L)
    cl = sh | ((lab[:, 0] <= 0) & (lab[:, 1] <= 0))
    v = {gn: any_dis(sh, cl, U[gn].to_numpy()) for _, _, gn in G}
    draws["G4-G3"].append(v["G4"] - v["G3"]); draws["G4-G4prop"].append(v["G4"] - v["G4-prop"])
    draws["G4-G2fixed"].append(v["G4"] - v["G2 fixed"]); draws["G4prop-G3"].append(v["G4-prop"] - v["G3"])
rows = [{"comparison": k, "point": {"G4-G3": est["G4"] - est["G3"], "G4-G4prop": est["G4"] - est["G4-prop"],
                                    "G4-G2fixed": est["G4"] - est["G2 fixed"], "G4prop-G3": est["G4-prop"] - est["G3"]}[k],
         "ci_low": np.quantile(v, 0.025), "ci_high": np.quantile(v, 0.975), "draws": B} for k, v in draws.items()]
J = pd.DataFrame(rows)
J.to_csv(f"{A_DIR}/summary_R5_joint_bootstrap.csv", index=False)
print("\npooled any-language disagreement (all datasets, all pairs, equal weight per pair):", {k: round(v, 3) for k, v in est.items()})
print(J.round(3).to_string(index=False))

# (3) near-threshold vs strong language regressions
rows = []
for ds in DS:
    m = pd.read_csv(f"{A_DIR}/{ds}/matched.csv").query("kind == 'real'")
    t = pd.read_csv(f"{A_DIR}/{ds}/truth.csv")
    br = m.groupby(["pair", "gate", "policy"])["block"].mean()
    for r in t.itertuples():
        for l in [c[2:] for c in t.columns if c.startswith("d_") and c not in ("d_pop", "d_en")]:
            d = getattr(r, f"d_{l}")
            if pd.isna(d) or d <= EPS_L:
                continue
            for g, pol, gn in G:
                rows.append({"dataset": ds, "pair": r.pair, "language": l, "d": d,
                             "stratum": "near (2-5 pts)" if d <= 0.05 else "strong (>5 pts)", "gate": gn,
                             "miss": 1 - br.loc[(r.pair, g, pol)]})
N = pd.DataFrame(rows)
N.to_csv(f"{A_DIR}/summary_R5_strength.csv", index=False)
print(N.groupby(["stratum", "gate"]).agg(miss=("miss", "mean"), units=("miss", "size")).round(3).unstack(0).to_string())
