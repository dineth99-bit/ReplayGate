"""O1: paired uncertainty for the G4 component ablation (results/matched/<ds>/ablation.csv).
For pairs of floor-allocation subsets (lang vs lang+rec, lang+rec vs full, lang vs full, and the prop
counterparts), the pooled difference with a paired configuration bootstrap (configs resampled jointly for
both subsets and all languages, as in the R1 paired differences):
  - nonen_miss_mean: difference of the non-English mean miss rate exactly as in Table 4 (mean over
    languages of the per-language mean over pairs);
  - nonen_miss_units: mean paired difference over (pair x non-English language) units (R1 estimator);
  - power, anylang (disagreement with the any-language label): per-pair paired differences;
  - aa: A/A difference with a replicate-level paired Wilson-free normal interval (same replicates).
Writes results/robustness/O1_ablation_paired.csv. Usage: .venv/bin/python experiments/robustness/ablation_paired.py"""
import numpy as np
import pandas as pd

from replaygate.analysis.pooled import _units, config_bootstrap

A = "results/matched"
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
NB, SEED = 2000, 0
U = pd.concat([_units(pd.read_csv(f"{A}/{ds}/ablation.csv"), pd.read_csv(f"{A}/{ds}/truth.csv"), 0.01, 0.02).assign(dataset=ds)
               for ds in DS])
U = U[U["mode"] == "t"]
U["cluster"] = U["pair"].str.split("->").str[-1]
AB = pd.concat([pd.read_csv(f"{A}/{ds}/ablation.csv").assign(dataset=ds) for ds in DS])
AB = AB[(AB["mode"] == "t") & (AB.kind == "aa")]

COMPS = [("lang", "lang+rec"), ("lang+rec", "full"), ("lang", "full"), ("pop+lang", "full"), ("rec", "lang+rec")]


def nonen_mean_diff(ga, gb):
    lb = U[(U.metric == "language_blind_miss") & (U.language != "en")]
    piv = lb.pivot_table(index=["dataset", "pair", "language", "cluster"], columns="gate", values="value")[[ga, gb]].dropna()
    piv = piv.reset_index()
    langs = sorted(piv.language.unique())

    def stat(w):
        per = []
        for l in langs:
            x = piv[piv.language == l]
            ww = x.cluster.map(w).fillna(0).to_numpy()
            if ww.sum() > 0:
                per.append((((x[ga] - x[gb]).to_numpy()) * ww).sum() / ww.sum())
        return np.mean(per)
    ids = piv.cluster.unique()
    est = stat(pd.Series(1.0, index=ids))
    rng = np.random.default_rng(SEED)
    draws = [stat(pd.Series(rng.choice(ids, size=len(ids))).value_counts()) for _ in range(NB)]
    return est, np.quantile(draws, 0.025), np.quantile(draws, 0.975), len(piv)


rows = []
for alloc in ("floor", "prop"):
    for a, b in COMPS:
        ga, gb = f"abl_{alloc}_{a}", f"abl_{alloc}_{b}"
        est, lo, hi, n = nonen_mean_diff(ga, gb)
        rows.append({"allocation": alloc, "comparison": f"{a} - {b}", "metric": "nonen_miss_mean", "diff": est,
                     "ci_low": lo, "ci_high": hi, "units": n})
        for metric, lang in (("language_blind_miss", None), ("power", "-"), ("disagreement_any_language", "-")):
            sub = U[(U.metric == metric) & (((U.language != "en") & (U.language != "-")) if lang is None else (U.language == lang))]
            piv = sub.pivot_table(index=["dataset", "pair", "language"], columns="gate", values="value")
            d = (piv[ga] - piv[gb]).dropna()
            cl = d.index.get_level_values("pair").str.split("->").str[-1].to_numpy()
            est, lo, hi = config_bootstrap(d.to_numpy(), cl, NB, SEED)
            name = {"language_blind_miss": "nonen_miss_units", "power": "power", "disagreement_any_language": "anylang"}[metric]
            rows.append({"allocation": alloc, "comparison": f"{a} - {b}", "metric": name, "diff": est, "ci_low": lo,
                         "ci_high": hi, "units": len(d)})
        xa = AB[AB.gate == ga].set_index(["dataset", "group", "rep"]).block.astype(float)
        xb = AB[AB.gate == gb].set_index(["dataset", "group", "rep"]).block.astype(float)
        d = (xa - xb).dropna()
        se = d.std(ddof=1) / np.sqrt(len(d))
        rows.append({"allocation": alloc, "comparison": f"{a} - {b}", "metric": "aa", "diff": d.mean(),
                     "ci_low": d.mean() - 1.96 * se, "ci_high": d.mean() + 1.96 * se, "units": len(d)})
out = pd.DataFrame(rows)
out.to_csv("results/robustness/O1_ablation_paired.csv", index=False)
print(out.round(4).to_string())
