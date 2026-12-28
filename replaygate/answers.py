"""Answer extraction and the oracle.

Models answer in many scripts and formats. Normalization handles:
  * the final answer behind the "####" marker (requested by every prompt) or anywhere else in the response
  * non-ASCII decimal digits (Devanagari, Arabic-Indic, full-width, Bengali, Thai, ...)
  * thousands separators ("1,234", "1.234", "1 234") and integral decimals ("18.0")
  * Chinese numerals ("二十五", "两百零三")
  * record IDs ("R-4821", "R 4821", "r-4821") and ISO dates, which must not be read as answers
  * multiple choice: the option letter A-D in any surrounding text ("(B)", "选B", "Answer: c");
    a lone digit 1-4 is accepted as an option number
  * spans (XQuAD): lenient containment after Unicode/punctuation/case normalization, with a
    length cap so that copying the whole passage does not count as an answer

Parse failures are reported separately (per language) because they are a language effect
in their own right, not a model-quality effect to hide.

Parser v3.0 (primary grading; `extract`, `is_correct`, `grade`): the final answer is the LAST answer that the response
states. Many responses do not end with the answer. Some give it first and work it out afterwards, and the working can
arrive at another value; then the later value counts, as it would for a reader. A response states an answer in one of
three ways:
  * marker: the value on the line of a "####" (the first value on it, or the first one after the last "="). A numbered
    heading such as "#### 2. Total cost" is not an answer. If nothing follows the marker on its line, the next line
    counts if it holds only a value; if the line ends in ":", the next line counts if it is short.
  * label: a value behind "Answer:", "la respuesta correcta es", "最终答案是", "सही उत्तर:", "Jibu:" and similar words that
    open a line or a clause, on the same line or on the next one if that is short.
  * first line: the response opens with a line that holds only a value.
Text after the last stated answer replaces it (numbers and IDs only) if one of its last two sentences with a value draws a
conclusion: a result after "=", or a value in a sentence with "therefore", "por lo tanto", "因此", "इसलिए", "kwa hiyo" and
similar words. A sentence that repeats the stated answer confirms it. If the response was cut off at the token limit, the
later value counts only if the last two conclusions agree on it.
If the response states no answer, the LAST value counts: after the marker if text follows it, else before it, else in the
whole response. A complete response whose last sentence says that the answer cannot be determined has no answer.
On an announced line letters of any case and a lone digit 1-4 count as options, elsewhere only capital A-D. Integers
exclude record IDs, ISO dates and product codes ("W-960"). Chinese numerals count only where no other digits stand,
and a single one only on an announced line, so that the 一 in 一共 or 最后一次 is not read as 1. "5 2 0" alone on an announced line is 520.
Spans keep the rule of v2.2: the marker line, or the line after a label, else the first non-blank line after the marker,
else the last non-blank line before it; without a marker the last line.
Modes: marker | after_label | after_marker | stated | first_line | conclusion | before_marker | fallback | none;
`format_ok` = the final answer was read from the marker line, as instructed.
History: v2.2 (benchmark 1.x) always took the value on the last marker line, also if the response went on to another
answer, and without a marker the last value. CHANGELOG.md says what changed and why; `data/grading_audit/` holds the audits.
`extract_strict` is parser v1, kept for the strict sensitivity analysis.
"""
from __future__ import annotations

import re
import unicodedata

_DIGIT_BLOCKS = [0x0660, 0x06F0, 0x07C0, 0x0966, 0x09E6, 0x0A66, 0x0AE6, 0x0B66, 0x0BE6, 0x0C66,
                 0x0CE6, 0x0D66, 0x0E50, 0x0ED0, 0x0F20, 0x1040, 0x17E0, 0x1810, 0xFF10]
_DIGITS = {start + d: str(d) for start in _DIGIT_BLOCKS for d in range(10)}

