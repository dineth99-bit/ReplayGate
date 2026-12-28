"""Second audit of the grading program: blinded, and over the complete outcome bank. It covers parser v2.2, the grader of
benchmark 1.x; grading_audit_v3.py covers the present one.

The grading program reads the final answer of a response and compares it with the key. In this audit, language-model
judges read a stratified sample of responses and report the final answer that each response commits to. They see the
question and the response, and nothing else: no key, no model name, no reading or grade of the program. The protocol
(data/grading_audit/v2/PROTOCOL.md) was fixed before any judge saw a packet.

  sample    draws the sample from the raw response databases, checks that the released grader reproduces every stored
            grade, and writes sample.csv, population.csv, packets/ and FROZEN.sha256
  analyze   scores all judgments under judgments/<judge>/ and writes results.csv, summary.csv and disagreements.csv

The sample step needs the raw responses and the code of release 1.0.0.

Usage: python experiments/benchmark/grading_audit.py sample --raw data/raw
       python experiments/benchmark/grading_audit.py analyze
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sqlite3
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate import answers

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data/grading_audit/v2"
BANKS = {"ours": "ours", "belebele": "belebele", "mgsm": "mgsm", "global_mmlu": "gmmlu", "xquad": "xquad"}   # database -> item file
N, BASE, LONG, SEED, PACKETS = 1000, 5, 150, 2027, 8
LAYERS = ("pass", "fail", "sensitive", "long-unmarked")
EXPECTS = {"choice": "choice", "int": "integer", "id": "record id", "span": "span"}
LANGUAGE = {"en": "English", "es": "Spanish", "zh": "Chinese", "hi": "Hindi", "sw": "Swahili"}
KEY = ["dataset", "config", "item_id", "temp", "run"]


def layer(fail: int, strict_fail: int, mode: str, response: str) -> str:
    """Where a response belongs. The two layers in which a reading is most likely to be wrong come first."""
    if fail != strict_fail:
        return "sensitive"                       # the grade depends on which of the two parsers reads the response
    if mode in ("fallback", "none") and len(response or "") >= LONG:
        return "long-unmarked"                   # a long response without the answer marker
    return "fail" if fail else "pass"


def items_of(name: str) -> dict:
    return {d["item_id"]: d for d in map(json.loads, open(ROOT / "data/items" / f"{BANKS[name]}.jsonl", encoding="utf-8"))}


def scan(job: tuple[str, str]) -> tuple[str, list, int]:
    """All responses of one bank with their layer, and the number of stored grades that the grader does not reproduce."""
    name, raw = job
    items = items_of(name)
    con = sqlite3.connect(f"file:{raw}/bank_{name}.sqlite?mode=ro", uri=True)
    rows, bad = [], 0
    for cfg, iid, temp, run, resp, parsed, mode, fail, sfail in con.execute(
            "SELECT config, item_id, temp, run, response, parsed, parse_mode, fail, strict_fail FROM runs ORDER BY config, item_id, temp, run"):
        it = items[iid]
        g = answers.grade(it, resp)
        bad += int(g["parsed"] != parsed or g["parse_mode"] != mode or g["fail"] != fail or g["strict_fail"] != sfail)
        rows.append((name, it["language"], layer(fail, sfail, mode, resp), cfg, iid, temp, run))
    return name, rows, bad


def allocate(sizes: pd.Series) -> pd.Series:
    """BASE responses per stratum (or all of them), the rest of N in proportion to what is left, by largest remainders."""
    n = np.minimum(sizes, BASE)
    room, rest = sizes - n, N - int(n.sum())
    share = rest * room / room.sum()
    add = np.floor(share).astype(int)
    order = (share - add).sort_values(ascending=False, kind="stable").index
    add[order[: rest - int(add.sum())]] += 1
    return n + add


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sample(raw: str) -> None:
    with ProcessPoolExecutor(len(BANKS)) as ex:
        scans = list(ex.map(scan, [(b, raw) for b in BANKS]))
    df = pd.DataFrame([r for _, rows, _ in scans for r in rows], columns=["dataset", "language", "layer", "config", "item_id", "temp", "run"])
    df["stratum"] = df["dataset"] + ":" + df["language"] + ":" + df["layer"]
    sizes = df.groupby("stratum", sort=True).size()
    n = allocate(sizes)
    rng = np.random.default_rng(SEED)
    picks = []
    for h, g in df.groupby("stratum", sort=True):
        picks.append(g.iloc[np.sort(rng.choice(len(g), size=int(n[h]), replace=False))])
    s = pd.concat(picks, ignore_index=True)
    s = s.iloc[rng.permutation(len(s))].reset_index(drop=True)                    # packet order says nothing about the stratum
    s.insert(0, "id", [f"A{k + 1:04d}" for k in range(len(s))])
    s["N_stratum"], s["n_stratum"] = s["stratum"].map(sizes).to_numpy(), s["stratum"].map(n).to_numpy()

    records, extra = [], []
    for name in BANKS:
        items = items_of(name)
        con = sqlite3.connect(f"file:{raw}/bank_{name}.sqlite?mode=ro", uri=True)
        for r in s[s["dataset"] == name].itertuples():
            resp, parsed, mode, fail, sfail = con.execute(
                "SELECT response, parsed, parse_mode, fail, strict_fail FROM runs WHERE config=? AND item_id=? AND temp=? AND run=?",
                (r.config, r.item_id, r.temp, r.run)).fetchone()
            it = items[r.item_id]
            extra.append({"id": r.id, "answer_type": it["answer_type"], "gold": it["answer"], "parsed": parsed, "parse_mode": mode,
                          "fail": fail, "strict_fail": sfail})
            rec = {"id": r.id, "language": LANGUAGE[it["language"]], "expects": EXPECTS[it["answer_type"]], "question": it["question"]}
            if it["answer_type"] == "choice":
                rec["options"] = [f"{c}. {o}" for c, o in zip("ABCD", it["options"])]
            records.append(rec | {"response": resp or ""})
    s = s.merge(pd.DataFrame(extra), on="id")
    records.sort(key=lambda r: r["id"])

    (OUT / "packets").mkdir(parents=True, exist_ok=True)
    s.to_csv(OUT / "sample.csv", index=False)
    pop = pd.DataFrame({"N": sizes, "n": n}).reset_index()
    pop[["dataset", "language", "layer"]] = pop["stratum"].str.split(":", expand=True)
    pop.to_csv(OUT / "population.csv", index=False)
    size = math.ceil(len(records) / PACKETS)
    for k in range(PACKETS):
        part = records[k * size:(k + 1) * size]
        (OUT / "packets" / f"packet_{k + 1:02d}.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in part), encoding="utf-8")
        sheet = pd.DataFrame(part)
        sheet["options"] = sheet["options"].map(lambda o: "\n".join(o) if isinstance(o, list) else "") if "options" in sheet else ""
        sheet.assign(answer="", note="")[["id", "language", "expects", "question", "options", "response", "answer", "note"]].to_csv(
            OUT / "packets" / f"packet_{k + 1:02d}.csv", index=False)
    info = {"responses": int(len(df)), "sampled": int(len(s)), "strata": int(len(sizes)), "seed": SEED, "base_per_stratum": BASE,
            "long_unmarked_from_characters": LONG, "stored_grades_not_reproduced": int(sum(b for _, _, b in scans)),
            "responses_by_bank": {name: len(rows) for name, rows, _ in scans},
            "responses_by_layer": {k: int(v) for k, v in df["layer"].value_counts().items()}}
    (OUT / "population.json").write_text(json.dumps(info, indent=1) + "\n")
    files = [OUT / f for f in ("PROTOCOL.md", "PROMPT.md", "sample.csv", "population.csv", "population.json")] + sorted((OUT / "packets").iterdir())
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (OUT / "FROZEN.sha256").write_text(f"# frozen {stamp}, before any judge saw a packet\n" + "".join(
        f"{sha(f)}  {f.relative_to(OUT)}\n" for f in files if f.exists()))
    print(json.dumps(info, indent=1))
    print(pop.groupby("layer")[["N", "n"]].sum().to_string())


# ------------------------------------------------------------------------------------------------ analysis
def canon(answer, answer_type: str) -> str | None:
    """The answer of a judge in the form in which the grader compares answers. None: no final answer."""
    text = "" if answer is None or (isinstance(answer, float) and math.isnan(answer)) else str(answer).strip()
    if not text or text.upper() in ("NONE", "NULL", "NAN", "N/A"):
        return None
    if answer_type == "span":
        return text
    c = answers._candidates(answers.normalize(text), answer_type, announced=True)
    return c[0] if c else None


def same(a: str | None, b: str | None, answer_type: str, language: str) -> bool:
    """Do two readings give the same answer? Spans count as the same if one contains the other after normalisation."""
    a, b = (None if x is None or (isinstance(x, float) and math.isnan(x)) else x for x in (a, b))
    if a is None or b is None:
        return a is None and b is None
    if answer_type != "span":
        return a == b
    p, q = answers._span_norm(a), answers._span_norm(b)
    if language == "zh":
        p, q = p.replace(" ", ""), q.replace(" ", "")
    return p == q or (bool(p) and bool(q) and (p in q or q in p))


def wilson(p: float, n: float, z: float = 1.959964) -> tuple[float, float]:
    if n <= 0:
        return math.nan, math.nan
    mid, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (mid - half) / (1 + z * z / n)), min(1.0, (mid + half) / (1 + z * z / n))


def rate(x: np.ndarray, w: np.ndarray) -> dict:
    """Weighted share with a Wilson interval at Kish's effective sample size."""
    x, w = np.asarray(x, float), np.asarray(w, float)
    p, n_eff = float((w * x).sum() / w.sum()), float(w.sum() ** 2 / (w ** 2).sum())
    lo, hi = wilson(p, n_eff)
    return {"estimate": p, "lo": lo, "hi": hi, "n": int(len(x)), "events": int(x.sum()), "n_eff": n_eff}


