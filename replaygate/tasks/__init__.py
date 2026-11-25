"""Generate multilingual items from structured cases and freeze them with hashes.

Item = (case, language, paraphrase). All renderings of one case share `case_id` and the
same gold answer, which is what makes cross-rendered suites and language transfer possible.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

from . import arithmetic, lookup
from .languages import LANGUAGES

TASKS = {"arithmetic": arithmetic, "lookup": lookup}
GENERATOR_VERSION = "1.0"


def generate_items(tasks=("arithmetic", "lookup"), languages=tuple(LANGUAGES), cases_per_task: int = 200,
                   paraphrases: int = 2, difficulty: str = "standard", seed: int = 0) -> list[dict]:
    items = []
    for t_i, task in enumerate(tasks):
        mod = TASKS[task]
        rng = np.random.default_rng([seed, t_i])
        for c in range(cases_per_task):
            invariant = mod.INVARIANTS[c % len(mod.INVARIANTS)]
            case = mod.sample_case(rng, f"{task[:4]}-{c:05d}", invariant, difficulty)
            for lang in languages:
                for p in range(min(paraphrases, mod.N_PARAPHRASES)):
                    r = mod.render(case, lang, p)
                    items.append({
                        "item_id": f"{case['case_id']}-{lang}-p{p}",
                        "case_id": case["case_id"], "task": task, "invariant": case["invariant"],
                        "language": lang, "paraphrase": p,
                        "question": r["question"], "context_lines": r["context_lines"],
                        "answer": case["answer"], "answer_type": case["answer_type"],
                        "render": "template", "validated": None,
                    })
    return items


def write_items(items: list[dict], path: str | Path, params: dict) -> dict:
    """Write items.jsonl plus <name>.manifest.json with a SHA-256 of the frozen file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False, sort_keys=True) + "\n")
    manifest = {
        "file": path.name, "sha256": sha256_file(path), "n_items": len(items),
        "generator_version": GENERATOR_VERSION, "params": params,
        "counts": _counts(items),
    }
    path.with_suffix(".manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
    return manifest


def read_items(path: str | Path) -> list[dict]:
    with Path(path).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def sha256_file(path: str | Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _counts(items):
    out: dict = {}
    for it in items:
        key = f"{it['task']}/{it['language']}"
        out[key] = out.get(key, 0) + 1
    return out