_CN_DIGIT = {"零": 0, "〇": 0, "一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
_CN_UNIT = {"十": 10, "百": 100, "千": 1000, "万": 10000}
_CN_RUN = re.compile(r"[零〇一二两三四五六七八九十百千万]+")

_ID = re.compile(r"(?<![A-Za-z0-9])[Rr]\s*[-–—]?\s*(\d{3,5})(?!\d)")   # no \b: CJK characters count as word chars
_DATE = re.compile(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)")
_LETTER = re.compile(r"(?<![A-Za-z])([ABCDabcd])(?![A-Za-z])")
_LETTER_UPPER = re.compile(r"(?<![A-Za-z])([ABCD])(?![A-Za-z])")
_NUM = re.compile(r"-?\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?!\d)|-?\d+(?:[.,]\d+)*")


def cn_to_int(s: str) -> int | None:
    total, section, num = 0, 0, 0
    for ch in s:
        if ch in _CN_DIGIT:
            num = _CN_DIGIT[ch]
        elif ch in _CN_UNIT:
            unit = _CN_UNIT[ch]
            if unit == 10000:
                total += (section + num) * unit
                section, num = 0, 0
            else:
                section += (num or 1) * unit
                num = 0
        else:
            return None
    return total + section + num


def _digits(text: str) -> str:
    """Compatibility forms and the digits of all scripts, without Chinese numerals."""
    return unicodedata.normalize("NFKC", str(text)).translate(_DIGITS)


def _chinese(text: str) -> str:
    return _CN_RUN.sub(lambda m: str(v) if (v := cn_to_int(m.group())) is not None else m.group(), text)


def normalize(text: str) -> str:
    return _chinese(_digits(text))


def _to_int(tok: str) -> int | None:
    t = tok.replace("\u00a0", " ").replace("\u202f", " ")
    neg = t.startswith("-")
    t = t.lstrip("-")
    if re.fullmatch(r"\d{1,3}([., ]\d{3})+", t):           # thousands separators
        v = int(re.sub(r"[., ]", "", t))
    elif re.fullmatch(r"\d+[.,]\d+", t):                     # decimal: keep only if integral
        f = float(t.replace(",", "."))
        if abs(f - round(f)) > 1e-9:
            return None
        v = int(round(f))
    elif re.fullmatch(r"\d+", t):
        v = int(t)
    else:
        return None
    return -v if neg else v


def _span_norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s).lower()
    s = "".join(" " if unicodedata.category(ch).startswith("P") else ch for ch in s)
    return " ".join(s.split())


def extract_strict(text: str, answer_type: str) -> tuple[str | None, str]:
    """Parser v1 (strict): only the text after the last '####' counts.
    Return (parsed answer or None, how it was found: 'marker' | 'fallback' | 'none')."""
    if answer_type == "span":
        raw = unicodedata.normalize("NFKC", text or "")
        if "####" in raw:
            seg = raw.rsplit("####", 1)[1].strip().splitlines()
            return (seg[0].strip(), "marker") if seg and seg[0].strip() else (None, "none")
        lines = [ln.strip() for ln in raw.splitlines() if ln.strip()]
        return (lines[-1], "fallback") if lines else (None, "none")
    norm = normalize(text or "")
    if "####" in norm:
        seg, mode, pick = norm.rsplit("####", 1)[1], "marker", 0     # first candidate after marker
    else:
        seg, mode, pick = norm, "fallback", -1                       # last candidate in the text
    if answer_type == "choice":
        # after the marker any case counts; without it only capitals (else the article "a" reads as A)
        letters = _LETTER.findall(seg) if mode == "marker" else _LETTER_UPPER.findall(seg)
        if letters:
            return letters[pick].upper(), mode
        digits = re.findall(r"(?<!\d)([1-4])(?!\d)", seg) if mode == "marker" else []
        return ("ABCD"[int(digits[0]) - 1], mode) if digits else (None, "none")
    if answer_type == "id":
        ids = _ID.findall(seg)
        return (f"R-{ids[pick]}", mode) if ids else (None, "none")
    seg = _DATE.sub(" ", _ID.sub(" ", seg))
    vals = [v for v in (_to_int(m.group()) for m in _NUM.finditer(seg)) if v is not None]
    return (str(vals[pick]), mode) if vals else (None, "none")


