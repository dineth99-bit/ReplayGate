"""Release-level metrics per model family (group), pooled over datasets with the configuration bootstrap
(as replaygate pool). Reads results_v2/<ds>/raw/{main,truth}.csv; writes revision/A_v2/summary_by_family.csv.
Usage: [RG_RESULTS=... RG_A=...] python revision/summarize_by_family.py"""
import os

import pandas as pd

from replaygate.analysis.pooled import pooled_release_metrics

RES = os.environ.get("RG_RESULTS", "results_v2")
A_DIR = os.environ.get("RG_A", "revision/A_v2")
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
M = {ds: pd.read_csv(f"{RES}/{ds}/raw/main.csv") for ds in DS}
T = {ds: pd.read_csv(f"{RES}/{ds}/raw/truth.csv") for ds in DS}
out = []
for grp in ["qwen3-8b", "gemma3-12b", "llama31-8b", "qwen3-30b-a3b"]:
    inp = {ds: (M[ds][M[ds].group == grp], T[ds][T[ds].group == grp]) for ds in DS}
    p = pooled_release_metrics(inp, 0.01, 0.02, 2000, 0)
    p = p[(p["mode"] == "t") & (p.gate.isin(["G2_fresh_replay", "G3_representative", "G4_stratified"]))]
    p = p[~((p.gate == "G2_fresh_replay") & (p.policy != "replay_fixed"))]
    p = p[(p.metric.isin(["power", "disagreement_any_language"])) | ((p.metric == "language_blind_miss") & (p.language == "non-English mean"))]
    p.insert(0, "family", grp)
    out.append(p)
pd.concat(out).to_csv(f"{A_DIR}/summary_by_family.csv", index=False)
print("done")
