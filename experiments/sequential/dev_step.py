"""Development loop. Development items only (data/items/r4_dev.jsonl); hidden items are
never touched here.

  step.py init                                  versions r4-qwen3-v0 and r4-llama31-v0 (the unchanged base models)
  step.py propose NAME --model M --category C --change JSON --note TEXT
                                                a proposal on top of the model's current development version;
                                                instruction patches are frozen here (SHA-256) before any run
  step.py run NAME --gpu G                      6 development runs (T = 0.7, runs 0-5) on GPU G
  step.py report NAME                           declared-weight failure rates and categories (results/sequential/dev_reports/)
  step.py decide NAME                           pre-fixed rule: adopt iff the development failure rate is strictly
                                                lower than the current development version's
  step.py examples NAME CATEGORY [N]            print N failing responses of a category (for reading examples)
  step.py withdraw NAME --note TEXT             withdraw a proposal BEFORE any of its results is seen (kept in
                                                versions.json with the reason; its step number is reused)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import random
import subprocess
import sys

from replaygate import sequential_dev as r4lib  # noqa: E402
from replaygate.sequential_dev import ROOT, categorise, load_versions, outcomes, save_versions  # noqa: E402

from replaygate.tasks.patches import patch_sha256  # noqa: E402



def DB(model: str) -> str:
    """One sqlite file per model, so the two GPUs never write the same file."""
    return f"data/raw/r4_dev_{model}.sqlite"
ITEMS = "data/items/r4_dev.jsonl"
SERVER = {"qwen3": "qwen3-8b-bf16", "llama31": "llama31-8b-bf16"}
REPORTS = ROOT / "results/sequential/dev_reports"


def now():
    return dt.datetime.now().isoformat(timespec="seconds")


def current(vs, model):
    """The model's current development version: the last adopted version (v0 if none was adopted)."""
    cur = next(v for v in vs if v["model"] == model and v["parent"] is None)
    for v in vs:
        if v["model"] == model and v.get("adopted"):
            cur = v
    return cur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("name", nargs="?")
    ap.add_argument("extra", nargs="*")
    ap.add_argument("--model")
    ap.add_argument("--category")
    ap.add_argument("--change")
    ap.add_argument("--note", default="")
    ap.add_argument("--gpu", default="1")
    a = ap.parse_args()
    vs = load_versions()

    if a.cmd == "init":
        assert not vs, "already initialised"
        vs = [{"name": f"r4-{m}-v0", "model": m, "parent": None, "step": 0, "change": {}, "target_category": None,
               "note": "unchanged base model", "created": now()} for m in ("qwen3", "llama31")]
        save_versions(vs)
        r4lib.build_configs(vs)

    elif a.cmd == "propose":
        assert a.model in SERVER and a.category in r4lib.CATEGORIES, (a.model, a.category)
        assert a.name not in {v["name"] for v in vs}
        cur = current(vs, a.model)
        undecided = [v["name"] for v in vs if v["model"] == a.model and v["parent"] and "adopted" not in v
                     and not v.get("withdrawn")]
        assert not undecided, f"decide {undecided} first"
        change = json.loads(a.change)
        v = {"name": a.name, "model": a.model, "parent": cur["name"],
             "step": 1 + max(v["step"] for v in vs if v["model"] == a.model and not v.get("withdrawn")), "change": change,
             "target_category": a.category, "note": a.note, "created": now(),
             "patch_sha256": {p["id"]: patch_sha256(p) for p in change.get("instruction_patches", [])}}
        assert v["step"] <= 5, "five proposals per model"
        vs.append(v)
        save_versions(vs)
        r4lib.build_configs(vs)
        print(json.dumps(v, indent=1, ensure_ascii=False))

    elif a.cmd == "run":
        v = next(v for v in vs if v["name"] == a.name)
        r4lib.build_configs(vs)
        env = {**os.environ, "GPU": a.gpu}
        srv = SERVER[v["model"]]
        subprocess.run(["scripts/serve.sh", srv, "start"], cwd=ROOT, env=env, check=True)
        try:
            subprocess.run([sys.executable, "scripts/build_runs.py", "--db", DB(v["model"]), "--items", ITEMS, "--configs",
                            "configs/sequential.json", "--config", a.name, "--runs", "0-5",
                            "--port-offset", "0" if a.gpu == "1" else "100"], cwd=ROOT, env=env, check=True)
        finally:
            subprocess.run(["scripts/serve.sh", srv, "stop"], cwd=ROOT, env=env)

    elif a.cmd == "report":
        items = r4lib.read_items(ITEMS)
        v = next(v for v in vs if v["name"] == a.name)
        rep = r4lib.dev_report(DB(v["model"]), a.name, items, r4lib.DEV_RUNS)
        REPORTS.mkdir(parents=True, exist_ok=True)
        (REPORTS / f"{a.name}.json").write_text(json.dumps(rep, indent=1))
        print(f"{a.name}: fail {rep['fail']:.4f} | " + " ".join(f"{l} {rep['fail_' + l]:.3f}" for l in r4lib.TRAFFIC)
              + f" | arithmetic {rep['fail_arithmetic']:.3f} lookup {rep['fail_lookup']:.3f}")
        for c, d in sorted(rep["categories"].items(), key=lambda kv: -kv[1]["weighted"]):
            if d["count"]:
                print(f"  {c:22s} weighted {d['weighted']:.4f}  n {d['count']:5d}  {d['by_language']}")

    elif a.cmd == "decide":
        v = next(v for v in vs if v["name"] == a.name)
        assert v["parent"] and "adopted" not in v
        items = r4lib.read_items(ITEMS)
        new = r4lib.dev_report(DB(v["model"]), v["name"], items, r4lib.DEV_RUNS)
        old = r4lib.dev_report(DB(v["model"]), v["parent"], items, r4lib.DEV_RUNS)
        assert current(vs, v["model"])["name"] == v["parent"]
        tgt = v["target_category"]
        v["dev_result"] = {"fail": new["fail"], "parent_fail": old["fail"],
                           "target_weighted": new["categories"][tgt]["weighted"],
                           "parent_target_weighted": old["categories"][tgt]["weighted"],
                           **{f"fail_{l}": new[f"fail_{l}"] for l in r4lib.TRAFFIC},
                           **{f"parent_fail_{l}": old[f"fail_{l}"] for l in r4lib.TRAFFIC}}
        v["adopted"] = bool(new["fail"] < old["fail"])
        v["decided"] = now()
        save_versions(vs)
        print(json.dumps({k: v[k] for k in ("name", "adopted", "dev_result")}, indent=1))

    elif a.cmd == "withdraw":
        v = next(v for v in vs if v["name"] == a.name)
        assert v["parent"] and "adopted" not in v and a.note, "only an undecided proposal, with a reason"
        v["withdrawn"], v["withdrawn_note"], v["withdrawn_at"] = True, a.note, now()
        save_versions(vs)
        print(json.dumps(v, indent=1, ensure_ascii=False))

    elif a.cmd == "examples":
        cat = a.extra[0]
        n = int(a.extra[1]) if len(a.extra) > 1 else 8
        items = r4lib.read_items(ITEMS)
        v = next(v for v in vs if v["name"] == a.name)
        out = outcomes(DB(v["model"]), a.name, items, r4lib.DEV_RUNS)
        hits = [(it, r) for it in items for r in r4lib.DEV_RUNS if categorise(it, out[it["item_id"]][r]) == cat]
        random.Random(0).shuffle(hits)
        for it, r in hits[:n]:
            row = out[it["item_id"]][r]
            print(f"--- {it['item_id']} run {r} gold {it['answer']} parsed {row['parsed']}\nQ: {it['question']}")
            if it["context_lines"]:
                print("   " + "\n   ".join(it["context_lines"]))
            print("A: " + (row["response"] or "")[:600].replace("\n", "\n   "))
    else:
        sys.exit(f"unknown command {a.cmd}")


if __name__ == "__main__":
    main()