PARSER_VERSION = "v3.0"
_PRODUCT = re.compile(r"(?<![A-Za-z0-9])[A-Z]-\d{3}(?!\d)")
_THINK = re.compile(r"^\s*<think>\s*</think>\s*")            # the empty block that the Qwen3 template prefills
_MARKUP = r"(?:[^\w:：]|_)*"                                 # anything between words except a colon
_THUS = r"(?:so|therefore|thus|hence|por\s+lo\s+tanto|entonces|因此|所以|综上|इसलिए|अतः|kwa\s+hiyo|kwa\s+hivyo|hivyo)"
_LABEL = re.compile(r"(?ix)(?:^|(?<=[.。!！?？।,，;；:：]))" + _MARKUP + "(?:" + _THUS + r"[\s,，]*)?" + _MARKUP + r"""(?:
    (?:the\s+)?(?:(?:final|correct|right)\s+)*answer(?:\s+is(?:\s+option)?)? | (?:the\s+)?(?:correct|right)\s+(?:option|choice)(?:\s+is)?
  | (?:la\s+)?respuesta(?:\s+(?:final|correcta))*(?:\s+es)? | (?:la\s+)?opci[óo]n\s+correcta(?:\s+es)?
  | (?:最终|正确|最后)*的?答案(?:应该|应)?(?:是|为|选)? | 正确的?选项(?:应该|应)?(?:是|为)?
  | (?:(?:अंतिम|सही)\s+)*(?:उत्तर|जवाब)(?:\s+है)? | सही\s+विकल्प(?:\s+है)?
  | (?:jibu|jawabu|jawab)(?:\s+(?:la\s+mwisho|sahihi))*(?:\s+ni)? | chaguo\s+(?:sahihi|lililo\s+sahihi)(?:\s+ni)?
  )""" + _MARKUP + r"(?P<colon>[:：])?" + _MARKUP)
_VERB_LAST = re.compile(r"\W*(?:[A-Da-d]|R\s*-?\s*\d+|[\d.,]+)\W*है")                 # Hindi: "सही विकल्प C है"
_UNFINISHED = re.compile(r"\d\s*[x×*+/÷-]\s*\d+\W*$")                                 # "5 x 75" without a result
_VERB = re.compile(r"(?:\b(?:is|is option|es|ni)|[是为选]|है)[\s*_:：]*$", re.I)          # a label without a colon needs one
_CONCLUDES = re.compile(r"""(?ix)(?<![a-z])(?:therefore|thus|hence|so|in\s+total|in\s+conclusion|por\s+lo\s+tanto|por\s+tanto
  | entonces|as[íi]\s+que|en\s+total|en\s+conclusi[óo]n|kwa\s+hiyo|kwa\s+hivyo|hivyo|kwa\s+jumla|kwa\s+kawaida)(?![a-z])
  | 因此|所以|故|总共|一共|总之|综上 | इसलिए|अतः|अत:|कुल|इस\s+प्रकार""")
