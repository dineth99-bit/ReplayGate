"""Answer extraction and the oracle.

Models answer in many scripts and formats. Normalization handles:
  * "####" marker (requested by every prompt); falls back to the last candidate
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

Parser v2.2 (primary grading; `extract`, `is_correct`, `grade`). History: v2 -> v2.1 -> v2.2: v2 wording for D1, D2a, D3; v2.1 for D2b, D4.
Locate the LAST "####"; its "marker line" is the text after it up to the end of that line.
  * marker line has a candidate -> the first candidate on it; if it contains "=", the first
    candidate after the last "=" (if there is none after "=", the first candidate on the line)
  * marker line has no candidate and ends in ":" (a label such as "Respuesta final:") -> the
    first non-blank line after it, read like a marker line (D4)
  * marker line blank (whitespace / punctuation / markup only):
      - text after the marker: the LAST candidate after the marker (D2a); if the text after the
        marker has no candidate -> no answer (D2b)
      - nothing after the marker: the LAST candidate before the marker (D3)
  * marker line with only non-candidate text ("No information available.") -> no answer
  * no marker -> the LAST candidate in the text (D1)
Choice: on the marker line any-case letters (and a digit 1-4) count, elsewhere only capital
A-D. Span: the marker line (or the line after a label), else the first non-blank line after,
else the last non-blank line before. Integer candidates always exclude record IDs, ISO dates
and product codes ("W-960"). Modes: marker | after_label | after_marker | before_marker |
fallback | none; `format_ok` = the answer was on the marker line, as instructed.
`extract_strict` is the previous parser (v1), kept for the strict sensitivity analysis.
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


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", str(text)).translate(_DIGITS)
    return _CN_RUN.sub(lambda m: str(v) if (v := cn_to_int(m.group())) is not None else m.group(), text)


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


PARSER_VERSION = "v2.2"
_PRODUCT = re.compile(r"(?<![A-Za-z0-9])[A-Z]-\d{3}(?!\d)")


def _blank(s: str) -> bool:
    """Whitespace, punctuation or markup only (no letter or digit in any script)."""
    return not any(ch.isalnum() for ch in s)


def _candidates(seg: str, answer_type: str, on_marker_line: bool) -> list[str]:
    if answer_type == "choice":
        letters = (_LETTER if on_marker_line else _LETTER_UPPER).findall(seg)
        if letters:
            return [x.upper() for x in letters]
        return ["ABCD"[int(d) - 1] for d in re.findall(r"(?<!\d)([1-4])(?!\d)", seg)] if on_marker_line else []
    if answer_type == "id":
        return [f"R-{x}" for x in _ID.findall(seg)]
    seg = _PRODUCT.sub(" ", _DATE.sub(" ", _ID.sub(" ", seg)))
    return [str(v) for v in (_to_int(m.group()) for m in _NUM.finditer(seg)) if v is not None]


def _first_nonblank(lines) -> str | None:
    return next((ln for ln in lines if not _blank(ln)), None)


def _is_label(line: str) -> bool:
    return line.rstrip().rstrip("*_ ").endswith(":")


def _on_line(line: str, answer_type: str) -> str | None:
    """First candidate on a marker line; after the last '=' if the line has one."""
    if "=" in line:
        c = _candidates(line.rsplit("=", 1)[1], answer_type, on_marker_line=True)
        if c:
            return c[0]
    c = _candidates(line, answer_type, on_marker_line=True)
    return c[0] if c else None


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
    """Parser v2.2 (see module docstring). Return (parsed answer or None, mode)."""
    if answer_type == "span":
        return _extract_span_v2(text)
    norm = normalize(text or "")
    if "####" not in norm:                                   # D1: last candidate (product codes excluded)
        c = _candidates(norm, answer_type, on_marker_line=False)
        return (c[-1], "fallback") if c else (None, "none")
    before, after = norm.rsplit("####", 1)
    line, _, rest = after.partition("\n")
    if not _blank(line):
        got = _on_line(line, answer_type)
        if got is not None:
            return got, "marker"
        if _is_label(line):                                  # D4: label line -> next non-blank line
            nxt = _first_nonblank(rest.splitlines())
            got = _on_line(nxt, answer_type) if nxt else None
            return (got, "after_label") if got is not None else (None, "none")
        return None, "none"
    if not _blank(rest):                                     # D2a: LAST candidate after; D2b: none -> no answer
        c = _candidates(rest, answer_type, on_marker_line=False)
        return (c[-1], "after_marker") if c else (None, "none")
    c = _candidates(before, answer_type, on_marker_line=False)   # D3: LAST candidate before the marker
    return (c[-1], "before_marker") if c else (None, "none")


def _correct(item: dict, parsed: str | None) -> bool:
    if parsed is None:
        return False
    if item["answer_type"] == "span":
        return span_match(parsed, item["answer"], item.get("language"))
    return parsed == item["answer"]


def grade(item: dict, response: str) -> dict:
    """Everything recorded per response: v2 outcome (primary), format_ok, strict (v1) outcome."""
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
    """Parser v2 outcome: (correct, parsed answer, parse mode)."""
    parsed, mode = extract(response, item["answer_type"])
    return _correct(item, parsed), parsed, mode
