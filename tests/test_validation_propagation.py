"""import-validation --propagate item|template (Phase 6, item 6)."""
import csv
import json

import pytest

from replaygate.tasks import generate_items, read_items, write_items
from replaygate.tasks.validation import import_validation

KEY = ("task", "invariant", "language", "paraphrase")


@pytest.fixture
def setup(tmp_path):
    items = generate_items(cases_per_task=40, paraphrases=1, seed=5)
    es = [it for it in items if it["language"] == "es"]
    rejected = es[0]
    accepted_same = next(it for it in es[1:] if all(it[k] == rejected[k] for k in KEY))
    accepted_other = next(it for it in items if it["language"] == "hi")
    d = tmp_path / "val"
    d.mkdir()
    with (d / "validate_es.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "language", "task", "text", "gold_answer", "english_reference", "ok", "comment"])
        w.writerow([rejected["item_id"], "es", rejected["task"], "", "", "", "0", "wrong agreement"])
        w.writerow([accepted_same["item_id"], "es", accepted_same["task"], "", "", "", "1", ""])
    with (d / "validate_hi.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["item_id", "language", "task", "text", "gold_answer", "english_reference", "ok", "comment"])
        w.writerow([accepted_other["item_id"], "hi", accepted_other["task"], "", "", "", "1", ""])
    return items, d, rejected, accepted_same, accepted_other


def test_item_level_is_default(setup):
    items, d, rejected, accepted_same, accepted_other = setup
    out, stats = import_validation(items, d)
    by = {it["item_id"]: it for it in out}
    assert by[rejected["item_id"]]["validated"] is False
    assert by[accepted_same["item_id"]]["validated"] is True
    assert sum(it["validated"] is False for it in out) == 1


def test_template_propagation(setup):
    items, d, rejected, accepted_same, accepted_other = setup
    out, stats = import_validation(items, d, propagate="template")
    same = [it for it in out if all(it[k] == rejected[k] for k in KEY)]
    assert len(same) > 2 and all(it["validated"] is False for it in same)   # incl. the accepted reviewed item
    others = [it for it in out if not all(it[k] == rejected[k] for k in KEY)]
    assert not any(it["validated"] is False for it in others)
    assert next(it for it in out if it["item_id"] == accepted_other["item_id"])["validated"] is True
    assert stats["es"]["templates_rejected"] == 1 and stats["es"]["items_invalidated"] == len(same)
    assert stats["hi"]["templates_rejected"] == 0


def test_bad_mode_raises(setup):
    items, d, *_ = setup
    with pytest.raises(ValueError):
        import_validation(items, d, propagate="case")


def test_cli_template_propagation(setup, tmp_path):
    from replaygate.cli import main
    items, d, rejected, *_ = setup
    write_items(items, tmp_path / "items.jsonl", {})
    main(["import-validation", "--items", str(tmp_path / "items.jsonl"), "--dir", str(d),
          "--out", str(tmp_path / "v.jsonl"), "--propagate", "template"])
    out = read_items(tmp_path / "v.jsonl")
    assert sum(it["validated"] is False for it in out) > 2
    m = json.loads((tmp_path / "v.manifest.json").read_text())
    assert m["params"]["propagate"] == "template"
