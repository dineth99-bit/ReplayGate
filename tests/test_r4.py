"""Revision 4, package 4: the failure categoriser, declared development weights and frozen patch hashes."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase11/dev"))
import r4lib  # noqa: E402

LOOK = {"task": "lookup", "language": "en", "answer_type": "int", "answer": "365",
        "question": "What was the price of product L-755 on 2025-09-05?",
        "context_lines": ["Record R-9635: from 2025-07-02, the price of product L-755 is 365.",
                          "Record R-4409: from 2024-02-14, the price of product J-759 is 438.",
                          "Record R-7798: from 2025-12-15, the price of product L-755 is 502.",
                          "Record R-1111: from 2024-01-01, the price of product L-755 is 120."]}
ARIT = {"task": "arithmetic", "language": "hi", "answer_type": "int", "answer": "91", "question": "...", "context_lines": []}


def row(parsed, fail=1, resp="#### x"):
    return {"parsed": parsed, "fail": fail, "response": resp, "parse_mode": "marker"}


@pytest.mark.parametrize("parsed,cat", [("502", "lookup_future_record"), ("120", "lookup_superseded"),
                                        ("438", "lookup_other_product"), ("777", "lookup_other_value"),
                                        ("0", "lookup_declines"), (None, "lookup_declines")])
def test_lookup_categories(parsed, cat):
    assert r4lib.categorise(LOOK, row(parsed)) == cat


def test_pass_and_format_and_script():
    assert r4lib.categorise(LOOK, row("365", fail=0)) is None
    assert r4lib.categorise(LOOK, row(None, resp="I cannot tell.")) == "no_final_answer"
    assert r4lib.categorise(ARIT, row("90", resp="The answer is #### 90")) == "wrong_script"
    assert r4lib.categorise(ARIT, row("90", resp="कुल #### 90")) == "arithmetic_wrong"


def test_record_ids_categorised():
    it = {**LOOK, "answer_type": "id", "answer": "R-9635", "question": "Which record applies to product L-755 on 2025-09-05?"}
    assert r4lib.categorise(it, row("R-7798")) == "lookup_future_record"
    assert r4lib.categorise(it, row("R-4409")) == "lookup_other_product"


def test_declared_weights_equal_task_mass():
    items = [{"language": "hi", "task": "arithmetic"}] * 3 + [{"language": "hi", "task": "lookup"}] * 9 + \
            [{"language": "en", "task": "lookup"}] * 4
    w = r4lib.declared_weights(items)
    tot = r4lib.TRAFFIC["hi"] + r4lib.TRAFFIC["en"]
    assert np.isclose(w[:3].sum(), r4lib.TRAFFIC["hi"] / 2 / tot) and np.isclose(w[3:12].sum(), w[:3].sum())
    assert np.isclose(w[12:].sum(), r4lib.TRAFFIC["en"] / tot)


def test_edited_patch_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(r4lib, "CONFIGS", tmp_path / "c.json")
    p = {"id": "p1", "task": "lookup", "text": {"en": "a"}}
    vs = [{"name": "v0", "model": "qwen3", "parent": None, "change": {}},
          {"name": "p1", "model": "qwen3", "parent": "v0", "change": {"instruction_patches": [p]},
           "patch_sha256": {"p1": r4lib.patch_sha256(p)}}]
    doc = r4lib.build_configs(vs)
    assert doc["configs"][1]["instruction_patches"] == [p] and doc["configs"][0]["name"] == "v0"
    vs[1]["change"]["instruction_patches"] = [{**p, "text": {"en": "b"}}]
    with pytest.raises(AssertionError):
        r4lib.build_configs(vs)
