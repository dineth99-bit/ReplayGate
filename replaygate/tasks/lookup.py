"""Lookup over versioned records (extractive QA with temporal reasoning).

A case is a small set of price records for several products, each with several versions
and effective dates, shuffled. The question asks which price (or which record ID) was in
effect for one product on a given date. Answers are language-neutral (integer or "R-1234")
and dates stay in ISO form in every language, so the oracle never depends on rendering.
The same shuffled record order is used in every language (parallel items).
"""
from __future__ import annotations

import datetime as dt

import numpy as np

INVARIANTS = ["price_on_date", "record_on_date"]
N_PARAPHRASES = 2

RECORD = {
    "en": "Record {rid}: from {date}, the price of product {code} is {price}.",
    "es": "Registro {rid}: a partir del {date}, el precio del producto {code} es {price}.",
    "zh": "记录{rid}：自{date}起，产品{code}的价格为{price}。",
    "hi": "अभिलेख {rid}: {date} से उत्पाद {code} की कीमत {price} है।",
    "sw": "Kumbukumbu {rid}: kuanzia {date}, bei ya bidhaa {code} ni {price}.",
}

Q = {
    "price_on_date": {
        "en": ["What was the price of product {code} on {qdate}?", "On {qdate}, how much did product {code} cost?"],
        "es": ["¿Cuál era el precio del producto {code} el {qdate}?", "El {qdate}, ¿cuánto costaba el producto {code}?"],
        "zh": ["{qdate}时产品{code}的价格是多少？", "在{qdate}，产品{code}的售价是多少？"],
        "hi": ["{qdate} को उत्पाद {code} की कीमत क्या थी?", "{qdate} को उत्पाद {code} कितने का था?"],
        "sw": ["Bei ya bidhaa {code} ilikuwa ngapi tarehe {qdate}?", "Tarehe {qdate}, bidhaa {code} iligharimu kiasi gani?"],
    },
    "record_on_date": {
        "en": ["Which record was in effect for product {code} on {qdate}? Give the record ID.",
               "Give the ID of the record that set the price of product {code} on {qdate}."],
        "es": ["¿Qué registro estaba vigente para el producto {code} el {qdate}? Indica el ID del registro.",
               "Indica el ID del registro que fijaba el precio del producto {code} el {qdate}."],
        "zh": ["{qdate}时，产品{code}适用的是哪条记录？请给出记录编号。",
               "请给出在{qdate}决定产品{code}价格的记录编号。"],
        "hi": ["{qdate} को उत्पाद {code} के लिए कौन-सा अभिलेख लागू था? अभिलेख की आईडी बताइए।",
               "{qdate} को उत्पाद {code} की कीमत तय करने वाले अभिलेख की आईडी बताइए।"],
        "sw": ["Ni kumbukumbu ipi ilikuwa inatumika kwa bidhaa {code} tarehe {qdate}? Toa kitambulisho cha kumbukumbu.",
               "Toa kitambulisho cha kumbukumbu iliyoweka bei ya bidhaa {code} tarehe {qdate}."],
    },
}

_START = dt.date(2023, 1, 1)
_SPAN_DAYS = 3 * 365


def sample_case(rng: np.random.Generator, case_id: str, invariant: str, difficulty: str = "standard") -> dict:
    n_products = {"easy": 2, "standard": 3, "hard": 5}[difficulty]
    max_versions = {"easy": 2, "standard": 3, "hard": 4}[difficulty]
    letters = rng.choice(list("ABCDEFGHJKLMNPRSTUVWXYZ"), size=n_products, replace=False)
    codes = [f"{l}-{int(rng.integers(100, 1000))}" for l in letters]
    used_rids: set[str] = set()
    records = []
    for code in codes:
        nv = int(rng.integers(2, max_versions + 1))
        while True:  # versions at least 3 days apart, so a query date strictly inside is unambiguous
            days = np.sort(rng.choice(_SPAN_DAYS, size=nv, replace=False))
            if nv == 1 or np.diff(days).min() >= 3:
                break
        for d in days:
            while True:
                rid = f"R-{int(rng.integers(1000, 10000))}"
                if rid not in used_rids:
                    used_rids.add(rid)
                    break
            records.append({"rid": rid, "code": code, "start": int(d), "price": int(rng.integers(10, 1000))})
    order = rng.permutation(len(records)).tolist()

    target = codes[int(rng.integers(len(codes)))]
    versions = sorted([r for r in records if r["code"] == target], key=lambda r: r["start"])
    vi = int(rng.integers(len(versions)))
    lo = versions[vi]["start"] + 1
    hi = versions[vi + 1]["start"] - 1 if vi + 1 < len(versions) else _SPAN_DAYS + 120
    qday = int(rng.integers(lo, max(lo + 1, hi + 1)))
    answer = str(versions[vi]["price"]) if invariant == "price_on_date" else versions[vi]["rid"]
    return {"case_id": case_id, "task": "lookup", "invariant": f"lookup:{invariant}",
            "values": {"records": records, "order": order, "target": target, "qday": qday},
            "answer": answer, "answer_type": "int" if invariant == "price_on_date" else "id"}


def _iso(day: int) -> str:
    return (_START + dt.timedelta(days=int(day))).isoformat()


def render(case: dict, language: str, paraphrase: int) -> dict:
    v = case["values"]
    recs = [v["records"][i] for i in v["order"]]
    lines = [RECORD[language].format(rid=r["rid"], date=_iso(r["start"]), code=r["code"], price=r["price"]) for r in recs]
    inv = case["invariant"].split(":", 1)[1]
    question = Q[inv][language][paraphrase].format(code=v["target"], qdate=_iso(v["qday"]))
    return {"question": question, "context_lines": lines}
