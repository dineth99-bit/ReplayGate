"""Build the outcome banks of the prompt track (data/protocol/PROMPT_TRACK.md) from the graded raw responses.

  data/banks/prompts_<dataset>.npz        the deployed models, their nine new prompts and the smaller models whose bugs fill the suites
  results/prompt_changes/server_check.csv the present prompts of two models, run again with the old seeds, against the stored outcomes
  results/prompt_changes/answer_length.csv how long the answers on XQuAD are under each prompt, compared with the reference answers

Two deployed models and the three smaller models have their responses in the main bank; the others come from data/raw/prompts_<model>.sqlite.
Usage: python experiments/prompt_changes/export.py [--raw data/raw]"""
import argparse
import json
import sqlite3
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.answers import PARSER_VERSION
from replaygate.bank.store import MISSING, Bank
from replaygate.models.configs import load_configs

ROOT = Path(__file__).resolve().parents[2]
DATASETS = ("ours", "belebele", "mgsm", "global_mmlu", "xquad")
CHECKED = ("qwen3-8b-bf16", "gemma3-12b-qat")                          # run again on a part of the items to check the server


def rows(db: Path) -> list[tuple]:
    with sqlite3.connect(f"file:{db}?mode=ro", uri=True) as con:
        return con.execute("SELECT config, item_id, run, fail, parse_mode != 'none', format_ok, parser_version FROM runs WHERE temp = 0.7").fetchall()


def build(ds: str, doc: dict, new: list[tuple]) -> Bank:
    main = Bank.load(ROOT / f"data/banks/bank_{ds}.npz")
    used = main.items["validated"].astype(object).ne(False).to_numpy()
    items, names = main.items[used].reset_index(drop=True), [c["name"] for c in doc["configs"]]
    index, runs = {k: i for i, k in enumerate(items["item_id"])}, main.fails["t"].shape[2]
    A = {k: np.full((len(names), len(items), runs), MISSING, np.uint8) for k in ("fails", "parsed", "format_ok")}
    collected = {r[0] for r in new}
    for c, name in enumerate(names):
        if name not in collected:
            for k, v in A.items():
                v[c] = getattr(main, k)["t"][main.cidx(name)][used]
    for name, item, run, fail, parsed, fmt, version in new:
        if item in index:
            assert version == PARSER_VERSION, f"{name} was graded by grader {version}"
            for k, v in zip(A, (fail, parsed, fmt)):
                A[k][names.index(name), index[item], run] = v
    missing = {n: int((A["fails"][c] == MISSING).sum()) for c, n in enumerate(names)}
    assert not any(missing.values()), f"{ds}: responses are missing: { {k: v for k, v in missing.items() if v} }"
    return Bank(items=items, configs=doc["configs"], groups=doc["groups"], temperatures={"t": 0.7}, format_ok={"t": A["format_ok"]},
                fails={"t": A["fails"]}, parsed={"t": A["parsed"]},
                manifest={"source": "models", "track": "prompt changes", "truth_only_from": main.manifest["truth_only_from"], "parser_versions": [PARSER_VERSION],
                          "collected_for_this_track": sorted(collected)})


def server_check(raw: Path) -> pd.DataFrame:
    """Same prompt, items and seeds, months apart: how many outcomes differ, and does the failure rate?"""
    out = []
    for name in CHECKED:
        found = {(i, r): f for _, i, r, f, *_ in rows(raw / f"prompts_check_{name}.sqlite")}
        for ds in DATASETS:
            b = Bank.load(ROOT / f"data/banks/bank_{ds}.npz")
            old = b.fails["t"][b.cidx(name)]
            x = np.array([(old[k, r], found[(i, r)], old[k].mean()) for k, i in enumerate(b.items["item_id"]) for r in range(1) if (i, r) in found], float)
            d = x[:, 1] - x[:, 0]
            # what two stored runs of the same item differ by, for comparison
            again = np.mean([2 * p * (1 - p) * old.shape[1] / (old.shape[1] - 1) for p in x[:, 2]])
            out.append({"configuration": name, "dataset": ds, "items": len(x), "stored": x[:, 0].mean(), "repeated": x[:, 1].mean(), "difference": d.mean(),
                        "standard_error": d.std(ddof=1) / len(d) ** 0.5, "different_outcomes": np.abs(d).mean(), "different_between_stored_runs": again})
    return pd.DataFrame(out)


def answer_length(raw: Path, doc: dict) -> pd.DataFrame:
    """XQuAD asks for a short phrase. How often is the answer that the grader reads more than twice as long as the reference answer?"""
    gold = {x["item_id"]: len(str(x["answer"])) for x in map(json.loads, (ROOT / "data/items/xquad.jsonl").read_text(encoding="utf-8").splitlines())}
    out = []
    for g in doc["groups"]:
        with sqlite3.connect(f"file:{raw / ('prompts_' + g['baseline'] + '.sqlite')}?mode=ro", uri=True) as con:
            t = pd.DataFrame(con.execute("SELECT config, item_id, fail, parsed FROM runs WHERE temp = 0.7").fetchall(), columns=["configuration", "item", "fail", "parsed"])
        t = t[t["item"].isin(gold)]
        ratio = t["parsed"].fillna("").astype(str).str.len() / t["item"].map(gold)
        t = t.assign(ratio=ratio, long=ratio > 2)
        out.append(t.groupby("configuration").agg(responses=("fail", "size"), failure_rate=("fail", "mean"), more_than_twice=("long", "mean"), median_ratio=("ratio", "median")))
    return pd.concat(out).reset_index()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, default=ROOT / "data/raw")
    raw = ap.parse_args().raw
    doc = load_configs(ROOT / "configs/prompt_track.json")
    new = [r for g in doc["groups"] for r in rows(raw / f"prompts_{g['baseline']}.sqlite")]
    for ds in DATASETS:
        bank = build(ds, doc, new)
        bank.save(ROOT / f"data/banks/prompts_{ds}.npz")
        print(ds, bank.fails["t"].shape)
    out = ROOT / "results/prompt_changes"
    out.mkdir(parents=True, exist_ok=True)
    S = server_check(raw)
    S.to_csv(out / "server_check.csv", index=False, float_format="%.6g")
    print(S.round(3).to_string(index=False))
    A = answer_length(raw, doc)
    A.to_csv(out / "answer_length.csv", index=False, float_format="%.6g")
    print(A.round(3).to_string(index=False))
