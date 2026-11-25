"""Arithmetic word problems (MGSM-like) generated from structured cases.

Code computes the answer; language only renders the case. The answer is an integer, so
the oracle is identical in every language. Each case has an `invariant` (the reasoning
structure); Incident2Invariant-style families are other cases with the same invariant.
"""
from __future__ import annotations

import numpy as np

from .languages import NAMES, OBJECTS

INVARIANTS = ["buy_total", "remaining", "rate_time", "share_equal", "percent_off", "change"]

RANGES = {
    "easy":     {"a": (2, 9),  "b": (2, 12), "rem_a": (10, 30), "c": (1, 9),  "s": (10, 40), "t": (2, 6),  "q": (2, 10)},
    "standard": {"a": (2, 15), "b": (2, 30), "rem_a": (10, 60), "c": (1, 20), "s": (10, 80), "t": (2, 9),  "q": (2, 15)},
    "hard":     {"a": (3, 25), "b": (5, 99), "rem_a": (40, 200), "c": (5, 60), "s": (25, 95), "t": (3, 12), "q": (6, 40)},
}

T = {  # TEMPLATES[invariant][language] = [paraphrase 0, paraphrase 1]
    "buy_total": {
        "en": ["{name} buys {a} {pl}. Each {sg} costs {b} dollars. How many dollars does {name} spend in total?",
               "At the market, {name} bought {a} {pl} for {b} dollars each. What was the total cost in dollars?"],
        "es": ["{name} compra {a} {pl}. Cada {sg} cuesta {b} dólares. ¿Cuántos dólares gasta {name} en total?",
               "En el mercado, {name} compró {a} {pl}; el precio de cada {sg} era de {b} dólares. ¿Cuál fue el costo total en dólares?"],
        "zh": ["{name}买了{a}{clf}{obj}，每{clf}{obj}{b}元。{name}一共花了多少元？",
               "在市场上，{name}以每{clf}{b}元的价格买了{a}{clf}{obj}。总共花了多少元？"],
        "hi": ["{name} ने {a} {pl} खरीदे। हर एक {sg_obl} की कीमत {b} रुपये है। {name} ने कुल कितने रुपये खर्च किए?",
               "बाज़ार में {name} ने {a} {pl} खरीदे, और हर {sg} {b} रुपये का था। कुल लागत कितने रुपये थी?"],
        "sw": ["{name} alinunua {pl} {a}. Bei ya kila {sg} ni shilingi {b}. {name} alitumia shilingi ngapi kwa jumla?",
               "Sokoni, {name} alinunua {pl} {a} kwa bei ya shilingi {b} kwa kila {sg}. Gharama yote ilikuwa shilingi ngapi?"],
    },
    "remaining": {
        "en": ["{name} has {a} {pl}. {name} gives {b} of them to a friend and then buys {c} more. How many {pl} does {name} have now?",
               "There were {a} {pl} in {name}'s bag. After giving away {b} and buying {c} more, how many {pl} are in the bag?"],
        "es": ["{name} tiene {a} {pl}. Le da {b} a un amigo y después compra {c} más. ¿{cuantos} {pl} tiene {name} ahora?",
               "En la bolsa de {name} había {a} {pl}. Después de regalar {b} y comprar {c} más, ¿{cuantos_lc} {pl} hay en la bolsa?"],
        "zh": ["{name}有{a}{clf}{obj}。{name}送给朋友{b}{clf}，然后又买了{c}{clf}。{name}现在有多少{clf}{obj}？",
               "{name}的袋子里有{a}{clf}{obj}。送出{b}{clf}后又买了{c}{clf}，袋子里现在有多少{clf}{obj}？"],
        "hi": ["{name} के पास {a} {pl} हैं। {name} ने {b} {pl} एक दोस्त को दे दिए और फिर {c} और खरीदे। अब {name} के पास कितने {pl} हैं?",
               "{name} के थैले में {a} {pl} थे। {b} देने और {c} और खरीदने के बाद थैले में कितने {pl} हैं?"],
        "sw": ["{name} ana {pl} {a}. Anampa rafiki yake {pl} {b} kisha ananunua {pl} {c} zaidi. Sasa {name} ana {pl} {ngapi}?",
               "Kwenye mfuko wa {name} kulikuwa na {pl} {a}. Baada ya kutoa {b} na kununua {c} zaidi, kuna {pl} {ngapi} mfukoni?"],
    },
    "rate_time": {
        "en": ["A train travels {s} kilometers every hour. How many kilometers does it travel in {t} hours?",
               "{name} cycles at a steady {s} kilometers per hour for {t} hours. What distance, in kilometers, does {name} cover?"],
        "es": ["Un tren recorre {s} kilómetros cada hora. ¿Cuántos kilómetros recorre en {t} horas?",
               "{name} va en bicicleta a una velocidad constante de {s} kilómetros por hora durante {t} horas. ¿Qué distancia, en kilómetros, recorre {name}?"],
        "zh": ["一列火车每小时行驶{s}千米。{t}小时行驶多少千米？",
               "{name}以每小时{s}千米的速度匀速骑行了{t}小时。{name}一共骑了多少千米？"],
        "hi": ["एक रेलगाड़ी हर घंटे {s} किलोमीटर चलती है। {t} घंटों में वह कितने किलोमीटर चलेगी?",
               "{name} की साइकिल {t} घंटे तक {s} किलोमीटर प्रति घंटे की स्थिर गति से चलती है। साइकिल ने कुल कितने किलोमीटर की दूरी तय की?"],
        "sw": ["Treni husafiri kilomita {s} kila saa. Itasafiri kilomita ngapi kwa saa {t}?",
               "{name} anaendesha baiskeli kwa kasi ya kilomita {s} kwa saa kwa muda wa saa {t}. {name} anasafiri umbali wa kilomita ngapi?"],
    },
    "share_equal": {
        "en": ["{name} shares {a} {pl} equally among {k} friends. How many {pl} does each friend get?",
               "{a} {pl} are divided equally into {k} boxes. How many {pl} go into each box?"],
        "es": ["{name} reparte {a} {pl} en partes iguales entre {k} amigos. ¿{cuantos} {pl} recibe cada amigo?",
               "Se reparten {a} {pl} por igual en {k} cajas. ¿{cuantos} {pl} van en cada caja?"],
        "zh": ["{name}把{a}{clf}{obj}平均分给{k}个朋友。每个朋友分到多少{clf}{obj}？",
               "把{a}{clf}{obj}平均放进{k}个盒子里。每个盒子里放多少{clf}{obj}？"],
        "hi": ["{a} {pl_obl} को {k} दोस्तों में बराबर बाँटा गया। हर दोस्त को कितने {pl} मिले?",
               "{a} {pl_obl} को {k} डिब्बों में बराबर रखा गया। हर डिब्बे में कितने {pl} हैं?"],
        "sw": ["{name} anagawa {pl} {a} kwa usawa kati ya marafiki {k}. Kila rafiki anapata {pl} {ngapi}?",
               "Mtu anagawa {pl} {a} sawa katika masanduku {k}. Kila sanduku linapata {pl} {ngapi}?"],
    },
    "percent_off": {
        "en": ["A jacket costs {p} dollars. It is on sale for {d}% off. What is the sale price in dollars?",
               "{name} buys a lamp that normally costs {p} dollars, with a {d}% discount. How many dollars does {name} pay?"],
        "es": ["Una chaqueta cuesta {p} dólares. Tiene un descuento del {d}%. ¿Cuál es el precio rebajado en dólares?",
               "{name} compra una lámpara que normalmente cuesta {p} dólares, con un descuento del {d}%. ¿Cuántos dólares paga {name}?"],
        "zh": ["一件夹克原价{p}元，现在降价{d}%出售。打折后的价格是多少元？",
               "{name}买了一盏原价{p}元的台灯，享受{d}%的优惠。{name}付了多少元？"],
        "hi": ["एक जैकेट की कीमत {p} रुपये है। उस पर {d}% की छूट है। छूट के बाद कीमत कितने रुपये है?",
               "एक लैंप की सामान्य कीमत {p} रुपये है। {name} को उस पर {d}% की छूट मिलती है। {name} को कितने रुपये चुकाने होंगे?"],
        "sw": ["Koti linauzwa kwa shilingi {p}. Kuna punguzo la {d}%. Bei baada ya punguzo ni shilingi ngapi?",
               "{name} ananunua taa ambayo kwa kawaida inagharimu shilingi {p}, kwa punguzo la {d}%. {name} analipa shilingi ngapi?"],
    },
    "change": {
        "en": ["{name} buys {a} {pl} at {b} dollars each and pays with a {x}-dollar bill. How much change, in dollars, does {name} get?",
               "Each {sg} costs {b} dollars. {name} buys {a} of them and hands over {x} dollars. How many dollars should {name} get back?"],
        "es": ["{name} compra {a} {pl}; cada {sg} cuesta {b} dólares. Paga con un billete de {x} dólares. ¿Cuántos dólares de cambio recibe {name}?",
               "Cada {sg} cuesta {b} dólares. {name} compra {a} y entrega {x} dólares. ¿Cuántos dólares le deben devolver a {name}?"],
        "zh": ["{name}买了{a}{clf}{obj}，每{clf}{b}元，付了一张{x}元的纸币。应该找回多少元？",
               "每{clf}{obj}{b}元。{name}买了{a}{clf}，给了{x}元。应找给{name}多少元？"],
        "hi": ["{name} ने {a} {pl} खरीदे, हर {sg} {b} रुपये का था, और {x} रुपये का नोट दिया। {name} को कितने रुपये वापस मिलने चाहिए?",
               "हर {sg_obl} की कीमत {b} रुपये है। {name} ने {a} {pl} खरीदे और {x} रुपये दिए। {name} को कितने रुपये वापस मिलेंगे?"],
        "sw": ["{name} alinunua {pl} {a} kwa shilingi {b} kwa kila {sg} na akalipa kwa noti ya shilingi {x}. {name} atarudishiwa shilingi ngapi?",
               "Bei ya kila {sg} ni shilingi {b}. {name} alinunua {pl} {a} na akatoa shilingi {x}. {name} anapaswa kurudishiwa shilingi ngapi?"],
    },
}
N_PARAPHRASES = 2