_DECLINES = re.compile(r"""(?ix)
    (?:cannot|can't|can\s+not|could\s+not|not\s+possible\s+to|unable\s+to|impossible\s+to)\s+(?:be\s+)?(?:determin|find|found|answer|give|provide|know)
  | (?:not\s+enough|insufficient|no)\s+(?:\w+\s+)?information | (?:is|are)\s+not\s+(?:provided|available|specified|given)
  | (?:there\s+is|we\s+have)\s+no\s+(?:\w+\s+)?(?:record|price|data)
  | no\s+(?:se\s+puede|es\s+posible|podemos)\s+(?:determinar|encontrar|saber|responder|dar) | no\s+est[áa]\s+disponible
  | no\s+hay\s+(?:\w+\s+)?(?:informaci[óo]n|registro|datos|precio)
  | 无法(?:确定|得知|判断|回答|找到) | 不能确定 | 没有(?:[^。，]{0,12})(?:记录|信息|价格|数据)
  | (?:निर्धारित|ज्ञात|उपलब्ध)\s+नहीं | (?:जानकारी|अभिलेख|आंकड़ा|कीमत)\s+(?:उपलब्ध\s+)?नहीं | नहीं\s+(?:बताया|दी\s+गई|दिया\s+गया|मिल)
  | haiwezi\s+kujulikana | hakuna\s+(?:\w+\s+)?(?:taarifa|kumbukumbu|bei|habari|maelezo) | haijulikani | haipatikani""")
_NUMBERED = re.compile("^" + _MARKUP + r"(?:\d{1,2}|[IVX]{1,4}|[A-Da-d]|(?:step|paso|hatua(?:\s+ya)?|चरण)\s*\d+|步骤\s*\d+|第\s*\d+\s*步)"
                       r"\s*[.、:：)）]\s*\S", re.I)
_CN_LONG = re.compile(r"[零〇一二两三四五六七八九十百千万]{2,}")   # a single one may be part of a word (最后一次)
_SENTENCE = re.compile(r"(?<=[。!！?？।])|(?<=[.])\s+")
_ENDS = (*".。!！?？।)）」”\"`", "**", "$$", "\\]", "####")
_NO_INTEGER = "not an integer"
_SHORT, _SHORT_LINE = 250, 60                                # characters; 384 tokens (the limit) are never as short as 250


def _blank(s: str) -> bool:
    """Whitespace, punctuation or markup only (no letter or digit in any script)."""
    return not any(ch.isalnum() for ch in s)


def _ints(seg: str) -> list[str]:
    return [str(v) for v in (_to_int(m.group()) for m in _NUM.finditer(seg)) if v is not None]


def _candidates(seg: str, answer_type: str, announced: bool) -> list[str]:
    """All values in a segment. `announced`: the segment stands where the response announces its answer."""
    if answer_type == "choice":
        letters = (_LETTER if announced else _LETTER_UPPER).findall(seg)
        if letters:
            return [x.upper() for x in letters]
        number = re.fullmatch(r"\W*([1-4])\W*", seg) if announced else None
        return ["ABCD"[int(number[1]) - 1]] if number else []
    if answer_type == "id":
        return [f"R-{x}" for x in _ID.findall(seg)]
    seg = _PRODUCT.sub(" ", _DATE.sub(" ", _ID.sub(" ", seg)))
    if announced and re.fullmatch(r"\W*\d(?: \d)+\W*", seg):
        seg = seg.replace(" ", "")
    return _ints(seg) or _ints(_chinese(seg) if announced else _CN_LONG.sub(lambda m: _chinese(m.group()), seg))


def _announced(seg: str, answer_type: str) -> str | None:
    """The value on a line that announces the answer: the first one; for numbers and IDs after the last "=" if there is one."""
    if "=" in seg and answer_type != "choice":
        c = _candidates(seg.rsplit("=", 1)[1], answer_type, announced=True)
        if c:
            return c[0]
    c = _candidates(seg, answer_type, announced=True)
    return c[0] if c else None


def _alone(line: str, answer_type: str) -> str | None:
    """The value of a line that holds nothing else, except the text of the option behind an option letter ("B. Paris")."""
    if answer_type == "choice":
        m = re.fullmatch(_MARKUP + r"([ABCD])(?:" + _MARKUP + "|" + _MARKUP + r"[.、:)）]\s*.*)", line)
        return m[1] if m else None
    c = _candidates(line, answer_type, announced=True)
    return c[0] if len(c) == 1 and not re.search(r"[^\W\d_]", _ID.sub(" ", line)) else None


