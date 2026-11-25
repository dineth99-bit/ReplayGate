"""Parser v2 (refined after a hand-check of pilot responses): locate the LAST '####'.

* its line (text after the marker up to the end of that line) has a candidate -> the first
  candidate on that line; if the line has '=', the first candidate after the last '='
* its line has no candidate and ends in ':' (a label) -> the first non-blank line after it
* its line is blank (whitespace / punctuation / markup only):
  - text after the marker: a bare candidate on the first non-blank line after it -> that one;
    else the LAST candidate after the marker; no candidate after it -> no answer
  - nothing after the marker: the LAST candidate in the last sentence before the marker;
    if that sentence has none -> no answer
* its line has only non-candidate text -> no answer (fail)
* no marker -> unchanged: the v1 rule (last candidate)
Choice: same structure; off the marker line only capital A-D count. Span: marker line, else the
first non-blank line after, else the last non-blank line before.
"""
import pytest

from replaygate.answers import PARSER_VERSION, extract, extract_strict, grade


@pytest.mark.parametrize("text,atype,expected,mode", [
    # marker line has a candidate
    ("#### 26", "int", "26", "marker"),
    ("#### 26 apples (25 - 1 + 2)", "int", "26", "marker"),
    ("#### 13 × 20 = 260", "int", "260", "marker"),
    ("#### 90 ÷ 6 = 15 maembe", "int", "15", "marker"),
    ("答案：#### 二十五元", "int", "25", "marker"),
    ("#### W-960: 321", "int", "321", "marker"),                      # product codes are not answers
    ("#### R-6319", "id", "R-6319", "marker"),
    # blank marker line: last candidate after, else last before
    ("####\n\n70 × 7 = 490\n\n490", "int", "490", "after_marker"),
    ("####  \n**117**", "int", "117", "after_marker"),
    ("कुल खर्च = 13 * 20 = 260 रुपये\n\n####", "int", "260", "before_marker"),
    ("315\n\n####", "int", "315", "before_marker"),
    ("Bei ya bidhaa W-960 ilikuwa 321. ####", "int", "321", "before_marker"),
    ("#### **", "int", None, "none"),                                   # nothing anywhere
    ("Rekodi R-4148 inatumika.\n####", "id", "R-4148", "before_marker"),
    # marker line with only non-candidate text: no answer
    ("The price was 583.\n\n#### No information available.", "int", None, "none"),
    ("记录中没有F-308。\n\n#### 无法确定", "int", None, "none"),
    ("#### None", "id", None, "none"),
    # no marker: unchanged
    ("The total is 45 dollars.", "int", "45", "fallback"),
    ("Record R-4821 from 2024-05-01, price 77", "int", "77", "fallback"),
    ("so it is r-4821.", "id", "R-4821", "fallback"),
])
def test_v2_numeric_and_id(text, atype, expected, mode):
    assert extract(text, atype) == (expected, mode)


@pytest.mark.parametrize("text,expected,mode", [
    ("#### b", "B", "marker"),
    ("#### 3", "C", "marker"),
    ("I think A is wrong, B is right #### D", "D", "marker"),
    ("Let me check.\n####\n\nC. Paris is the capital", "C", "after_marker"),
    ("The correct option is B.\n####", "B", "before_marker"),
    ("####\nthe answer is unclear", None, "none"),                     # lowercase off the marker line
    ("#### none of them", None, "none"),
    ("B is a good choice", "B", "fallback"),
])
def test_v2_choice(text, expected, mode):
    assert extract(text, "choice") == (expected, mode)


@pytest.mark.parametrize("text,expected,mode", [
    ("#### the Eiffel Tower", "the Eiffel Tower", "marker"),
    ("####\n\nthe Eiffel Tower\nmore text", "the Eiffel Tower", "after_marker"),
    ("the Eiffel Tower\n####", "the Eiffel Tower", "before_marker"),
    ("#### **", None, "none"),
    ("Answer: Paris", "Answer: Paris", "fallback"),
])
def test_v2_span(text, expected, mode):
    assert extract(text, "span") == (expected, mode)


def test_strict_rule_is_the_old_parser():
    assert extract_strict("315\n\n####", "int") == (None, "none")
    assert extract_strict("####\n\n70 × 7 = 490\n\n490", "int") == ("70", "marker")
    assert extract_strict("#### 26", "int") == ("26", "marker")


def test_grade_records_version_format_and_strict_outcome():
    item = {"answer": "260", "answer_type": "int", "language": "hi"}
    g = grade(item, "13 * 20 = 260\n\n####")
    assert g == {"parsed": "260", "parse_mode": "before_marker", "fail": 0, "format_ok": 0,
                 "strict_fail": 1, "strict_parse_mode": "none", "parser_version": PARSER_VERSION}
    g = grade(item, "#### 260")
    assert (g["fail"], g["format_ok"], g["strict_fail"]) == (0, 1, 0)
    g = grade(item, "#### 250")
    assert (g["fail"], g["format_ok"], g["strict_fail"]) == (1, 1, 1)


