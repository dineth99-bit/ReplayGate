"""The second reviewer's sheet. Every flagged pair (any check not passed, or a currency change that
alters the task) plus a random 25% of the accepted pairs (seed 4041), first reviewer's answers hidden.
Usage: .venv/bin/python human_audit/second_review.py <lang>   (reads completed/audit_<lang>.csv)"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from audit_rules import FIELDS, flagged

lang = sys.argv[1]
d = pd.read_csv(Path(__file__).parent / f"completed/audit_{lang}.csv", dtype=str,
                keep_default_na=False).fillna("")     # "NA" is an answer, not a blank
f = d.apply(flagged, axis=1)
acc = d.index[~f].to_numpy()
rng = np.random.default_rng([4041, ["es", "zh", "hi", "sw"].index(lang)])
pick = sorted(set(d.index[f]) | set(rng.choice(acc, size=int(np.ceil(0.25 * len(acc))), replace=False)))
out = d.loc[pick].copy()
for c in FIELDS:
    out[c] = ""
out.to_csv(Path(__file__).parent / f"sheets/second_{lang}.csv", index=False)
print(f"{lang}: {int(f.sum())} flagged + {len(pick) - int(f.sum())} accepted sampled = {len(pick)} pairs")
