"""Summary: detection (power), non-English miss, any-language disagreement, A/A, calls and language coverage
for the full default fixed suite, its size-matched random subsets and the curated suite (G2, lang+rec, full G4),
pooled over datasets, plus PAIRED differences (curated - random, random - full, curated - full) with the
configuration bootstrap: in each bootstrap draw both policies use the same resampled configurations.
Truth labels: results/matched/<ds>/truth.csv (declared weights). Writes results/curation/P5_curation.csv, P5_paired.csv."""
import numpy as np
import pandas as pd

from replaygate.analysis.pooled import _units, pooled_release_metrics
from replaygate.stats import wilson_interval

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
EPS, EPS_L, NB = 0.01, 0.02, 2000
M = {ds: pd.read_csv(f"results/curation/{ds}/curation_vs_size.csv") for ds in DS}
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
                 "anylang_hi": dis[2], "mean_cost": x.cost.mean(), "mean_suite": x.suite_size.mean(),
                 "langs_present": x.langs_present.mean(), "nonen_share": x.nonen_share.mean()})
S = pd.DataFrame(rows)
S.to_csv("results/curation/P5_curation.csv", index=False)
print(S.round(3).to_string())

# ---- paired differences
U = pd.concat([_units(m, T[ds], EPS, EPS_L).assign(dataset=ds) for ds, m in M.items()], ignore_index=True)
U["cluster"] = U["pair"].str.split("->").str[-1]
U["key"] = U["dataset"] + "|" + U["pair"]
rng = np.random.default_rng(0)
ids = np.unique(U["cluster"])
picks = [pd.Series(rng.choice(ids, size=len(ids), replace=True)).value_counts() for _ in range(NB)]


def stat(u, cnt=None):
    """power and any-language disagreement: mean over pairs; non-English miss: mean over languages of the
    per-language mean over pairs; with cnt, pairs weighted by their configuration's bootstrap count."""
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
for fam in ("G2", "lang+rec", "full"):
    for a, b in (("cur", "rand"), ("rand", "full"), ("cur", "full")):
        ua, ub = U[U.gate == f"{fam}_{a}"], U[U.gate == f"{fam}_{b}"]
        common = set(ua.key + ua.metric + ua.language) & set(ub.key + ub.metric + ub.language)
        ua = ua[(ua.key + ua.metric + ua.language).isin(common)]
        ub = ub[(ub.key + ub.metric + ub.language).isin(common)]
        est = {k: stat(ua)[k] - stat(ub)[k] for k in ("power", "nonen_miss", "disagreement_any_language")}
        draws = [{k: stat(ua, c)[k] - stat(ub, c)[k] for k in est} for c in picks]
        D = pd.DataFrame(draws)
        for k, v in est.items():
            prow.append({"family": fam, "contrast": f"{a} - {b}", "metric": k, "diff": v,
                         "ci_low": D[k].quantile(0.025), "ci_high": D[k].quantile(0.975)})
Pd = pd.DataFrame(prow)
Pd.to_csv("results/curation/P5_paired.csv", index=False)
print(Pd.round(3).to_string())
