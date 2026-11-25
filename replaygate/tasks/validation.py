"""Native-speaker validation of rendered items.

export: one CSV per language with a random sample of items, the English rendering of the
        same case for reference, the gold answer, and empty `ok` / `comment` columns.
import: reviewers mark ok = 1 (correct and natural enough), 0 (wrong or unnatural).
        Items marked 0 get validated=False. Per-language acceptance rates are returned so
        you can decide which languages are trustworthy enough for headline claims.
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np


def _text(it: dict) -> str:
    ctx = "\n".join(it.get("context_lines") or [])
    opts = "\n".join(f"{c}. {o}" for c, o in zip("ABCD", it.get("options") or []))
    return (ctx + "\n\n" if ctx else "") + it["question"] + ("\n" + opts if opts else "")


def export_validation(items: list[dict], out_dir: str | Path, per_language: int = 40, seed: int = 0) -> list[Path]:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(seed)
    english = {(it["case_id"], it["paraphrase"]): it for it in items if it["language"] == "en"}
    paths = []
    for lang in sorted({it["language"] for it in items}):
        if lang == "en":
            continue
        pool = [it for it in items if it["language"] == lang]
        pick = rng.choice(len(pool), size=min(per_language, len(pool)), replace=False)
        p = out_dir / f"validate_{lang}.csv"
        with p.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["item_id", "language", "task", "text", "gold_answer", "english_reference", "ok", "comment"])
            for j in pick:
                it = pool[int(j)]
                ref = english.get((it["case_id"], it["paraphrase"]))
                w.writerow([it["item_id"], lang, it["task"], _text(it), it["answer"], _text(ref) if ref else "", "", ""])
        paths.append(p)
    return paths


TEMPLATE_KEY = ("task", "invariant", "language", "paraphrase")


def import_validation(items: list[dict], in_dir: str | Path, propagate: str = "item") -> tuple[list[dict], dict[str, dict]]:
    """propagate="item" (default): only reviewed items get validated True/False.
    propagate="template": a rejected reviewed item rejects its template, i.e. every item with the
    same (task, invariant, language, paraphrase) gets validated=False, including reviewed items of
    that template that were accepted. Accepted reviews in other templates mark only their item."""
    if propagate not in ("item", "template"):
        raise ValueError(f"propagate must be 'item' or 'template', got {propagate!r}")
    verdicts: dict[str, bool] = {}
    for p in Path(in_dir).glob("validate_*.csv"):
        with p.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                ok = (row.get("ok") or "").strip()
                if ok in ("0", "1"):
                    verdicts[row["item_id"]] = ok == "1"
    by_id = {it["item_id"]: it for it in items}
    rejected_templates = {tuple(by_id[i].get(k) for k in TEMPLATE_KEY)
                          for i, ok in verdicts.items() if not ok and i in by_id} if propagate == "template" else set()
    stats: dict[str, dict] = {}
    out = []
    for it in items:
        it = dict(it)
        s = stats.setdefault(it["language"], {"reviewed": 0, "accepted": 0, "templates_rejected": 0,
                                              "items_invalidated": 0}) if (
            it["item_id"] in verdicts or rejected_templates) else None
        if it["item_id"] in verdicts:
            it["validated"] = verdicts[it["item_id"]]
            s["reviewed"] += 1
            s["accepted"] += int(verdicts[it["item_id"]])
        if tuple(it.get(k) for k in TEMPLATE_KEY) in rejected_templates:
            it["validated"] = False
        if s is not None and it.get("validated") is False:
            s["items_invalidated"] += 1
        out.append(it)
    for key in rejected_templates:
        stats.setdefault(key[2], {"reviewed": 0, "accepted": 0, "templates_rejected": 0, "items_invalidated": 0})
        stats[key[2]]["templates_rejected"] += 1
    for lang in list(stats):
        if not any(stats[lang].values()):
            del stats[lang]
    for s in stats.values():
        s["acceptance_rate"] = s["accepted"] / s["reviewed"] if s["reviewed"] else float("nan")
    return out, stats
