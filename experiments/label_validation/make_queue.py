"""GPU queues for the frozen validation set (VALIDATION_SET.json). Pass 1 = cells needed by the prominent,
placebo and language labels; pass 2 = the remaining cells (population labels only). Within a pass, lines are
grouped by server so each weight file loads once; the two GPUs get balanced call counts.
Writes results/label_validation/items/<ds>__<config>__pass<k>.jsonl and queue_gpu{0,1}.txt with lines
server|config|db|runs|items|configs. Usage: .venv/bin/python experiments/label_validation/make_queue.py"""
import json
from pathlib import Path

import pandas as pd

V = Path("results/label_validation")
doc = json.loads((Path("data/protocol/VALIDATION_SET.json")).read_text())
ITEMS = {"ours": "data/items/ours_llmreview_primary.jsonl", "belebele": "data/items/belebele.jsonl", "mgsm": "data/items/mgsm.jsonl",
         "global_mmlu": "data/items/gmmlu.jsonl", "xquad": "data/items/xquad.jsonl"}
CONFIGS = {ds: f"configs/main/{ds}.json" for ds in ITEMS} | {"ours": "configs/ours_extended.json"}
L = pd.DataFrame(doc["labels"])
C = pd.DataFrame(doc["cells"])
first = set()
for _, r in L.iterrows():
    if r.why != "unstable" or r.quantity != "d_pop":
        langs = None if r.quantity == "d_pop" else [r.quantity[2:]]
        for cfg in r.pair.split("->"):
            m = (C.dataset == r.dataset) & (C.config == cfg)
            if langs:
                m &= C.language.isin(langs)
            if isinstance(r.get("task"), str):
                m &= C.task == r.task
            first |= set(C[m].index)
C["pass"] = [1 if i in first else 2 for i in C.index]
(V / "items").mkdir(exist_ok=True)
jobs = []
for (ds, cfg, p), g in C.groupby(["dataset", "config", "pass"]):
    allit = [json.loads(l) for l in open(ITEMS[ds], encoding="utf-8")]
    keep = set(zip(g.language, g.task))
    sub = [it for it in allit if (it["language"], it["task"]) in keep and it.get("validated") is not False]
    assert len(sub) == g.n_items.sum(), (ds, cfg, len(sub), g.n_items.sum())
    f = V / "items" / f"{ds}__{cfg}__pass{p}.jsonl"
    f.write_text("".join(json.dumps(it, ensure_ascii=False) + "\n" for it in sub))
    srv = next(c for c in json.load(open(CONFIGS[ds]))["configs"] if c["name"] == cfg)["model"]
    jobs.append({"pass": p, "server": srv, "config": cfg, "dataset": ds, "items": str(f), "calls": len(sub) * len(doc["runs"])})
J = pd.DataFrame(jobs).sort_values(["pass", "server", "dataset"])
# balance: assign whole (pass, server) blocks greedily to the less loaded GPU
load, out = {"0": 0, "1": 0}, {"0": [], "1": []}
for (p, srv), g in sorted(J.groupby(["pass", "server"]), key=lambda kv: (kv[0][0], -kv[1].calls.sum())):
    gpu = min(load, key=load.get)
    load[gpu] += int(g.calls.sum())
    runs = f"{doc['runs'][0]}-{doc['runs'][-1]}"
    out[gpu] += [f"{srv}|{r.config}|data/raw/val_{r.dataset}_gpu{gpu}.sqlite|{runs}|{r.items}|{CONFIGS[r.dataset]}"
                 for r in g.itertuples()]
for gpu, lines in out.items():
    (V / f"queue_gpu{gpu}.txt").write_text("\n".join(lines) + "\n")
print(load, {p: int(J[J["pass"] == p].calls.sum()) for p in (1, 2)})
