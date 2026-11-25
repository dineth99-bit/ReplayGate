"""Aggregate <RG_A>/<ds>/budget_prop.csv (G4 at floor 0 = G4-prop, raw replicate rows) with report.budget into
budget_prop_summary.csv, the --extra-budget input of make_figures.py (Figure 4). Usage: python experiments/main/summarize_budget_prop.py"""
import os

import pandas as pd

from replaygate.analysis import report

A_DIR = os.environ.get("RG_A", "results/matched")
for ds in ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]:
    p = f"{A_DIR}/{ds}/budget_prop.csv"
    if os.path.exists(p):
        report.budget(pd.read_csv(p)).to_csv(f"{A_DIR}/{ds}/budget_prop_summary.csv", index=False)
print("done")
