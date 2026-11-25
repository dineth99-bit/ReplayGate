"""Compare the two LLM reviews of the non-English templates and of the fix sentence (Appendix C).

Inputs (data/translation_review/): review_packet_<l>.csv, reviewer1_<l>.csv, reviewer2_<l>.csv, and the same three
files for the fix sentence in fix_sentence/. Reviewer 1 wrote its review before Reviewer 2's was opened.
Outputs (results/translation_review/):
  review_agreement.csv      agreement and Cohen's kappa per language (Table 12)
  review_exclusions.csv     templates that either reviewer marks MEANING (Table 13); `primary_either` is the
                            primary exclusion rule, `both` the sensitivity rule
  validation/<rule>/        validation CSVs for `replaygate import-validation --propagate template`, which turns the
                            exclusions into data/items/ours_llmreview_primary.jsonl
  fix_sentence.csv          the two verdicts on the fix sentence (Table 15)
Usage: python experiments/translation_review/compare.py"""
import csv
from pathlib import Path

import pandas as pd

from replaygate.tasks import read_items

IN = Path("data/translation_review")
OUT = Path("results/translation_review")
LANGS = ["es", "zh", "hi", "sw"]
CATS = ["OK", "MEANING", "GRAMMAR", "STYLE", "UNSURE"]


def kappa(a, b, cats):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((list(a).count(c) / n) * (list(b).count(c) / n) for c in cats)
    return po, (float("nan") if pe == 1 else (po - pe) / (1 - pe))


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False)


OUT.mkdir(parents=True, exist_ok=True)
rows, exc = [], []
for l in LANGS:
    r1, r2 = read(IN / f"reviewer1_{l}.csv"), read(IN / f"reviewer2_{l}.csv")
    assert list(r1.template_id) == list(r2.template_id)
    po, k = kappa(r1.verdict, r2.verdict, CATS)
    m1, m2 = (r1.verdict == "MEANING"), (r2.verdict == "MEANING")
    pob, kb = kappa(m1, m2, [True, False])
    rows.append({"language": l, "n": len(r1), "agreement_5cat": round(po, 3), "kappa_5cat": round(k, 3),
                 "agreement_meaning": round(pob, 3), "kappa_meaning": round(kb, 3),
                 "reviewer1_meaning": int(m1.sum()), "reviewer2_meaning": int(m2.sum()),
                 "reviewer1_counts": r1.verdict.value_counts().to_dict(), "reviewer2_counts": r2.verdict.value_counts().to_dict()})
    for i in range(len(r1)):
        if m1[i] or m2[i]:
            exc.append({"language": l, "template_id": r1.template_id[i], "task": r1.task[i], "invariant": r1.invariant[i],
                        "paraphrase": r1.paraphrase[i], "reviewer1": r1.verdict[i], "reviewer2": r2.verdict[i],
                        "reviewer2_explanation": r2.explanation[i], "primary_either": True, "both": bool(m1[i] and m2[i])})
ag = pd.DataFrame(rows)
ag.to_csv(OUT / "review_agreement.csv", index=False)
ex = pd.DataFrame(exc)
ex.to_csv(OUT / "review_exclusions.csv", index=False)
print(ag.to_string(index=False))
print(ex.drop(columns="reviewer2_explanation").to_string(index=False))

# one rejected item per excluded template; import-validation --propagate template rejects the whole template
items = read_items("data/items/ours.jsonl")
for rule, sel in (("primary", ex), ("both", ex[ex["both"]] if len(ex) else ex)):
    d = OUT / "validation" / rule
    d.mkdir(parents=True, exist_ok=True)
    for l in LANGS:
        with open(d / f"validate_{l}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["item_id", "language", "task", "template_id", "ok", "reviewer", "comment"])
            for _, r in sel[sel.language == l].iterrows():
                assert r.task in ("arithmetic", "lookup") and r.template_id.endswith(":p0"), r.template_id
                it = next(it for it in items if it["language"] == l and it["invariant"] == r.invariant
                          and it["paraphrase"] == int(r.paraphrase))
                w.writerow([it["item_id"], l, r.task, r.template_id, 0, "llm-review",
                            f"MEANING (reviewer 1 {r.reviewer1}, reviewer 2 {r.reviewer2}); template rejected"])

# the fix sentence: the same packet format and prompts
fx = []
for l in LANGS:
    r1, r2 = read(IN / "fix_sentence" / f"reviewer1_{l}.csv"), read(IN / "fix_sentence" / f"reviewer2_{l}.csv")
    assert list(r1.template_id) == list(r2.template_id)
    for i in range(len(r1)):
        fx.append({"language": l, "template_id": r1.template_id[i], "reviewer1": r1.verdict[i], "reviewer2": r2.verdict[i],
                   "meaning_either": "MEANING" in (r1.verdict[i], r2.verdict[i]),
                   "reviewer1_back_translation": r1.back_translation[i], "reviewer2_back_translation": r2.back_translation[i],
                   "reviewer2_explanation": r2.explanation[i]})
pd.DataFrame(fx).to_csv(OUT / "fix_sentence.csv", index=False)
print(pd.DataFrame(fx)[["language", "template_id", "reviewer1", "reviewer2", "meaning_either"]].to_string(index=False))
