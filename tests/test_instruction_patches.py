"""Revision 4, package 4: generic instruction patches (config key "instruction_patches"), the release
mechanism for the sequential incident-driven fixes. Each patch is {"id", "task", "text": {language: sentence}};
"task" is "lookup", "arithmetic" or "all". Prompts without the key must stay byte-identical."""
import pytest

from replaygate.tasks import generate_items
from replaygate.tasks.languages import LANGUAGES
from replaygate.tasks.patches import LOOKUP_RULE, patch_sha256
from replaygate.tasks.prompts import build_messages

ITEMS = generate_items(cases_per_task=4)
P1 = {"id": "p1", "task": "lookup", "text": {l: f"[lookup-{l}]" for l in LANGUAGES}}
P2 = {"id": "p2", "task": "all", "text": {l: f"[all-{l}]" for l in LANGUAGES}}
P3 = {"id": "p3", "task": "arithmetic", "text": {l: f"[arith-{l}]" for l in LANGUAGES}}


def test_no_patches_unchanged():
    for it in ITEMS:
        assert build_messages(it, {"prompt": "v1", "instruction_patches": []}) == build_messages(it, {"prompt": "v1"})


def test_patch_applies_to_its_task_only_in_item_language():
    for it in ITEMS:
        base = build_messages(it, {"prompt": "v1"})[0]["content"]
        out = build_messages(it, {"prompt": "v1", "instruction_patches": [P1, P3]})[0]["content"]
        own = P1 if it["task"] == "lookup" else P3
        assert out.split("\n\n")[0].endswith(" " + own["text"][it["language"]])
        assert out.replace(" " + own["text"][it["language"]], "", 1) == base


def test_patches_in_order_after_lookup_rule():
    it = next(i for i in ITEMS if i["task"] == "lookup" and i["language"] == "es")
    out = build_messages(it, {"prompt": "v1", "lookup_rule": True, "instruction_patches": [P2, P1]})[0]["content"]
    first = out.split("\n\n")[0]
    assert first.endswith(f"{LOOKUP_RULE['es']} [all-es] [lookup-es]")


def test_missing_language_raises():
    it = next(i for i in ITEMS if i["language"] == "sw")
    bad = {"id": "x", "task": "all", "text": {"en": "only English"}}
    with pytest.raises(KeyError):
        build_messages(it, {"prompt": "v1", "instruction_patches": [bad]})


def test_unknown_task_scope_raises():
    with pytest.raises(ValueError):
        build_messages(ITEMS[0], {"prompt": "v1", "instruction_patches": [{**P2, "task": "lookups"}]})


def test_patch_hash_is_order_independent_and_text_sensitive():
    h = patch_sha256(P1)
    assert h == patch_sha256({"task": "lookup", "id": "p1", "text": dict(reversed(list(P1["text"].items())))})
    assert h != patch_sha256({**P1, "text": {**P1["text"], "sw": "changed"}})


def test_patches_count_as_prompt_change_in_pair_labels():
    from replaygate.analysis.extras import single_change_label
    base = {"name": "q", "family": "qwen3", "size": "8B", "quant": "BF16"}
    assert single_change_label(base, {**base, "name": "q2", "instruction_patches": [P1]}) == "prompt"
