import datetime as dt
import json
import re

import numpy as np
import pytest

from replaygate.answers import extract
from replaygate.stats import BettingEProcess, alpha_spend, mcnemar_pvalue_worse, wilson_interval
from replaygate.tasks import generate_items, sha256_file, write_items
from replaygate.tasks.prompts import build_messages, retrieve


# ----------------------------------------------------------------------------- answers
@pytest.mark.parametrize("text,atype,expected", [
    ("The total is 45 dollars.", "int", "45"),
    ("#### ४५", "int", "45"),                     # Devanagari digits
    ("答案：#### 二十五元", "int", "25"),          # Chinese numerals
    ("#### １２３", "int", "123"),                 # full-width digits
    ("#### 1,234", "int", "1234"),
    ("#### 1.234", "int", "1234"),                 # European thousands separator
    ("#### 18.0", "int", "18"),
    ("Record R-4821 from 2024-05-01, price 77", "int", "77"),  # IDs and dates are not answers
    ("#### R 4821", "id", "R-4821"),
    ("so it is r-4821.", "id", "R-4821"),
    ("两百零三", "int", "203"),
])
def test_extract(text, atype, expected):
    assert extract(text, atype)[0] == expected


@pytest.mark.parametrize("text,atype,expected", [
    ("#### 记录R-6319", "id", "R-6319"),                         # ID directly after CJK text
    ("适用的是记录R-6319的价格", "id", "R-6319"),                  # ID between CJK characters
    ("记录R-7374：自2025-11-14起，价格为321", "int", "321"),       # CJK-adjacent ID and date are not answers
    ("#### 自2024-05-01起为77", "int", "77"),
])
def test_extract_ids_and_dates_next_to_cjk(text, atype, expected):
    assert extract(text, atype)[0] == expected


def test_extract_reports_failure():
    assert extract("I am not sure.", "int") == (None, "none")


# ----------------------------------------------------------------------------- tasks
@pytest.fixture(scope="module")
def items():
    return generate_items(cases_per_task=60, paraphrases=2, seed=3)


def test_no_unfilled_placeholders_and_unique_ids(items):
    assert len({it["item_id"] for it in items}) == len(items)
    for it in items:
        text = it["question"] + " ".join(it["context_lines"])
        assert not re.search(r"\{[a-z_]+\}", text), it["item_id"]


def test_parallel_items_share_answer(items):
    by_case = {}
    for it in items:
        by_case.setdefault(it["case_id"], set()).add(it["answer"])
    assert all(len(v) == 1 for v in by_case.values())
    langs = {it["language"] for it in items}
    assert langs == {"en", "es", "zh", "hi", "sw"}


def test_lookup_answers_recomputed_from_rendered_context(items):
    """The gold answer must follow from the text the model sees (English rendering)."""
    rec = re.compile(r"Record (R-\d+): from (\d{4}-\d{2}-\d{2}), the price of product ([A-Z]-\d{3}) is (\d+)\.")
    for it in (i for i in items if i["task"] == "lookup" and i["language"] == "en" and i["paraphrase"] == 0):
        code = re.search(r"[A-Z]-\d{3}", it["question"]).group()
        qdate = dt.date.fromisoformat(re.search(r"\d{4}-\d{2}-\d{2}", it["question"]).group())
        rows = [m.groups() for m in map(rec.match, it["context_lines"]) if m and m.group(3) == code]
        valid = sorted((dt.date.fromisoformat(d), rid, price) for rid, d, _, price in rows
                       if dt.date.fromisoformat(d) <= qdate)
        _, rid, price = valid[-1]
        assert it["answer"] == (price if it["answer_type"] == "int" else rid)


def test_arithmetic_numbers_survive_rendering(items):
    """Every language rendering of a case contains the same numbers."""
    by_case = {}
    for it in (i for i in items if i["task"] == "arithmetic" and i["paraphrase"] == 0):
        by_case.setdefault(it["case_id"], {})[it["language"]] = sorted(re.findall(r"\d+", it["question"]))
    for case, per in by_case.items():
        assert len({tuple(v) for v in per.values()}) == 1, (case, per)


def test_frozen_set_hash_is_deterministic(tmp_path):
    a = write_items(generate_items(cases_per_task=10, seed=1), tmp_path / "a.jsonl", {})
    b = write_items(generate_items(cases_per_task=10, seed=1), tmp_path / "b.jsonl", {})
    assert a["sha256"] == b["sha256"] == sha256_file(tmp_path / "a.jsonl")


