"""The grading parser (v3): the final answer is the last answer that a response states. The rule is written out at the top of
replaygate/answers.py. The first groups of cases come from parser v2; where v3 differs, a comment says so."""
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
    ("315\n\n####", "int", "315", "first_line"),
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
def test_numbers_and_ids(text, atype, expected, mode):
    assert extract(text, atype) == (expected, mode)


@pytest.mark.parametrize("text,expected,mode", [
    ("#### b", "B", "marker"),
    ("#### 3", "C", "marker"),
    ("I think A is wrong, B is right #### D", "D", "marker"),
    ("Let me check.\n####\n\nC. Paris is the capital", "C", "after_marker"),
    ("The correct option is B.\n####", "B", "stated"),
    ("####\nthe answer is unclear", None, "none"),                     # lowercase off the marker line
    ("#### none of them", None, "none"),
    ("B is a good choice", "B", "fallback"),
])
def test_choice(text, expected, mode):
    assert extract(text, "choice") == (expected, mode)


@pytest.mark.parametrize("text,expected,mode", [
    ("#### the Eiffel Tower", "the Eiffel Tower", "marker"),
    ("####\n\nthe Eiffel Tower\nmore text", "the Eiffel Tower", "after_marker"),
    ("the Eiffel Tower\n####", "the Eiffel Tower", "before_marker"),
    ("#### **", None, "none"),
    ("Answer: Paris", "Answer: Paris", "fallback"),
])
def test_span(text, expected, mode):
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
     "int", None, "none"),                                             # v3: the response declines to answer
    ("Hamisi alitumia shilingi 48 kwa jumla. (2 x 24 = 48)\n\n####", "int", "48", "before_marker"),
    ("राम ने 2 सेब खरीदे। इसलिए, अब राम के पास 26 सेब हैं।\n\n####", "int", "26", "before_marker"),
    ("उत्तर: 37####\n", "int", "37", "before_marker"),
    # B: a label on the marker line -> the next non-blank line
    ("…vigente.\n\n#### Respuesta final:\nR-5446", "id", "R-5446", "after_label"),
    ("#### Respuesta final:\n\n**R-5143**", "id", "R-5143", "after_label"),
    ("#### Final answer:\nnot known", "int", None, "none"),
    # C: a bare candidate right after a blank marker line is the answer
    ("####\n\n9\n\n**Jibu:** 9\n\nKwa hiyo bei ilikuwa 911.", "int", "911", "conclusion"),
    ("####\n1.  245", "int", "245", "after_marker"),                  # a list item is not a line of its own
    ("####\n\n**R-4148**\n\nKumbukumbu R-1466 na R-2038", "id", "R-4148", "after_marker"),      # v3: the stated one
    # no marker: exactly the v1 rule
    ("Product W-960 costs 583 now", "int", "583", "fallback"),
])
def test_blank_markers_and_labels(text, atype, expected, mode):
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
    ("B. हाइपोथेलेमस\n\n####", "choice", "B", "first_line"),
    ("A. Theluji danganyifu ####\n", "choice", "A", "before_marker"),
    ("अभिलेख R-2687 2023-06-02 से लागू। यह 2023-10-21 के लिए लागू होगा।\n\n####", "id", "R-2687", "before_marker"),
    ("####\n\n4\n\n**Jibu:** 16\n\n**Sauti:** 16", "int", "16", "stated"),
    ("####\n\n0\n\nHivyo, bei ilikuwa 545.", "int", "545", "conclusion"),
    ("C\n\n####\n\nसाइनोएट्रियल नोड दाहिने आलिंद में स्थित होता है।", "choice", "C", "first_line"),       # v3: answer first, then reasons
    ("The latest price is 982.\n\n####\nNo data available", "int", None, "none"),
    ("在“####”之后，照抄文章中回答该问题的原文词语：\n\n欧洲法院和最高国家法院。", "span", "欧洲法院和最高国家法院。", "after_label"),  # D4 kept
])
def test_positions_of_the_answer(text, atype, expected, mode):
    assert extract(text, atype) == (expected, mode)


