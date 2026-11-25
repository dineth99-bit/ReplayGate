"""Revision B2: the lookup carry-forward rule (prompt patch for the qwen3-8b-bf16 incident).
The patch is a release mechanism (config key "lookup_rule"); every other prompt must stay byte-identical."""
import hashlib

from replaygate.tasks import generate_items
from replaygate.tasks.languages import LANGUAGES
from replaygate.tasks.prompts import build_messages

ITEMS = generate_items(cases_per_task=4)


def test_rule_text_frozen_in_all_languages():
    from replaygate.tasks.patches import LOOKUP_RULE, LOOKUP_RULE_SHA256
    assert set(LOOKUP_RULE) == set(LANGUAGES)
    blob = "\n".join(f"{l}\t{LOOKUP_RULE[l]}" for l in sorted(LOOKUP_RULE)).encode()
    assert hashlib.sha256(blob).hexdigest() == LOOKUP_RULE_SHA256      # written once; never edited


def test_rule_added_only_to_lookup_items_in_item_language():
    from replaygate.tasks.patches import LOOKUP_RULE
    for it in ITEMS:
        base = build_messages(it, {"prompt": "v1"})[0]["content"]
        fix = build_messages(it, {"prompt": "v1", "lookup_rule": True})[0]["content"]
        if it["task"] == "lookup":
            assert LOOKUP_RULE[it["language"]] in fix and LOOKUP_RULE[it["language"]] not in base
            assert fix.replace(" " + LOOKUP_RULE[it["language"]], "", 1) == base   # only the sentence is added
            assert fix.split("\n\n")[0].endswith(LOOKUP_RULE[it["language"]])     # in the instruction paragraph
        else:
            assert fix == base


def test_default_prompts_unchanged():
    for it in ITEMS:
        assert build_messages(it, {"prompt": "v1", "lookup_rule": False}) == build_messages(it, {"prompt": "v1"})


def test_lookup_rule_counts_as_prompt_change_in_all_pairs_labels():
    from replaygate.analysis.extras import single_change_label
    base = {"name": "q", "family": "qwen3", "size": "8B", "quant": "BF16"}
    fix = {**base, "name": "q-fix", "lookup_rule": True}
    assert single_change_label(base, fix) == "prompt"
    assert single_change_label(fix, base) == "prompt"
    assert single_change_label(base, dict(base)) == "no_difference"