def _labelled(line: str, answer_type: str) -> str | None:
    """The value behind the last answer label of a line; "" if the line ends with the label; None without a label."""
    got = None
    for m in _LABEL.finditer(line):
        rest = line[m.end():]
        if m["colon"] or _VERB.search(m.group()) or _VERB_LAST.match(rest):
            value = "" if _blank(rest) else _announced(rest, answer_type)
            got = _NO_INTEGER if value is None and _fraction(rest, answer_type) else got if value is None else value
    return got


def _fraction(seg: str, answer_type: str) -> bool:
    """The segment gives a number, but one that is not an integer ("16.7"). It answers no question of this benchmark."""
    first = _NUM.search(seg) if answer_type == "int" else None
    return first is not None and _to_int(first.group()) is None and re.fullmatch(r"-?\d+[.,]\d+", first.group()) is not None


def _sentences(lines) -> list[str]:
    return [s for ln in lines for s in _SENTENCE.split(ln) if not _blank(s)]


def _conclusion(sentences: list[str], answer_type: str, stated: str) -> str | None:
    """The value of the last sentence that draws a conclusion."""
    for x in reversed(sentences):
        if _UNFINISHED.search(_DATE.sub(" ", x)):
            continue
        result = _candidates(x.rsplit("=", 1)[1], answer_type, announced=False) if "=" in x and answer_type == "int" else []
        if result:
            return result[0]
        c = _candidates(x, answer_type, announced=False)
        if stated in c:
            return stated
        if _CONCLUDES.search(x):
            return c[-1]
    return None


def _complete(body: str) -> bool:
    """Not cut off at the token limit: the response is short, or it ends like a sentence or with markup."""
    body = re.sub(r"[^\w.。!！?？।)）」”\"`*$\]#]+$", "", body)
    return len(body) < _SHORT or body.endswith(_ENDS)


def _stated(lines: list[str], answer_type: str) -> list[tuple[int, str, str]]:
    """Every answer that the response states: (line, value, mode)."""
    out, expect, opening = [], None, True                    # expect: the line before announced an answer
    for k, line in enumerate(lines):
        if "####" in line:
            before, after = line.rsplit("####", 1)
            after, expect, opening = after.lstrip("#"), None, opening and _blank(line)
            if not _blank(after):
                follows = [x for x in lines[k + 1:] if not _blank(x)]
                option = answer_type == "choice" and re.match(_MARKUP + r"[A-Da-d]\s*[.、:：)）]", after)
                if _NUMBERED.match(after) and follows and not (option and not any("####" in x for x in follows)):
                    continue                                 # a heading
                value = _announced(after, answer_type) or (_NO_INTEGER if _fraction(after, answer_type) else None)
                if value is not None:
                    out.append((k, value, "marker"))
                elif _is_label(after):
                    expect = "after_label"
            else:
                value = None if _blank(before) else _labelled(before, answer_type)
                if value:
                    out.append((k, value, "before_marker"))
                else:
                    expect = "after_marker"
            continue
        if _blank(line):
            continue
        if expect or opening:
            nxt = next((x for x in lines[k + 1:] if not _blank(x)), "")
            value = None if _NUMBERED.match(line) and _NUMBERED.match(nxt) else _alone(line, answer_type)      # not a list
            if value is None and expect == "after_label" and not _NUMBERED.match(line) and len(line.strip()) <= _SHORT_LINE:
                value = _announced(line, answer_type)
            if value is not None:
                out.append((k, value, expect or "first_line"))
        expect, opening = None, False
        value = _labelled(line, answer_type)
        if value == "":
            expect = "after_label"
        elif value is not None:
            out.append((k, value, "stated"))
    return out


def _is_label(line: str) -> bool:
    return line.rstrip().rstrip("*_ ").endswith((":", "："))


def _first_nonblank(lines) -> str | None:
    return next((ln for ln in lines if not _blank(ln)), None)


