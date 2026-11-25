"""Follow-up analyses: A1 (G4-prop on language-specific pairs), A2 (component ablation) and the two
detection rules. Reads results/matched/<ds>/{matched,ablation,truth,detection}.csv; writes results/matched/summary_*.csv."""
import os
BANKS = os.environ.get("RG_BANKS", "data/banks")      # RG_BANKS / RG_A / RG_RESULTS select inputs/outputs
A_DIR = os.environ.get("RG_A", "results/matched")
RES = os.environ.get("RG_RESULTS", "results/main")
import numpy as np
import pandas as pd

from replaygate.analysis import report
from replaygate.analysis.pooled import pooled_release_metrics
from replaygate.stats import wilson_interval

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
DSN = {"ours": "Ours", "belebele": "Belebele", "mgsm": "MGSM-Rev2", "global_mmlu": "Global-MMLU", "xquad": "XQuAD"}
OUT = A_DIR
EPS, EPS_LANG = 0.01, 0.02


def lang_specific(ds):
    ls = pd.read_csv(f"{RES}/{ds}/language_specific_regressions.csv").query("mode=='t'").drop_duplicates("pair")
    return ls[ls.lang_regression]


def ci(k, n):
    lo, hi = wilson_interval(k, n)
    return f"{k / n:.3f} [{lo:.3f}, {hi:.3f}]"


# ----------------------------------------------------------------------------- A1
rows = []
for ds in DS:
    m = pd.read_csv(f"{OUT}/{ds}/matched.csv").query("kind=='real'")
    for r in lang_specific(ds).itertuples():
        row = {"dataset": DSN[ds], "pair": r.pair, "definition": "Sec. 6.2" if r.en_not_worse else "looser",
               "regressed": r.regressed_languages}
        for g, n in (("G4_stratified", "G4"), ("G4_prop", "G4-prop")):
            x = m[(m.pair == r.pair) & (m.gate == g)]
            k = int(x.block.sum())
            lo, hi = wilson_interval(k, len(x))
            row[n] = f"{k / len(x):.2f} [{lo:.2f}, {hi:.2f}]"
            row[n + "_rate"] = k / len(x)
        row["diff"] = round(row["G4_rate"] - row["G4-prop_rate"], 2)
        rows.append(row)
pd.DataFrame(rows).to_csv(f"{OUT}/summary_A1_g4prop_pairs.csv", index=False)

# ----------------------------------------------------------------------------- A2
A = {ds: pd.read_csv(f"{OUT}/{ds}/ablation.csv") for ds in DS}
T = {ds: pd.read_csv(f"{OUT}/{ds}/truth.csv") for ds in DS}
names = [f"abl_{a}_{s}" for a in ("floor", "prop") for s in ("pop", "lang", "rec", "pop+lang", "lang+rec", "full")]
rows = []
for ds in DS:
    m, t = A[ds], T[ds]
    ty, pw = report.type1(m), report.power(m, EPS)
    di, lb = report.disagreement(m, t, EPS, EPS_LANG), report.language_blind(m, t, EPS_LANG)
    for g in names:
        rows.append({"dataset": ds, "gate": g, "aa": ty[ty.gate == g].rate.iloc[0],
                     "power": pw[pw.gate == g].rate.iloc[0],
                     "nonen_miss": lb[(lb.gate == g) & (lb.language != "en")].rate.mean(),
                     "anylang": di[(di.gate == g) & (di.truth_label == "any_language")].rate.iloc[0]})
pd.DataFrame(rows).to_csv(f"{OUT}/summary_A2_per_dataset.csv", index=False)

pool = pooled_release_metrics({ds: (A[ds], T[ds]) for ds in DS}, EPS, EPS_LANG, 2000, 0)
pool.to_csv(f"{OUT}/summary_A2_pooled_raw.csv", index=False)
out = []
for g in names:
    x = pd.concat([A[ds][(A[ds].kind == "aa") & (A[ds].gate == g)] for ds in DS])
    pr = pool[(pool["mode"] == "t") & (pool.gate == g)]

    def c(metric, lang="-"):
        y = pr[(pr.metric == metric) & (pr.language == lang)].iloc[0]
        return f"{y.rate:.3f} [{y.ci_low:.3f}, {y.ci_high:.3f}]"
    _, alloc, sub = g.split("_", 2)
    out.append({"allocation": alloc, "components": sub, "aa": ci(int(x.block.sum()), len(x)), "power": c("power"),
                "nonen_miss": c("language_blind_miss", "non-English mean"), "anylang": c("disagreement_any_language")})
pd.DataFrame(out).to_csv(f"{OUT}/summary_A2_pooled.csv", index=False)

# which component rejected on blocks of language-specific pairs (full G4). Every component is evaluated on
# every replicate, so shares overlap; share_lang_only = only a language test rejected.
trig = []
for ds in DS:
    m = A[ds]
    for alloc in ("floor", "prop"):
        x = m[(m.kind == "real") & (m.gate == f"abl_{alloc}_full") & m.pair.isin(lang_specific(ds).pair)]
        for pair, g in x.groupby("pair"):
            b = g[g.block]
            nb = len(b)
            trig.append({"dataset": ds, "pair": pair, "allocation": alloc, "block_rate": g.block.mean(), "n_blocks": nb,
                         "share_pop": b.by_pop.mean() if nb else np.nan, "share_lang": b.by_lang.mean() if nb else np.nan,
                         "share_rec": b.by_rec.mean() if nb else np.nan,
                         "share_lang_only": (b.by_lang & ~b.by_pop & ~b.by_rec).mean() if nb else np.nan,
                         "languages_rejected": ",".join(sorted(set(",".join(b.lang_list.dropna().astype(str)).split(","))
                                                               - {"", "nan"}))})
pd.DataFrame(trig).to_csv(f"{OUT}/summary_A2_triggers.csv", index=False)

# ----------------------------------------------------------------------------- detection rules
D = pd.concat([pd.read_csv(f"{OUT}/{ds}/detection.csv").assign(dataset=ds) for ds in DS])
D["never"] = D.detected_at == 0
D["type"] = np.where(D.d_pop > EPS, "population", "language_only")
rows = []
for keys, x in D.groupby(["gate", "rule"]):
    rows.append({"gate": keys[0], "rule": keys[1], "type": "all", "sequences": len(x),
                 "never_detected": ci(int(x.never.sum()), len(x)),
                 "mean_delay_if_detected": round(x.delay.mean(), 2)})
for keys, x in D.groupby(["gate", "rule", "type"]):
    rows.append({"gate": keys[0], "rule": keys[1], "type": keys[2], "sequences": len(x),
                 "never_detected": ci(int(x.never.sum()), len(x)),
                 "mean_delay_if_detected": round(x.delay.mean(), 2)})
pd.DataFrame(rows).to_csv(f"{OUT}/summary_detection_rules.csv", index=False)
D["start_bin"] = pd.cut(D.start, [0, 5, 10, 20], labels=["1-5", "6-10", "11-20"])
(D[D.rule == "deployed"].groupby(["gate", "start_bin"], observed=True).never.mean().round(3).unstack()
 .to_csv(f"{OUT}/summary_detection_by_start.csv"))
D.groupby(["dataset", "gate", "rule"]).never.mean().round(3).unstack().to_csv(f"{OUT}/summary_detection_per_dataset.csv")
print("written", OUT)
