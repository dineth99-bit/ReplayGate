"""Revision B2: prompt patch for the qwen3-8b-bf16 lookup incident (the model declines to carry the last
recorded price forward and answers 0). One sentence stating the task definition, appended to the instruction
paragraph of lookup items when a config sets "lookup_rule": true.

Written once, before any test run, by the same (non-native) process as the templates in languages.py, and
reviewed like them (Claude review, then ChatGPT review). It is never edited: a language whose sentence a
reviewer marks MEANING is excluded, as for templates. LOOKUP_RULE_SHA256 freezes the text (tested).
"""

LOOKUP_RULE = {
    "en": "A price stays in effect from the date of its record until a later record for the same product replaces it.",
    "es": "Un precio sigue vigente desde la fecha de su registro hasta que un registro posterior del mismo producto lo sustituya.",
    "zh": "价格自其记录的日期起一直有效，直到同一产品的较晚记录将其取代。",
    "hi": "कोई कीमत अपने अभिलेख की तिथि से तब तक लागू रहती है जब तक उसी उत्पाद का कोई बाद का अभिलेख उसे बदल न दे।",
    "sw": "Bei huendelea kutumika kuanzia tarehe ya kumbukumbu yake hadi kumbukumbu ya baadaye ya bidhaa hiyo hiyo itakapoibadilisha.",
}

LOOKUP_RULE_SHA256 = "7fba3baa22bdf2499650314f95c0673ec327820fe5ac0cb214caedefb48e39c4"


# Revision 4, package 4: generic instruction patches (config key "instruction_patches"; tasks/prompts.py).
# A patch is {"id", "task": "lookup" | "arithmetic" | "all", "text": {language: sentence}}. Its text is frozen by
# patch_sha256 before its first run (phase11/dev/patches.json) and never edited afterwards.
PATCH_TASKS = ("lookup", "arithmetic", "all")


def patch_sha256(patch: dict) -> str:
    import hashlib
    blob = patch["task"] + "\n" + "\n".join(f"{l}\t{patch['text'][l]}" for l in sorted(patch["text"]))
    return hashlib.sha256(blob.encode()).hexdigest()
