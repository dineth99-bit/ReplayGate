"""The human template audit kit. One sheet per language (es, zh, hi, sw) with
every template (data/translation_review/review_packet_<l>.csv, 18 per language), the B2 lookup sentence and every instruction
patch of the package-4 proposals (data/protocol/versions.json). Model performance is not shown.
Writes human_audit/sheets/audit_<l>.csv. Usage: .venv/bin/python human_audit/make_kit.py
"""
import json
from pathlib import Path

import pandas as pd

from replaygate.tasks.prompts import build_messages

OUT = Path("human_audit/sheets")
OUT.mkdir(parents=True, exist_ok=True)
FIELDS = ["meaning", "answer_valid", "ambiguity", "naturalness", "currency", "proposed_wording", "comment",
          "reviewer_id", "date"]
versions = json.loads(Path("data/protocol/versions.json").read_text()) if Path("data/protocol/versions.json").exists() else []
items = [json.loads(l) for l in open("data/items/r4_dev.jsonl", encoding="utf-8")]
for lang in ("es", "zh", "hi", "sw"):
    t = pd.read_csv(f"data/translation_review/review_packet_{lang}.csv")
    rows = [{"pair_id": f"{lang}-{i + 1:02d}", "source": "template", "template_id": r.template_id, "task": r.task,
             "english_source": r.english_reference, "translation": r.target_text,
             "gold_answer": "" if pd.isna(r.gold_answer) else r.gold_answer} for i, r in t.iterrows()]
    b2 = pd.read_csv(f"data/translation_review/fix_sentence/review_packet_{lang}.csv")
    for _, r in b2.iterrows():
        rows.append({"pair_id": f"{lang}-{len(rows) + 1:02d}", "source": "fix sentence (B2/E2)", "template_id": r.template_id,
                     "task": r.task, "english_source": r.english_reference, "translation": r.target_text,
                     "gold_answer": "" if pd.isna(r.gold_answer) else r.gold_answer})
    seen = set()
    for v in versions:
        if v.get("withdrawn"):
            continue
        for p in v.get("change", {}).get("instruction_patches", []):
            if p["id"] in seen:          # a sentence reused by a later proposal is reviewed once
                continue
            seen.add(p["id"])
            in_lang = {it["case_id"] for it in items if it["language"] == lang}
            ex_en = next(it for it in items if it["language"] == "en" and p["task"] in ("all", it["task"])
                         and it["case_id"] in in_lang)
            ex = next(it for it in items if it["language"] == lang and it["case_id"] == ex_en["case_id"])
            rows.append({"pair_id": f"{lang}-{len(rows) + 1:02d}", "source": f"package-4 patch ({v['name']})",
                         "template_id": f"patch:{p['id']}", "task": p["task"], "english_source": p["text"]["en"],
                         "translation": p["text"][lang], "gold_answer": ""})
            cfg = {"prompt": "v1", "instruction_patches": [p]}
            rows.append({"pair_id": f"{lang}-{len(rows) + 1:02d}", "source": f"package-4 patch ({v['name']}) in context",
                         "template_id": f"patch:{p['id']}:example", "task": ex["task"],
                         "english_source": build_messages(ex_en, cfg)[0]["content"],
                         "translation": build_messages(ex, cfg)[0]["content"], "gold_answer": ex["answer"]})
    df = pd.DataFrame(rows)
    for f in FIELDS:
        df[f] = ""
    df.to_csv(OUT / f"audit_{lang}.csv", index=False)
    print(lang, len(df), "pairs")
