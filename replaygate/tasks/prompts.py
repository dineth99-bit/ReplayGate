"""Build chat messages for an item under a release config.

Config keys used here (release mechanisms):
    prompt       "v1" (direct), "v2" (step by step) or "format-only" (only the sentences about the answer format)
    instruction_language  a language code = write the instruction and the labels in this language for every item; the
                 question, the options and the context stay in the language of the item. Default: the item's language.
    instruction_last  True = put the instruction paragraph after the question and its options. Default: first.
    retrieval_k  None = give the whole context; k = keep only the k context lines a simple
                 lexical retriever ranks highest. Lookup records are ranked by the product code
                 in the question; passages (Belebele, XQuAD) by word overlap, or character-bigram
                 overlap for languages written without spaces. Kept lines stay in document order.
                 Items without context (arithmetic, MGSM, Global-MMLU) are unaffected.
    lookup_rule  True = append the carry-forward rule (patches.LOOKUP_RULE) to the instruction
                 paragraph of lookup items (revision B2); other items are unaffected.
    instruction_patches  list of {"id", "task", "text": {language: sentence}}:
                 each sentence is appended, in list order and after the lookup rule, to the instruction
                 paragraph of items of its task ("all" = every task); a missing language raises.
"""
from __future__ import annotations

import re

from .languages import INSTRUCTIONS, LABELS, NO_SPACE_LANGUAGES
from .patches import LOOKUP_RULE, PATCH_TASKS

_CODE = re.compile(r"(?<![A-Za-z0-9])[A-Z]-\d{3}(?!\d)")   # no \b: CJK characters count as word chars
_WORD = re.compile(r"\w+", re.UNICODE)
_STOP = {"the", "a", "an", "of", "in", "on", "to", "is", "was", "what", "which", "who", "how", "and",
         "el", "la", "los", "las", "de", "en", "que", "es", "y", "ya", "na", "wa", "ni", "kwa", "का", "की", "के", "है"}


def _terms(text: str, language: str) -> set[str]:
    if language in NO_SPACE_LANGUAGES:
        t = re.sub(r"\s+", "", text)
        return {t[i:i + 2] for i in range(len(t) - 1)}
    return {w for w in _WORD.findall(text.lower()) if w not in _STOP and len(w) > 1}


def retrieve(item: dict, k: int | None) -> list[str]:
    lines = list(item.get("context_lines") or [])
    if not k or k >= len(lines):
        return lines
    if item["task"] == "lookup":
        codes = set(_CODE.findall(item["question"]))
        hits = [ln for ln in lines if codes & set(_CODE.findall(ln))]
        rest = [ln for ln in lines if ln not in hits]
        return (hits + rest)[:k]
    q = _terms(item["question"], item["language"])
    scores = [len(q & _terms(ln, item["language"])) for ln in lines]
    keep = sorted(sorted(range(len(lines)), key=lambda i: (-scores[i], i))[:k])
    return [lines[i] for i in keep]


def build_messages(item: dict, config: dict) -> list[dict]:
    # Languages without hand-written instructions (e.g. added by llm_render, or MGSM/XQuAD
    # languages outside our five) fall back to English instructions; state this if you report them.
    lang = config.get("instruction_language") or (item["language"] if item["language"] in INSTRUCTIONS else "en")
    ins, lab = INSTRUCTIONS[lang], LABELS[lang]
    atype = item["answer_type"]
    fmt = {"int": f"{ins['final']} {ins['digits']}", "id": ins["final"], "choice": ins["choice"],
           "span": ins["span"]}[atype]
    variant = config.get("prompt", "v1")
    parts = [fmt if variant == "format-only" else f"{ins[variant]} {fmt}"]
    if config.get("lookup_rule") and item["task"] == "lookup":
        parts[0] += " " + LOOKUP_RULE[lang]
    for patch in config.get("instruction_patches") or ():
        if patch["task"] not in PATCH_TASKS:
            raise ValueError(f"patch {patch.get('id')}: unknown task scope {patch['task']!r}")
        if patch["task"] in ("all", item["task"]):
            parts[0] += " " + patch["text"][lang]
    ctx = retrieve(item, config.get("retrieval_k"))
    if ctx:
        if item["task"] == "lookup":
            parts.append(lab["records"] + "\n" + "\n".join(ctx))
        else:
            joiner = "" if item["language"] in NO_SPACE_LANGUAGES else " "
            parts.append(lab["passage"] + "\n" + joiner.join(ctx))
    parts.append(f"{lab['question']} {item['question']}")
    if atype == "choice":
        parts.append(lab["options"] + "\n" + "\n".join(f"{c}. {o}" for c, o in zip("ABCD", item["options"])))
    if config.get("instruction_last"):
        parts = [*parts[1:], parts[0]]
    return [{"role": "user", "content": "\n\n".join(parts)}]
