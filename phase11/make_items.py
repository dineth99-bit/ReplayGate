"""Package 4: fresh cases for the sequential incident-driven fix experiment.

Generator seed 4040 (main benchmark: 2026), 200 arithmetic + 200 lookup cases, five languages, paraphrase 0.
Case and item ids get the prefix "r4-", so request seeds (run_seed(config, item_id, ...)) are new.
The primary template exclusions (phase7/review_exclusions.csv, primary_either) set validated = false, as in
data/ours_llmreview_primary.jsonl. Each task's cases are split by a seeded permutation (seed 4040) into 100
development and 100 hidden cases; all renderings of a case share its partition.
Writes data/r4.jsonl (+ manifest), data/r4_dev.jsonl, data/r4_hidden.jsonl (validated items only) and
phase11/split.json. Usage: .venv/bin/python phase11/make_items.py
"""
import csv
import json
from pathlib import Path

import numpy as np

from replaygate.tasks import generate_items, sha256_file, write_items

SEED = 4040
LANGS = ("en", "es", "zh", "hi", "sw")
items = generate_items(languages=LANGS, cases_per_task=200, paraphrases=1, seed=SEED)
excl = {(r["language"], r["invariant"], int(r["paraphrase"])) for r in csv.DictReader(open("phase7/review_exclusions.csv"))
        if r["primary_either"] == "True"}
for it in items:
    it["case_id"] = "r4-" + it["case_id"]
    it["item_id"] = "r4-" + it["item_id"]
    if (it["language"], it["invariant"], it["paraphrase"]) in excl:
        it["validated"] = False
man = write_items(items, "data/r4.jsonl", {"seed": SEED, "cases_per_task": 200, "paraphrases": 1, "languages": list(LANGS),
                                           "id_prefix": "r4-", "exclusions": "phase7/review_exclusions.csv primary_either"})
rng = np.random.default_rng(SEED)
split = {}
for task in ("arithmetic", "lookup"):
    cases = sorted({it["case_id"] for it in items if it["task"] == task})
    perm = rng.permutation(len(cases))
    split[task] = {"dev": sorted(cases[i] for i in perm[:100]), "hidden": sorted(cases[i] for i in perm[100:])}
part = {c: p for t in split.values() for p, cs in t.items() for c in cs}
for p in ("dev", "hidden"):
    sub = [it for it in items if part[it["case_id"]] == p and it["validated"] is not False]
    with open(f"data/r4_{p}.jsonl", "w", encoding="utf-8") as f:
        for it in sub:
            f.write(json.dumps(it, ensure_ascii=False, sort_keys=True) + "\n")
    split[f"{p}_items"] = len(sub)
    split[f"{p}_sha256"] = sha256_file(f"data/r4_{p}.jsonl")
    split[f"{p}_counts"] = {f"{t}/{l}": sum(1 for it in sub if it["task"] == t and it["language"] == l)
                            for t in ("arithmetic", "lookup") for l in LANGS}
split["all_sha256"] = man["sha256"]
json.dump(split, open("phase11/split.json", "w"), indent=1)
print({k: v for k, v in split.items() if not isinstance(v, dict) or k.endswith("counts")})