# ----------------------------------------------------------------------------- v3: the answer comes first, the working after it
@pytest.mark.parametrize("text,atype,expected,mode", [
    # the working arrives at another value: that one counts
    ("#### 425\n\n12 x 25 = 300元\n因此，找回的金额是200元。", "int", "200", "conclusion"),
    ("#### 100\n\n小明付了500元，应该找回500-180=320元。", "int", "320", "conclusion"),
    ("#### 6\n\n28 × 7 = 196 shilingi.\n\n**Jibu:** 4", "int", "4", "stated"),
    ("#### 10 × 6 = 60\n60 + 200 = 260\nAnswer: 260", "int", "260", "stated"),
    ("#### R-1871\n\nR-1871 starts later. Therefore record R-2687 was in effect.", "id", "R-2687", "conclusion"),
    ("#### 4 英尺 = 48 英寸（因为 1 英尺 = 12 英寸）\n48 英寸 / 6 英寸 = 8 段", "int", "8", "conclusion"),
    # the working confirms the answer, or draws no conclusion: the stated one counts
    ("#### 306\n\n340 × 0.10 = 34\n340 - 34 = 306", "int", "306", "marker"),
    ("#### 8\n\nEach pen costs 4.", "int", "8", "marker"),
    ("#### 375\n\nKwa hivyo, katika saa 5, ingesafiri kilomita 5 x 75.", "int", "375", "marker"),           # no result
    ("#### 46\n\n因此使用最后一次更新记录即可。", "int", "46", "marker"),                                       # 一 is part of a word
    # answer first without a marker
    ("Jibu: **B. Kilifaulu**\n\n- **A** si sahihi\n- **C** inasema kitu kingine", "choice", "B", "stated"),
    ("A\n\n解析：选项 B 和 C 表达不清。", "choice", "A", "first_line"),
    ("A\n\nइसलिए, सही विकल्प **C** है।", "choice", "C", "stated"),
    # headings and lists are not answers
    ("#### 1. Cost\n3 + 4 = 7\n#### 2. Total\nSo the total is 21.", "int", "21", "after_marker"),
    ("#### I. 完全图\n度数为奇数。\n\n**答案：B**", "choice", "B", "stated"),
    ("分析选项：\nA. 0\nB. 1\n\n### 正确答案是：\n\n**C** ✅", "choice", "C", "after_label"),
    # digits and numerals
    ("#### 5 2 0", "int", "520", "marker"),
    ("####\n\n4 8 5", "int", "485", "after_marker"),
    ("#### 王芳一共花了 77 元。", "int", "77", "marker"),
    ("La respuesta final es 16.7.", "int", None, "none"),                 # not an integer
    # the response declines
    ("The price was 772.\n\nWe cannot determine the price on 2025-05-08. ####", "int", None, "none"),
    ("2023-07-01之前没有任何记录。所以产品F-421的价格为999。", "int", "999", "fallback"),
])
def test_the_last_stated_answer_counts(text, atype, expected, mode):
    assert extract(text, atype) == (expected, mode)


def test_a_response_that_was_cut_off_keeps_its_answer_unless_it_concludes_twice():
    step = "Kumbukumbu hii inaendelea kutumika hadi kumbukumbu ya baadaye ya bidhaa hiyo itakapoibadilisha. " * 3
    once = "#### 3\n\n" + step + "Hivyo, bei ilikuwa 509. Kumbuka kuwa kumb"
    assert extract(once, "int") == ("3", "marker")
    assert extract("#### 3\n\n" + step + "Hivyo, bei ilikuwa 509. Kwa hiyo, bei ilikuwa 509. Kumbuka kuwa kumb", "int") == ("509", "conclusion")


def test_parser_version():
    assert PARSER_VERSION == "v3.0"
