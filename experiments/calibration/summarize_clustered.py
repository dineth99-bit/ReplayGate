"""pooled metrics of the main gate comparisons with naive and item-clustered tests
(results/calibration/<ds>/clustered_main.csv), and paired differences with the configuration bootstrap (both gates use the
same resampled configurations in each draw). Truth labels: results/matched/<ds>/truth.csv. Writes
results/calibration/CL_metrics.csv and CL_paired.csv."""
import numpy as np
import pandas as pd

from replaygate.analysis.pooled import _units, pooled_release_metrics
from replaygate.stats import wilson_interval

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
EPS, EPS_L, NB = 0.01, 0.02, 2000
M = {ds: pd.read_csv(f"results/calibration/{ds}/clustered_main.csv") for ds in DS}
T = {ds: pd.read_csv(f"results/matched/{ds}/truth.csv") for ds in DS}
pool = pooled_release_metrics({ds: (M[ds], T[ds]) for ds in DS}, EPS, EPS_L, NB, 0)
allm = pd.concat([m.assign(dataset=ds) for ds, m in M.items()])
rows = []
for g, x in allm.groupby("gate"):
    aa = x[x.kind == "aa"]
    k, n = int(aa.block.sum()), len(aa)
    lo, hi = wilson_interval(k, n)
    pr = pool[pool.gate == g]
    get = lambda m, l="-": pr[(pr.metric == m) & (pr.language == l)][["rate", "ci_low", "ci_high"]].iloc[0].tolist()  # noqa: E731
    p, ne, dis = get("power"), get("language_blind_miss", "non-English mean"), get("disagreement_any_language")
    rows.append({"gate": g, "aa": k / n, "aa_lo": lo, "aa_hi": hi, "power": p[0], "power_lo": p[1], "power_hi": p[2],
                 "nonen_miss": ne[0], "nonen_lo": ne[1], "nonen_hi": ne[2], "anylang": dis[0], "anylang_lo": dis[1],
                 "anylang_hi": dis[2], "mean_cost": x.cost.mean()})
S = pd.DataFrame(rows)
S.to_csv("results/calibration/CL_metrics.csv", index=False)
print(S.round(3).to_string())

U = pd.concat([_units(m, T[ds], EPS, EPS_L).assign(dataset=ds) for ds, m in M.items()], ignore_index=True)
U["cluster"] = U["pair"].str.split("->").str[-1]
U["key"] = U["dataset"] + "|" + U["pair"] + "|" + U["metric"] + "|" + U["language"]
rng = np.random.default_rng(0)
ids = np.unique(U["cluster"])
picks = [pd.Series(rng.choice(ids, size=len(ids), replace=True)).value_counts() for _ in range(NB)]


def stat(u, cnt=None):
    def wmean(v):
        if cnt is None:
            return v["value"].mean()
        w = v["cluster"].map(cnt).fillna(0).to_numpy()
        return float((v["value"].to_numpy() * w).sum() / w.sum()) if w.sum() else np.nan
    out = {m: wmean(u[u.metric == m]) for m in ("power", "disagreement_any_language")}
    lb = u[(u.metric == "language_blind_miss") & (u.language != "en")]
    out["nonen_miss"] = np.nanmean([wmean(lb[lb.language == l]) for l in sorted(lb.language.unique())])
    return out


prow = []
for a, b in (("G4_clustered", "G3_clustered"), ("G4_clustered", "G2_fixed"), ("lang+rec_clustered", "G3L-corrected_clustered"),
             ("G4_clustered", "lang+rec_clustered"), ("G3L-corrected_clustered", "G3_clustered"), ("G4_clustered", "G4_naive"),
             ("G3_clustered", "G3_naive"), ("G4_clustered", "G4-prop_clustered"), ("G4_clustered", "G2_fixed_a025")):
    ua, ub = U[U.gate == a], U[U.gate == b]
    common = set(ua.key) & set(ub.key)
    ua, ub = ua[ua.key.isin(common)], ub[ub.key.isin(common)]
    est = {k: stat(ua)[k] - stat(ub)[k] for k in ("power", "nonen_miss", "disagreement_any_language")}
    D = pd.DataFrame([{k: stat(ua, c)[k] - stat(ub, c)[k] for k in est} for c in picks])
    for k, v in est.items():
        prow.append({"contrast": f"{a} - {b}", "metric": k, "diff": v, "ci_low": D[k].quantile(0.025), "ci_high": D[k].quantile(0.975)})
P = pd.DataFrame(prow)
P.to_csv("results/calibration/CL_paired.csv", index=False)
print(P.round(3).to_string())

# ---- per dataset and per model group (non-English miss, any-language disagreement, power, A/A)
sub = []
for by in ("dataset", "group"):
    for key in sorted(allm[by].unique()):
        mm = {ds: M[ds][M[ds][by] == key] if by == "group" else M[ds] for ds in (DS if by == "group" else [key])}
        mm = {k: v for k, v in mm.items() if len(v)}
        pl = pooled_release_metrics({ds: (m, T[ds]) for ds, m in mm.items()}, EPS, EPS_L, 500, 0)
        for g in ("G2_fixed", "G3_clustered", "G4_clustered", "lang+rec_clustered", "G3_naive", "G4_naive"):
            pr = pl[pl.gate == g]
            aa = pd.concat(mm.values())
            aa = aa[(aa.gate == g) & (aa.kind == "aa")]

            def v(m, l="-"):
                y = pr[(pr.metric == m) & (pr.language == l)]
                return float(y.rate.iloc[0]) if len(y) else np.nan
            sub.append({"by": by, "key": key, "gate": g, "aa": aa.block.mean() if len(aa) else np.nan, "power": v("power"),
                        "nonen_miss": v("language_blind_miss", "non-English mean"), "anylang": v("disagreement_any_language")})
pd.DataFrame(sub).to_csv("results/calibration/CL_breakdown.csv", index=False)
print(pd.DataFrame(sub).pivot_table(index=["by", "key"], columns="gate", values="nonen_miss").round(3))