def _extract_span_v2(text: str) -> tuple[str | None, str]:
    raw = unicodedata.normalize("NFKC", text or "")
    if "####" not in raw:
        return extract_strict(text, "span")
    before, after = raw.rsplit("####", 1)
    line, _, rest = after.partition("\n")
    if not _blank(line):
        if _is_label(line):
            nxt = _first_nonblank(rest.splitlines())
            return (nxt.strip(), "after_label") if nxt else (None, "none")
        return line.strip(), "marker"
    nxt = _first_nonblank(rest.splitlines())
    if nxt is not None:
        return nxt.strip(), "after_marker"
    prev = _first_nonblank(reversed(before.splitlines()))
    return (prev.strip(), "before_marker") if prev else (None, "none")


def extract(text: str, answer_type: str) -> tuple[str | None, str]:
    """Parser v3 (see module docstring). Return (parsed answer or None, mode)."""
    if answer_type == "span":
        return _extract_span_v2(text)
    body = _THINK.sub("", _digits(text or ""))
    lines, complete = body.split("\n"), _complete(body)
    stated = _stated(lines, answer_type)
    if stated:
        k, value, mode = stated[-1]
        if answer_type != "choice":                          # does the text after it arrive at another value?
            rest = [x for x in _sentences(lines[k + 1:]) if _candidates(x, answer_type, announced=False)]
            if complete:
                later = _conclusion(rest[-2:], answer_type, value)
            else:                                            # cut off: only if it arrives there twice in a row
                ends = [_conclusion([x], answer_type, value) for x in rest if x.rstrip().endswith(_ENDS)]
                ends = [v for v in ends if v is not None][-2:]
                later = ends[0] if len(ends) == 2 and ends[0] == ends[1] else None
            if later is not None and later != value:
                return later, "conclusion"
        return (None, "none") if value == _NO_INTEGER else (value, mode)
    seg, mode = body, "fallback"
    if "####" in body:
        before, after = body.rsplit("####", 1)
        line, _, rest = after.partition("\n")
        if not _blank(line) and _blank(rest):                # "#### No information."
            return None, "none"
        seg, mode = (before, "before_marker") if _blank(after) else (after, "after_marker")
    if complete and answer_type != "choice":
        last = ([x for x in _sentences(seg.split("\n")) if _labelled(x, answer_type) != ""] or [""])[-1]
        if _DECLINES.search(last) and not _candidates(last, answer_type, announced=False):
            return None, "none"
    c = _candidates(seg, answer_type, announced=False)
    return (c[-1], mode) if c else (None, "none")


def _correct(item: dict, parsed: str | None) -> bool:
    if parsed is None:
        return False
    if item["answer_type"] == "span":
        return span_match(parsed, item["answer"], item.get("language"))
    return parsed == item["answer"]


def grade(item: dict, response: str) -> dict:
    """Everything recorded per response: primary outcome (v3), format_ok, strict outcome (v1)."""
    parsed, mode = extract(response, item["answer_type"])
    s_parsed, s_mode = extract_strict(response, item["answer_type"])
    return {"parsed": parsed, "parse_mode": mode, "fail": int(not _correct(item, parsed)),
            "format_ok": int(mode == "marker"), "strict_fail": int(not _correct(item, s_parsed)),
            "strict_parse_mode": s_mode, "parser_version": PARSER_VERSION}


def span_match(pred: str, gold: str, language: str | None = None) -> bool:
    p, g = _span_norm(pred), _span_norm(gold)
    if language in ("zh", "ja", "th"):
        p, g = p.replace(" ", ""), g.replace(" ", "")
    if not p or not g:
        return False
    if g in p:
        return len(p) <= 3 * len(g) + 20          # contains the gold span, but is not a passage dump
    return p in g and len(p) >= 0.6 * len(g)      # a slightly shortened gold span


def is_correct(item: dict, response: str) -> tuple[bool, str | None, str]:
    """Primary outcome: (correct, parsed answer, parse mode)."""
    parsed, mode = extract(response, item["answer_type"])
    return _correct(item, parsed), parsed, mode
