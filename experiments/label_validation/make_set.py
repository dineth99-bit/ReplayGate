"""Freeze the truth-label validation set BEFORE any new run.
(a) every unstable label (runs-only bootstrap, flip share > 0.10; results/main/<ds>/truth_uncertainty.csv, recomputed
    with the declared weights) of a release pair, mode t;
(b) the language-specific pairs discussed in the paper: the Table 4 case (ours, Qwen3-8B BF16 -> Q4, Swahili), the two
    Llama -> Qwen3 Swahili pairs (Belebele, Global-MMLU) and the 30B MGSM pair (Chinese), with their population labels;
(c) placebo: the arithmetic items of both fix releases and their baselines (prompts unchanged for arithmetic).
A population label needs every language, a language label its language; cells = (dataset, configuration, language,
task) deduplicated. Each cell gets 24 new truth-only runs per item (T = 0.7, run indices 20-43, new seeds by
construction of run_seed). Writes results/label_validation/VALIDATION_SET.rebuilt.json; the frozen set used by the analyses is
data/protocol/VALIDATION_SET.json (identical except for its freeze time)."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.bank.store import Bank

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
RUNS = list(range(20, 44))
OUT = Path("results/label_validation")
OUT.mkdir(parents=True, exist_ok=True)
labels, cells = [], set()
items = {}
for ds in DS:
    b = Bank.load(f"data/banks/bank_{ds}.npz")
    it = b.items
    it = it[it["validated"].astype(object).ne(False)]
    items[ds] = it
    tu = pd.read_csv(f"results/main/{ds}/truth_uncertainty.csv").query("mode == 't' and resample == 'runs'")
    for _, r in tu[~tu.stable.astype(bool)].iterrows():
        labels.append({"dataset": ds, "pair": r.pair, "quantity": r.quantity, "why": "unstable", "estimate": r.estimate,
                       "flip_share": r.flip_share, "label": r.label})
PROMINENT = [("ours", "qwen3-8b-bf16->qwen3-8b-q4", "d_sw", "Table 4 case"),
             ("belebele", "llama31-8b-bf16->qwen3-8b-bf16", "d_sw", "Llama->Qwen3 Swahili"),
             ("global_mmlu", "llama31-8b-bf16->qwen3-8b-bf16", "d_sw", "Llama->Qwen3 Swahili"),
             ("mgsm", "qwen3-30b-a3b-q8->qwen3-30b-a3b-q4", "d_zh", "30B MGSM pair")]
for ds, pair, q, why in PROMINENT:
    tu = pd.read_csv(f"results/main/{ds}/truth_uncertainty.csv").query("mode == 't' and resample == 'runs' and pair == @pair")
    for qq in (q, "d_pop"):
        r = tu[tu.quantity == qq].iloc[0]
        labels.append({"dataset": ds, "pair": pair, "quantity": qq, "why": f"prominent: {why}", "estimate": r.estimate,
                       "flip_share": r.flip_share, "label": r.label})
for pair in ("qwen3-8b-bf16->qwen3-8b-bf16-fix", "llama31-8b-bf16->llama31-8b-bf16-fix"):
    labels.append({"dataset": "ours", "pair": pair, "quantity": "d_pop", "task": "arithmetic", "why": "placebo (arithmetic)"})
L = pd.DataFrame(labels).drop_duplicates(["dataset", "pair", "quantity", "why"])
for _, r in L.iterrows():
    langs = sorted(items[r.dataset].language.unique()) if r.quantity == "d_pop" else [r.quantity[2:]]
    tasks = [r.task] if isinstance(r.get("task"), str) else sorted(items[r.dataset].task.unique())
    for cfg in r.pair.split("->"):
        for l in langs:
            for t in tasks:
                cells.add((r.dataset, cfg, l, t))
C = pd.DataFrame(sorted(cells), columns=["dataset", "config", "language", "task"])
C["n_items"] = [int(((items[d].language == l) & (items[d].task == t)).sum()) for d, _, l, t in C.itertuples(index=False)]
C = C[C.n_items > 0]
C["calls"] = C.n_items * len(RUNS)
doc = {"frozen": pd.Timestamp.now().isoformat(timespec="seconds"), "runs": RUNS, "temperature": 0.7,
       "labels": L.replace({np.nan: None}).to_dict("records"), "cells": C.to_dict("records"),
       "n_labels": len(L), "n_cells": len(C), "calls": int(C.calls.sum()),
       "calls_by_dataset_config": C.groupby(["dataset", "config"]).calls.sum().reset_index().to_dict("records")}
(OUT / "VALIDATION_SET.rebuilt.json").write_text(json.dumps(doc, indent=1))
print(L.groupby(["dataset", "why"]).size())
print(C.groupby(["dataset", "config"]).calls.sum().to_string())
print("labels", len(L), "cells", len(C), "calls", int(C.calls.sum()))