def test_retrieval_k_keeps_matching_records_first(items):
    it = next(i for i in items if i["task"] == "lookup")
    code = re.search(r"[A-Z]-\d{3}", it["question"]).group()
    top = retrieve(it, 2)
    assert len(top) == 2 and code in top[0]
    assert "####" in build_messages(it, {"prompt": "v1"})[0]["content"]


def test_retrieval_k_finds_product_code_in_every_language(items):
    # the code must be found in the question and its records ranked first in every language,
    # including Chinese where the code sits between CJK characters (no regex word boundary)
    for lang in ("en", "es", "zh", "hi", "sw"):
        for it in [i for i in items if i["task"] == "lookup" and i["language"] == lang][:20]:
            code = re.search(r"[A-Z]-\d{3}", it["question"]).group()
            n_hits = sum(code in ln for ln in it["context_lines"])
            top = retrieve(it, 2)
            assert sum(code in ln for ln in top) == min(2, n_hits), (lang, it["item_id"])


# ----------------------------------------------------------------------------- stats
def test_alpha_spending_sums_to_alpha():
    assert sum(alpha_spend(0.05, k) for k in range(1, 200_000)) == pytest.approx(0.05, rel=1e-4)


def test_mcnemar_direction():
    assert mcnemar_pvalue_worse(30, 5) < 0.001 and mcnemar_pvalue_worse(5, 30) > 0.99


def test_wilson_matches_known_value():
    lo, hi = wilson_interval(2, 40)
    assert lo == pytest.approx(0.0138, abs=1e-3) and hi == pytest.approx(0.165, abs=1e-3)


def test_betting_eprocess_type1():
    rng = np.random.default_rng(0)
    crossings = 0
    for _ in range(400):
        ep = BettingEProcess()
        y = np.where(rng.random(2000) < 0.5, 1.0, -1.0)
        crossings += any(ep.update(b) >= np.log(20) for b in np.split(y, 20))
    assert crossings / 400 <= 0.08


# ----------------------------------------------------------------------------- answer formats
@pytest.mark.parametrize("text,expected", [
    ("#### B", "B"), ("The answer is (C).", "C"), ("答案：#### 选B", "B"), ("#### 3", "C"),
    ("B is a good choice", "B"),                      # the article "a" must not read as option A
    ("I think A is wrong, B is right #### D", "D"),
])
def test_extract_choice(text, expected):
    assert extract(text, "choice")[0] == expected


def test_span_match_is_lenient_but_rejects_passage_dumps():
    from replaygate.answers import span_match
    assert span_match("308 points", "308")
    assert span_match("Denver Bronco", "Denver Broncos")
    assert span_match("黑豹队丢了308分", "308", "zh")
    assert not span_match("The Panthers defense gave up 308 points in the regular season. " * 3, "308")


# ----------------------------------------------------------------------------- external loaders (fixtures)
def test_mgsm_loader(tmp_path):
    from replaygate.tasks.external import load_mgsm
    d = tmp_path / "mgsm_rev2"
    d.mkdir()
    (d / "mgsm_en.tsv").write_text("Two apples and three apples?\t5\nBig number?\t1,234\n", encoding="utf-8")
    (d / "mgsm_sw.tsv").write_text("Matufaha mawili na matatu?\t5\nNamba kubwa?\t1,234\n", encoding="utf-8")
    items = load_mgsm(["en", "sw"], tmp_path)
    assert len(items) == 4 and {it["answer"] for it in items} == {"5", "1234"}
    with pytest.raises(ValueError):
        load_mgsm(["hi"], tmp_path)                       # MGSM has no Hindi


def test_xquad_loader_splits_sentences(tmp_path):
    from replaygate.tasks.external import load_xquad
    d = tmp_path / "xquad"
    d.mkdir()
    for lang, ctx, q, a in (("en", "Denver won. The score was 24 to 10.", "What was the score?", "24 to 10"),
                            ("zh", "丹佛赢了。比分是24比10。", "比分是多少？", "24比10")):
        doc = {"data": [{"title": "t", "paragraphs": [{"context": ctx, "qas": [
            {"id": "q1", "question": q, "answers": [{"text": a, "answer_start": 0}]}]}]}]}
        (d / f"xquad.{lang}.json").write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    items = load_xquad(["en", "zh"], tmp_path)
    assert [len(it["context_lines"]) for it in items] == [2, 2]
    assert items[0]["answer_type"] == "span" and items[0]["case_id"] == items[1]["case_id"]
    assert retrieve(items[1], 1) == ["比分是24比10。"]       # character-bigram retrieval for Chinese
    with pytest.raises(ValueError):
        load_xquad(["sw"], tmp_path)                      # XQuAD has no Swahili