def kappa(a: np.ndarray, b: np.ndarray, w: np.ndarray) -> float:
    """Cohen's kappa of two pass/fail grades, with the weights of the sample."""
    a, b, w = np.asarray(a, bool), np.asarray(b, bool), np.asarray(w, float) / np.sum(w)
    pa, pb = float(w[a].sum()), float(w[b].sum())
    po, pe = float(w[a == b].sum()), pa * pb + (1 - pa) * (1 - pb)
    return math.nan if pe == 1 else (po - pe) / (1 - pe)


def read_judgments(folder: Path) -> pd.DataFrame:
    parts = []
    for f in sorted(folder.iterdir()):
        if f.suffix == ".jsonl":
            parts.append(pd.DataFrame([json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]))
        elif f.suffix == ".csv":
            parts.append(pd.read_csv(f, dtype=str, keep_default_na=False))
        elif f.suffix == ".xlsx":
            parts.append(pd.read_excel(f, dtype=str, keep_default_na=False))
    j = pd.concat(parts, ignore_index=True)
    j["note"] = j["note"] if "note" in j else ""
    return j[["id", "answer", "note"]].astype({"id": str})


def analyze(only: str | None = None) -> pd.DataFrame:
    """Scores all judgments. only: the part of the sample from which the rates for the bank are estimated (third audit)."""
    s = pd.read_csv(OUT / "sample.csv", dtype={"gold": str, "parsed": str, "parsed_v22": str}, keep_default_na=False, na_values=[""])
    s["weight"] = s["N_stratum"] / s["n_stratum"]
    judges = sorted(d.name for d in (OUT / "judgments").iterdir() if d.is_dir())
    kind, lang = s["answer_type"].tolist(), s["language"].tolist()
    parsed = [None if pd.isna(p) else p for p in s["parsed"]]       # readings stay in lists: a table would turn None into NaN
    items = [{"answer_type": r.answer_type, "answer": r.gold, "language": r.language} for r in s.itertuples()]
    read = {}
    for j in judges:
        got = read_judgments(OUT / "judgments" / j)
        assert sorted(got["id"]) == sorted(s["id"]), f"{j}: the judgments do not cover every response exactly once"
        got = got.set_index("id").reindex(s["id"])
        s[f"{j}_raw"], s[f"{j}_note"] = got["answer"].to_numpy(), got["note"].fillna("").to_numpy()
        read[j] = [canon(a, t) for a, t in zip(s[f"{j}_raw"], kind)]
        s[j] = ["" if v is None else v for v in read[j]]            # empty: no final answer
        s[f"{j}_none"] = [v is None for v in read[j]]
        s[f"{j}_misread"] = [not same(p, v, t, l) for p, v, t, l in zip(parsed, read[j], kind, lang)]
        s[f"{j}_pass"] = [bool(v is not None and answers._correct(i, v)) for i, v in zip(items, read[j])]
        s[f"{j}_grade_change"] = s[f"{j}_pass"] != (s["fail"] == 0)
    if len(judges) > 1:                                             # all judges give the same answer
        s["judges_agree"] = [all(same(read[a][k], read[b][k], kind[k], lang[k]) for a, b in itertools.combinations(judges, 2))
                             for k in range(len(s))]
        s["consensus_misread"] = s["judges_agree"] & s[[f"{j}_misread" for j in judges]].all(axis=1)
        s["consensus_grade_change"] = s["judges_agree"] & s[[f"{j}_grade_change" for j in judges]].all(axis=1)
        s["consensus_false_pass"] = s["consensus_grade_change"] & (s["fail"] == 0)
        s["consensus_false_fail"] = s["consensus_grade_change"] & (s["fail"] == 1)
    s.to_csv(OUT / "results.csv", index=False)

    everything = s
    s = s if only is None else s[s["part"] == only].reset_index(drop=True)
    s["family"] = [("llama3" if c.startswith("llama3") else c.split("-")[0]) for c in s["config"]]      # added after the results: see PROTOCOL.md
    scopes = [("all", "all", np.ones(len(s), bool))] + [(by, v, (s[by] == v).to_numpy()) for by in ("language", "dataset", "layer", "answer_type", "family")
                                                         for v in sorted(s[by].unique())]
    rows = []
    for by, v, m in scopes:
        x, w = s[m], s.loc[m, "weight"].to_numpy()
        for j in judges:
            for what in ("misread", "grade_change"):
                rows.append({"by": by, "level": v, "judge": j, "measure": what} | rate(x[f"{j}_{what}"], w))
            rows.append({"by": by, "level": v, "judge": j, "measure": "false_pass"} | rate(x[f"{j}_grade_change"] & (x["fail"] == 0), w))
            rows.append({"by": by, "level": v, "judge": j, "measure": "false_fail"} | rate(x[f"{j}_grade_change"] & (x["fail"] == 1), w))
            rows.append({"by": by, "level": v, "judge": j, "measure": "no_final_answer"} | rate(x[f"{j}_none"], w))
        if len(judges) > 1:
            rows.append({"by": by, "level": v, "judge": "all", "measure": "judges_agree"} | rate(x["judges_agree"], w))
            for what in ("misread", "grade_change", "false_pass", "false_fail"):
                rows.append({"by": by, "level": v, "judge": "consensus", "measure": what} | rate(x[f"consensus_{what}"], w))
            for a, b in itertools.combinations(judges, 2):
                rows.append({"by": by, "level": v, "judge": f"{a}+{b}", "measure": "grade_agreement"} | rate(x[f"{a}_pass"] == x[f"{b}_pass"], w))
                rows.append({"by": by, "level": v, "judge": f"{a}+{b}", "measure": "grade_kappa", "estimate": kappa(x[f"{a}_pass"], x[f"{b}_pass"], w),
                             "n": int(m.sum())})
        for j in judges:
            rows.append({"by": by, "level": v, "judge": f"program+{j}", "measure": "grade_kappa",
                         "estimate": kappa(x["fail"] == 0, x[f"{j}_pass"], w), "n": int(m.sum())})
    post = OUT / "posthoc_categories.csv"                        # kinds of confirmed changed grades, assigned after the results
    if post.exists() and len(judges) > 1:
        cat = pd.read_csv(post).set_index("id")["category"]
        hit = s[s["consensus_grade_change"]]
        assert sorted(cat.index) == sorted(hit["id"]), "posthoc_categories.csv does not list exactly the confirmed changed grades"
        s["posthoc_category"] = s["id"].map(cat).fillna("")
        w = s["weight"].to_numpy()
        for c in sorted(cat.unique()):
            for what in ("grade_change", "false_pass", "false_fail"):
                rows.append({"by": "posthoc_category", "level": c, "judge": "consensus", "measure": what}
                            | rate(s[f"consensus_{what}"] & (s["posthoc_category"] == c), w))
        s.to_csv(OUT / "results.csv", index=False)
    pd.DataFrame(rows).to_csv(OUT / "summary.csv", index=False, float_format="%.6g")
    flag = s[[f"{j}_misread" for j in judges]].any(axis=1) | (~s["judges_agree"] if len(judges) > 1 else False)
    keep = ["id", "dataset", "language", "layer", "answer_type", "gold", "parsed", "parse_mode", "fail"] + [c for j in judges for c in (j, f"{j}_note", f"{j}_grade_change")]
    s.loc[flag, keep].to_csv(OUT / "disagreements.csv", index=False)
    top = pd.DataFrame(rows).query("by == 'all'")
    print(top[["judge", "measure", "estimate", "lo", "hi", "events", "n"]].to_string(index=False))
    return everything


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="step", required=True)
    sub.add_parser("sample").add_argument("--raw", default=str(ROOT / "data/raw"), help="folder with the raw response databases")
    sub.add_parser("analyze")
    a = ap.parse_args()
    sample(a.raw) if a.step == "sample" else analyze()
