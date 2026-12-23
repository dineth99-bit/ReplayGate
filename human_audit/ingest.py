"""Turn filled audit sheets into one outcome per pair. Outcomes:
  keep       not flagged (audit_rules.flagged)
  reword     flagged; with a second review, flagged by both. A reworded template becomes a new prompt version:
             responses are regenerated, never edited
  disputed   only with a second review: flagged by exactly one reviewer, listed for the authors' decision
AWKWARD wording and currency localisation that keeps the task are counted but are not flags.

The report names the reviewer from the sheets' reviewer_id column (or --reviewer) and says nothing else about who
that is: an LLM review must never be reported as a human one.
Reads <dir>/audit_<l>.csv and, if present, <dir>/second_<l>.csv; writes AUDIT_RESULT.csv and AUDIT_RESULT.md to <out>.
Usage: python human_audit/ingest.py [--dir human_audit/completed] [--out human_audit] [--reviewer TEXT]"""
import argparse
from pathlib import Path

import pandas as pd

from audit_rules import check, flagged

H = Path(__file__).parent
ap = argparse.ArgumentParser()
ap.add_argument("--dir", type=Path, default=H / "completed")
ap.add_argument("--out", type=Path, default=H)
ap.add_argument("--reviewer", help="how the report describes the reviewer (default: the reviewer_id values)")
args = ap.parse_args()


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False).fillna("")     # "NA" is an answer, not a blank


rows, problems, ids = [], [], set()
for lang in [l for l in ("es", "zh", "hi", "sw") if (args.dir / f"audit_{l}.csv").exists()]:
    a = read(args.dir / f"audit_{lang}.csv")
    sec = args.dir / f"second_{lang}.csv"
    b = (read(sec) if sec.exists() else pd.DataFrame(columns=a.columns)).set_index("pair_id")
    ids |= set(a.reviewer_id)
    for df, who in ((a, "first"), (b.reset_index(), "second")):
        for _, r in df.iterrows():
            if check(r):
                problems.append(f"{who} {r.pair_id}: {', '.join(check(r))}")
    for _, r in a.iterrows():
        f1 = flagged(r)
        f2 = flagged(b.loc[r.pair_id]) if r.pair_id in b.index else None
        if f2 is None:
            out = "reword" if f1 else "keep"
        else:
            out = "keep" if not f1 and not f2 else ("reword" if f1 and f2 else "disputed")
        rows.append({"pair_id": r.pair_id, "language": lang, "template_id": r.template_id, "first_flag": f1,
                     "second_flag": f2, "outcome": out, "awkward": r.naturalness.strip().upper() == "AWKWARD",
                     "currency_localised_only": r.currency.strip().upper() == "LOCALISED_SAME_TASK" and not f1,
                     "proposed_wording": r.proposed_wording or (b.loc[r.pair_id].proposed_wording if f2 else "")})
if not rows:
    raise SystemExit(f"no audit_<l>.csv in {args.dir}")
if problems:
    raise SystemExit("fix these entries first:\n" + "\n".join(problems))
R = pd.DataFrame(rows)
args.out.mkdir(parents=True, exist_ok=True)
R.to_csv(args.out / "AUDIT_RESULT.csv", index=False)

who = args.reviewer or ", ".join(sorted(i or "(no reviewer_id)" for i in ids))
lines = ["# Template audit result", "", f"Reviewer: {who}", f"Pairs: {len(R)}"]
both = R.dropna(subset=["second_flag"])
if len(both):
    s = both.second_flag.astype(bool)
    po, p1, p2 = (both.first_flag == s).mean(), both.first_flag.mean(), s.mean()
    pe = p1 * p2 + (1 - p1) * (1 - p2)
    lines.append(f"Double-reviewed: {len(both)}; raw agreement {po:.2f}; "
                 f"kappa {(po - pe) / (1 - pe) if pe < 1 else float('nan'):.2f}")
T = R.groupby("language", sort=False).agg(pairs=("outcome", "size"), keep=("outcome", lambda o: (o == "keep").sum()),
                                          reword=("outcome", lambda o: (o == "reword").sum()),
                                          disputed=("outcome", lambda o: (o == "disputed").sum()),
                                          awkward=("awkward", "sum"), currency=("currency_localised_only", "sum"))
lines += ["", "| " + " | ".join(["language", *T.columns]) + " |", "|" + "---|" * (len(T.columns) + 1)]
lines += ["| " + " | ".join(map(str, [l, *map(int, r)])) + " |" for l, r in zip(T.index, T.to_numpy())]
lines += ["", "awkward: understandable but not how a native speaker would write it (not a flag). "
          "currency: localised, same task and answer (not a flag)."]
if (R.outcome == "reword").any():
    lines += ["", "Reworded pairs need a new prompt version and regenerated responses (README, After the audit)."]
(args.out / "AUDIT_RESULT.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