def _belebele_row(code, link, qn, passage, question, correct):
    return {"link": link, "question_number": qn, "flores_passage": passage, "question": question,
            "mc_answer1": "w", "mc_answer2": "x", "mc_answer3": "y", "mc_answer4": "z",
            "correct_answer_num": str(correct), "dialect": code}


def test_belebele_loader(tmp_path):
    from replaygate.tasks.external import load_belebele
    d = tmp_path / "Belebele"
    d.mkdir()
    for code in ("eng_Latn", "swh_Latn"):
        rows = [_belebele_row(code, "L1", 1, "One. Two.", "Q?", 2), _belebele_row(code, "L1", 2, "One. Two.", "Q2?", 4)]
        (d / f"{code}.jsonl").write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    items = load_belebele(["en", "sw"], str(tmp_path))
    assert len(items) == 4 and {it["answer"] for it in items} == {"B", "D"}
    assert items[0]["options"] == ["w", "x", "y", "z"] and len(items[0]["context_lines"]) == 2
    msg = build_messages(items[0], {"prompt": "v1"})[0]["content"]
    assert "A. w" in msg and "D. z" in msg and "####" in msg


def test_global_mmlu_loader_keeps_culturally_agnostic(tmp_path):
    import pandas as pd
    from replaygate.tasks.external import load_global_mmlu
    for lang in ("en", "hi"):
        pd.DataFrame([
            {"sample_id": "algebra/test/0", "subject": "algebra", "question": "1+1?", "option_a": "1",
             "option_b": "2", "option_c": "3", "option_d": "4", "answer": "B", "cultural_sensitivity_label": "CA"},
            {"sample_id": "history/test/0", "subject": "us_history", "question": "Who?", "option_a": "a",
             "option_b": "b", "option_c": "c", "option_d": "d", "answer": "A", "cultural_sensitivity_label": "CS"},
        ]).to_json(tmp_path / f"{lang}.jsonl", orient="records", lines=True)
    items = load_global_mmlu(["en", "hi"], str(tmp_path), subset="CA", n=None)
    assert len(items) == 2 and all(it["answer"] == "B" and it["invariant"] == "global_mmlu:algebra" for it in items)
    assert all(it["validated"] is None for it in items)    # translation quality varies: not pre-validated


def _gmmlu_rows(subject, n, answers):
    return [{"sample_id": f"{subject}/test/{i}", "subject": subject, "question": f"q{i}", "option_a": "a",
             "option_b": "b", "option_c": "c", "option_d": "d", "answer": answers[i],
             "cultural_sensitivity_label": "CA"} for i in range(n)]


def test_global_mmlu_drop_misaligned_subjects(tmp_path):
    # zh rows of "hist" are misaligned (2 of 3 answers differ; the third matches by chance):
    # the whole subject is dropped, not just the detected rows
    import pandas as pd
    from replaygate.tasks.external import load_global_mmlu
    good = _gmmlu_rows("algebra", 4, "ABCD")
    for lang, hist in (("en", "ABC"), ("hi", "ABC"), ("zh", "CDC")):
        pd.DataFrame(good + _gmmlu_rows("hist", 3, hist)).to_json(tmp_path / f"{lang}.jsonl", orient="records", lines=True)
    with pytest.raises(ValueError, match="answer differs"):
        load_global_mmlu(["en", "hi", "zh"], str(tmp_path), subset="CA", n=None)
    report = {}
    items = load_global_mmlu(["en", "hi", "zh"], str(tmp_path), subset="CA", n=None, drop_misaligned=True, report=report)
    assert {it["invariant"] for it in items} == {"global_mmlu:algebra"} and len(items) == 12
    assert report["dropped_subjects"] == {"hist": {"mismatched": 2, "questions": 3}}
    assert report["dropped_questions"] == []
