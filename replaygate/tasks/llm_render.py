"""Optional: render items into additional languages with an LLM ("LLM writes language,
code decides truth").

The translator sees the English rendering of a case and must return the target-language
version. Code then checks that every number, record ID and ISO date survives unchanged
(same multiset after digit normalization). Failing translations are retried, then dropped.
The gold answer is never produced by the LLM. LLM-rendered items still need native-speaker
validation before you rely on them.
"""
from __future__ import annotations

import re
from collections import Counter

from ..answers import normalize
from ..models.client import chat

_TOKENS = re.compile(r"R-\d{3,5}|\d{4}-\d{2}-\d{2}|[A-Z]-\d{3}|\d+")

PROMPT = (
    "Translate the following text from English into {language}. Keep every number, date "
    "(YYYY-MM-DD), product code (like K-417) and record ID (like R-4821) exactly as written, "
    "using the digits 0-9. Keep one output line per input line. Output only the translation.\n\n{text}"
)


def _signature(text: str) -> Counter:
    return Counter(_TOKENS.findall(normalize(text)))


def render_with_llm(items: list[dict], translator: dict, target_lang: str, target_name: str,
                    source_lang: str = "en", max_tries: int = 3) -> tuple[list[dict], int]:
    out, dropped = [], 0
    for it in (i for i in items if i["language"] == source_lang):
        src_lines = list(it.get("context_lines") or []) + [it["question"]]
        src = "\n".join(src_lines)
        ok = None
        for attempt in range(max_tries):
            text = chat(translator, [{"role": "user", "content": PROMPT.format(language=target_name, text=src)}],
                        temperature=0.0 if attempt == 0 else 0.7, seed=attempt)
            lines = [ln for ln in text.strip().splitlines() if ln.strip()]
            if len(lines) == len(src_lines) and _signature(text) == _signature(src):
                ok = lines
                break
        if ok is None:
            dropped += 1
            continue
        new = dict(it)
        new.update({"item_id": it["item_id"].replace(f"-{source_lang}-", f"-{target_lang}-"),
                    "language": target_lang, "question": ok[-1], "context_lines": ok[:-1],
                    "render": f"llm:{translator.get('model')}", "validated": None})
        out.append(new)
    return out, dropped