def _ri(rng, lo_hi):
    return int(rng.integers(lo_hi[0], lo_hi[1] + 1))


def sample_case(rng: np.random.Generator, case_id: str, invariant: str, difficulty: str = "standard") -> dict:
    r = RANGES[difficulty]
    v: dict = {}
    if invariant == "buy_total":
        v["a"], v["b"] = _ri(rng, r["a"]), _ri(rng, r["b"])
        ans = v["a"] * v["b"]
    elif invariant == "remaining":
        v["a"] = _ri(rng, r["rem_a"])
        v["b"] = int(rng.integers(1, v["a"]))
        v["c"] = _ri(rng, r["c"])
        ans = v["a"] - v["b"] + v["c"]
    elif invariant == "rate_time":
        v["s"] = 5 * _ri(rng, (r["s"][0] // 5, r["s"][1] // 5))
        v["t"] = _ri(rng, r["t"])
        ans = v["s"] * v["t"]
    elif invariant == "share_equal":
        v["k"], q = _ri(rng, (2, 9)), _ri(rng, r["q"])
        v["a"] = v["k"] * q
        ans = q
    elif invariant == "percent_off":
        v["p"] = 20 * _ri(rng, (1, 20 if difficulty != "hard" else 50))
        v["d"] = int(rng.choice([10, 20, 25, 50]))
        ans = v["p"] * (100 - v["d"]) // 100
    elif invariant == "change":
        v["a"], v["b"] = _ri(rng, r["a"]), _ri(rng, r["b"])
        bills = [x for x in (50, 100, 200, 500, 1000, 2000, 5000) if x > v["a"] * v["b"]]
        v["x"] = int(bills[0] if rng.random() < 0.6 or len(bills) == 1 else bills[1])
        ans = v["x"] - v["a"] * v["b"]
    else:
        raise ValueError(invariant)
    return {"case_id": case_id, "task": "arithmetic", "invariant": f"arithmetic:{invariant}",
            "values": v, "answer": str(ans), "answer_type": "int",
            "name_idx": int(rng.integers(0, 6)), "obj_idx": int(rng.integers(0, 4))}


def render(case: dict, language: str, paraphrase: int) -> dict:
    inv = case["invariant"].split(":", 1)[1]
    fields = dict(case["values"])
    fields["name"] = NAMES[language][case["name_idx"] % len(NAMES[language])]
    fields.update(OBJECTS[language][case["obj_idx"] % len(OBJECTS[language])])
    question = T[inv][language][paraphrase].format(**fields)
    return {"question": question, "context_lines": []}
