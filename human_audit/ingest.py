"""Combine the first and second reviews. Outcome per pair:
  keep       not flagged by the first reviewer and (if sampled) not by the second
  reword     flagged by both reviewers, or flagged by one with a proposed wording the other accepts in comment;
             a reworded template becomes a new prompt version: responses are regenerated, never edited
  disputed   flagged by exactly one reviewer: listed for the authors' decision (exclusion analysis both ways)
Also reports agreement (raw and Cohen's kappa on the flag) and currency-only cases separately.
Writes human_audit/AUDIT_RESULT.csv and AUDIT_RESULT.md.
Usage: .venv/bin/python human_audit/ingest.py   (reads completed/audit_<l>.csv and completed/second_<l>.csv)"""
from pathlib import Path

import pandas as pd

from audit_rules import check, flagged

H = Path(__file__).parent
rows, problems = [], []
for lang in ("es", "zh", "hi", "sw"):
    a = pd.read_csv(H / f"completed/audit_{lang}.csv", dtype=str).fillna("")
    b = pd.read_csv(H / f"completed/second_{lang}.csv", dtype=str).fillna("").set_index("pair_id")
    for df, who in ((a, "first"), (b.reset_index(), "second")):
        for _, r in df.iterrows():
            if check(r):
                problems.append(f"{who} {r.pair_id}: {', '.join(check(r))}")
    for _, r in a.iterrows():
        f1 = flagged(r)
        f2 = flagged(b.loc[r.pair_id]) if r.pair_id in b.index else None
        out = "keep" if not f1 and not f2 else ("reword" if f1 and f2 else "disputed")
        cur_only = (r.currency.upper() == "LOCALISED_SAME_TASK" and not f1)
        rows.append({"pair_id": r.pair_id, "language": lang, "template_id": r.template_id, "first_flag": f1,
                     "second_flag": f2, "outcome": out, "currency_localised_only": cur_only,
                     "proposed_wording": r.proposed_wording or (b.loc[r.pair_id].proposed_wording if f2 else "")})
if problems:
    raise SystemExit("fix these entries first:\n" + "\n".join(problems))
R = pd.DataFrame(rows)
R.to_csv(H / "AUDIT_RESULT.csv", index=False)
both = R.dropna(subset=["second_flag"])
po = (both.first_flag == both.second_flag.astype(bool)).mean()
p1, p2 = both.first_flag.mean(), both.second_flag.astype(bool).mean()
pe = p1 * p2 + (1 - p1) * (1 - p2)
kappa = (po - pe) / (1 - pe) if pe < 1 else float("nan")
lines = ["# Template audit result", "", f"Pairs: {len(R)}; double-reviewed: {len(both)}; raw agreement {po:.2f}; "
         f"kappa {kappa:.2f}", "", R.groupby(["language", "outcome"]).size().unstack(fill_value=0).to_markdown(), "",
         f"Currency localisation without a task change: {int(R.currency_localised_only.sum())} pairs.", "",
         "Reworded pairs need a new prompt version and regenerated responses (README, step 6)."]
(H / "AUDIT_RESULT.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
