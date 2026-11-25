"""estimated vs certified truth labels. A label (pair x quantity: d_pop or one d_l) is
  certified regression   its 95% interval lies above the threshold (1 point population, 2 points language)
  certified absence      its 95% interval lies at or below the threshold
  uncertain              otherwise
using the independent new-run interval for the 207 validated labels (results/label_validation/labels_validated.csv) and the
bootstrap over items and truth-pool runs for every other label (results/main/<ds>/truth_uncertainty__items_runs.csv).
The main gate comparisons (results/calibration/<ds>/clustered_main.csv) are then recomputed on certified labels only:
non-English miss over certified language regressions, power over certified population regressions, any-language
disagreement over pairs whose every label is certified. Writes results/calibration/CERT_labels.csv, CERT_counts.csv,
CERT_metrics.csv."""
import numpy as np
import pandas as pd

from replaygate.analysis.pooled import _units, config_bootstrap

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
EPS, EPS_L = 0.01, 0.02
GATES = ["G2_fixed", "G3_clustered", "G3L-corrected_clustered", "lang+rec_clustered", "G4_clustered", "G4_naive", "G3_naive"]
val = pd.read_csv("results/label_validation/labels_validated.csv")
val = val[val.why != "placebo (arithmetic)"].drop_duplicates(["dataset", "pair", "quantity"])
lab_rows, met_rows = [], []
units_all = []
for ds in DS:
    tu = pd.read_csv(f"results/main/{ds}/truth_uncertainty__items_runs.csv").query("mode == 't'")
    T = pd.read_csv(f"results/matched/{ds}/truth.csv")
    v = val[val.dataset == ds].set_index(["pair", "quantity"])
    cls = {}
    for _, r in tu.iterrows():
        thr = EPS if r.quantity == "d_pop" else EPS_L
        lo, hi, src = r.ci_low, r.ci_high, "items+runs bootstrap"
        if (r.pair, r.quantity) in v.index:
            x = v.loc[(r.pair, r.quantity)]
            lo, hi, src = x.new_lo, x.new_hi, "24 new runs"
        c = "regression" if lo > thr else ("absence" if hi <= thr else "uncertain")
        cls[(r.pair, r.quantity)] = c
        lab_rows.append({"dataset": ds, "pair": r.pair, "quantity": r.quantity, "estimate": r.estimate, "ci_low": lo,
                         "ci_high": hi, "source": src, "class": c})
    qcols = [c for c in T.columns if c.startswith("d_")]
    Tm = T.copy()
    for i, r in Tm.iterrows():
        for q in qcols:
            if cls.get((r.pair, q), "uncertain") == "uncertain":
                Tm.loc[i, q] = np.nan
    M = pd.read_csv(f"results/calibration/{ds}/clustered_main.csv")
    M = M[M.gate.isin(GATES)].drop(columns=["d_pop"])     # labels come from the (certified) truth table only
    u = _units(M, Tm, EPS, EPS_L)
    # disagreement only over pairs with every label certified
    full = Tm.dropna(subset=qcols).pair
    u = u[(u.metric != "disagreement_any_language") | u.pair.isin(full)]
    u = u[u.metric != "disagreement_population"]
    units_all.append(u.assign(dataset=ds))
L = pd.DataFrame(lab_rows)
L.to_csv("results/calibration/CERT_labels.csv", index=False)
cnt = L.assign(kind=np.where(L.quantity == "d_pop", "population", "language")).groupby(["kind", "class"]).size().unstack(fill_value=0)
cnt.to_csv("results/calibration/CERT_counts.csv")
print(cnt)
U = pd.concat(units_all, ignore_index=True)
U["cluster"] = U.pair.str.split("->").str[-1]
for g in GATES:
    for m in ("power", "disagreement_any_language"):
        x = U[(U.gate == g) & (U.metric == m)]
        est, lo, hi = config_bootstrap(x.value.to_numpy(), x.cluster.to_numpy(), 2000, 0)
        met_rows.append({"gate": g, "metric": m, "rate": est, "ci_low": lo, "ci_high": hi, "n_units": len(x)})
    lb = U[(U.gate == g) & (U.metric == "language_blind_miss") & (U.language != "en")]
    langs = sorted(lb.language.unique())
    est = np.mean([lb[lb.language == l].value.mean() for l in langs])
    ids = lb.cluster.unique()
    rng = np.random.default_rng(0)
    draws = []
    for _ in range(2000):
        c = pd.Series(rng.choice(ids, len(ids))).value_counts()
        per = []
        for l in langs:
            y = lb[(lb.language == l) & lb.cluster.isin(c.index)]
            if len(y):
                w = y.cluster.map(c).to_numpy()
                per.append((y.value.to_numpy() * w).sum() / w.sum())
        draws.append(np.mean(per))
    met_rows.append({"gate": g, "metric": "nonen_miss", "rate": est, "ci_low": np.quantile(draws, 0.025),
                     "ci_high": np.quantile(draws, 0.975), "n_units": len(lb)})
R = pd.DataFrame(met_rows)
R.to_csv("results/calibration/CERT_metrics.csv", index=False)
print(R.pivot_table(index="gate", columns="metric", values="rate").round(3))
print(R[R.metric == "nonen_miss"][["gate", "rate", "ci_low", "ci_high", "n_units"]].round(3))

# paired differences on certified language regressions (non-English miss), configuration bootstrap
pr = []
for a, b in (("G4_clustered", "G2_fixed"), ("G4_clustered", "G3_clustered"), ("lang+rec_clustered", "G2_fixed")):
    la = U[(U.gate == a) & (U.metric == "language_blind_miss") & (U.language != "en")].set_index(["dataset", "pair", "language"])
    lb2 = U[(U.gate == b) & (U.metric == "language_blind_miss") & (U.language != "en")].set_index(["dataset", "pair", "language"])
    j = la[["value", "cluster"]].join(lb2[["value"]], rsuffix="_b", how="inner").reset_index()
    j["d"] = j.value - j.value_b

    def stat(x, c=None):
        w = np.ones(len(x)) if c is None else x.cluster.map(c).fillna(0).to_numpy()
        return np.mean([np.average(x[x.language == l].d, weights=w[x.language.to_numpy() == l])
                        for l in sorted(x.language.unique()) if w[x.language.to_numpy() == l].sum() > 0])
    ids = j.cluster.unique()
    rng = np.random.default_rng(1)
    dr = [stat(j, pd.Series(rng.choice(ids, len(ids))).value_counts()) for _ in range(2000)]
    pr.append({"contrast": f"{a} - {b}", "diff": stat(j), "ci_low": np.quantile(dr, 0.025), "ci_high": np.quantile(dr, 0.975),
               "n_units": len(j)})
pd.DataFrame(pr).to_csv("results/calibration/CERT_paired.csv", index=False)
print(pd.DataFrame(pr).round(3))