# ----------------------------------------------------------------------------- refinements
@pytest.mark.parametrize("text,atype,expected,mode", [
    # A1: non-answer text after a blank marker line -> no answer (no fallback to before the marker)
    ("The last price for W-960 is 321 and 583.\n\n####\nNo information available.", "int", None, "none"),
    ("…583 थी।\n\n####\nज्ञात नहीं", "int", None, "none"),
    # A2: only the last sentence before a trailing marker counts
    ("Los registros muestran 744 a partir del 2025-11-09.  No se puede determinar el precio en 2026-04-02.\n\n####",
     "int", "744", "before_marker"),                                   # v2.2: last candidate before (D3, v2 wording)
    ("Hamisi alitumia shilingi 48 kwa jumla. (2 x 24 = 48)\n\n####", "int", "48", "before_marker"),
    ("राम ने 2 सेब खरीदे। इसलिए, अब राम के पास 26 सेब हैं।\n\n####", "int", "26", "before_marker"),
    ("उत्तर: 37####\n", "int", "37", "before_marker"),
    # B: a label on the marker line -> the next non-blank line
    ("…vigente.\n\n#### Respuesta final:\nR-5446", "id", "R-5446", "after_label"),
    ("#### Respuesta final:\n\n**R-5143**", "id", "R-5143", "after_label"),
    ("#### Final answer:\nnot known", "int", None, "none"),
    # C: a bare candidate right after a blank marker line is the answer
    ("####\n\n9\n\n**Jibu:** 9\n\nKwa hiyo bei ilikuwa 911.", "int", "911", "after_marker"),   # v2.2: last after (D2a)
    ("####\n1.  245", "int", "245", "after_marker"),                  # a list item is not bare
    ("####\n\n**R-4148**\n\nKumbukumbu R-1466 na R-2038", "id", "R-2038", "after_marker"),
    # no marker: exactly the v1 rule
    ("Product W-960 costs 583 now", "int", "583", "fallback"),
])
def test_v2_refinements(text, atype, expected, mode):
    assert extract(text, atype) == (expected, mode)


@pytest.mark.parametrize("text,atype", [
    ("The total is 45 dollars.", "int"), ("Record R-4821 from 2024-05-01, price 77", "int"),
    ("so it is r-4821.", "id"), ("B is a good choice", "choice"), ("Answer: Paris", "span"), ("nothing here", "int"),
])
def test_no_marker_is_v1_apart_from_product_codes(text, atype):
    assert extract(text, atype) == extract_strict(text, atype)


def test_no_marker_excludes_product_codes():          # v2.2 D1 (v2 wording); v1 reads W-960 as -960
    assert extract_strict("…the price of product W-960", "int") == ("-960", "fallback")
    assert extract("…the price of product W-960", "int") == (None, "none")
    assert extract("उत्पाद D-960 की कीमत 2024-07-14: 252", "int") == ("252", "fallback")


def test_choice_and_span_refinements():
    assert extract("#### Respuesta final:\nB", "choice") == ("B", "after_label")
    assert extract("####\nthe passage does not say", "choice") == (None, "none")
    assert extract("#### Answer:\nthe Eiffel Tower", "span") == ("the Eiffel Tower", "after_label")


# ----------------------------------------------------------------------------- v2.2
@pytest.mark.parametrize("text,atype,expected,mode", [
    ("A. Gesi####", "choice", "A", "before_marker"),                     # D3: letter + option text before the marker
    ("B. हाइपोथेलेमस\n\n####", "choice", "B", "before_marker"),
    ("A. Theluji danganyifu ####\n", "choice", "A", "before_marker"),
    ("अभिलेख R-2687 2023-06-02 से लागू। यह 2023-10-21 के लिए लागू होगा।\n\n####", "id", "R-2687", "before_marker"),
    ("####\n\n4\n\n**Jibu:** 16\n\n**Sauti:** 16", "int", "16", "after_marker"),   # D2a: last after
    ("####\n\n0\n\nHivyo, bei ilikuwa 545.", "int", "545", "after_marker"),
    ("C\n\n####\n\nसाइनोएट्रियल नोड दाहिने आलिंद में स्थित होता है।", "choice", None, "none"),  # D2b kept (v2.1)
    ("The latest price is 982.\n\n####\nNo data available", "int", None, "none"),
    ("在“####”之后，照抄文章中回答该问题的原文词语：\n\n欧洲法院和最高国家法院。", "span", "欧洲法院和最高国家法院。", "after_label"),  # D4 kept
])
def test_v22_rules(text, atype, expected, mode):
    assert extract(text, atype) == (expected, mode)


def test_parser_version():
    assert PARSER_VERSION == "v2.2"
