"""O2: block rates on gray-zone releases, which the disagreement metrics exclude.
Classes of real release pairs by their truth labels (eps 1 point, eps_lang 2 points):
  improved         d_pop <= 0 and every d_lang <= 0 (no change for the worse anywhere)
  gray_population  0 < d_pop <= eps and every d_lang <= eps_lang (slightly worse overall, no labelled regression)
  gray_language    d_pop <= 0 and max d_lang in (0, eps_lang] (only small language changes for the worse)
  gray_any         gray_population or gray_language (not labelled worse, not clearly not worse)
  worse_any        d_pop > eps or some d_lang > eps_lang
For each gate of the matched run (k = 1): block rate = mean over pairs of the pair's block rate, pooled over
datasets with the configuration bootstrap; also the share of gray pairs per dataset. A block on a gray pair is
not a statistical Type I error (the true change is positive); it is a block that the practical thresholds would
call unnecessary. Writes results/robustness/O2_grayzone.csv and results/robustness/O2_grayzone_pairs.csv."""
import numpy as np
import pandas as pd

from replaygate.analysis.pooled import config_bootstrap

A = "results/matched"
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
EPS, EPS_L = 0.01, 0.02
GATES = [("G2_fresh_replay", "replay_fixed"), ("G3_representative", "-"), ("G3L_per_language", "-"),
         ("G3L_corrected", "-"), ("G4_stratified", "-"), ("G4_prop", "-"), ("G4_margin", "-")]

pairs = []
for ds in DS:
    t = pd.read_csv(f"{A}/{ds}/truth.csv").query("mode == 't'")
    m = pd.read_csv(f"{A}/{ds}/matched.csv").query("mode == 't' and kind == 'real'")
    lc = [c for c in t.columns if c.startswith("d_") and c != "d_pop"]
    t = t.assign(max_lang=t[lc].max(axis=1))
    t["cls"] = np.select(
        [(t.d_pop > EPS) | (t.max_lang > EPS_L),
         (t.d_pop > 0) & (t.d_pop <= EPS) & (t.max_lang <= EPS_L),
         (t.d_pop <= 0) & (t.max_lang > 0) & (t.max_lang <= EPS_L),
         (t.d_pop <= 0) & (t.max_lang <= 0)],
        ["worse_any", "gray_population", "gray_language", "improved"], "other")
    br = m.groupby(["group", "pair", "gate", "policy"]).block.mean().rename("block_rate").reset_index()
    br = br.merge(t[["group", "pair", "mechanism", "d_pop", "max_lang", "cls"]], on=["group", "pair"])
    pairs.append(br.assign(dataset=ds))
P = pd.concat(pairs, ignore_index=True)
P = P[[(g, p) in GATES for g, p in zip(P.gate, P.policy)]]
P.to_csv("results/robustness/O2_grayzone_pairs.csv", index=False)

rows = []
for cls in ["improved", "gray_population", "gray_language", "gray_any", "worse_any"]:
    sub = P[P.cls.isin(["gray_population", "gray_language"])] if cls == "gray_any" else P[P.cls == cls]
    for g, pol in GATES:
        x = sub[(sub.gate == g) & (sub.policy == pol)]
        if not len(x):
            continue
        est, lo, hi = config_bootstrap(x.block_rate.to_numpy(), x.pair.str.split("->").str[-1].to_numpy(), 2000, 0)
        rows.append({"class": cls, "gate": g, "policy": pol, "block_rate": est, "ci_low": lo, "ci_high": hi,
                     "n_pairs": len(x), "n_datasets": x.dataset.nunique()})
out = pd.DataFrame(rows)
out.to_csv("results/robustness/O2_grayzone.csv", index=False)
print(out.round(3).to_string())
print(P.drop_duplicates(["dataset", "pair"]).groupby(["dataset", "cls"]).size().unstack(fill_value=0))
