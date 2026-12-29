"""Third audit of the grading program: parser v3.0 on responses that played no part in its development.

The protocol (data/grading_audit/v3/PROTOCOL.md) was fixed before any judge saw a packet. The sample has two parts: "bank"
estimates error rates for the complete bank, and "harm" checks the four comparisons in which parser v3.0 changes the
measured harm most.

  sample    draws the sample from the raw response databases of release 1.0.0, whose stored readings are those of parser
            v2.2, and writes sample.csv, population.csv, population.json, cells.csv, packets/ and FROZEN.sha256
  analyze   scores the judgments of the two planned judges under judgments/<judge>/ and writes results.csv, summary.csv,
            disagreements.csv, harm.csv and parsers.csv; judges that were added later, under later_judges/<judge>/, are
            scored apart, in later_judges.csv and later_judges_harm.csv, so the planned results do not change

Usage: python experiments/benchmark/grading_audit_v3.py sample --raw data/raw
       python experiments/benchmark/grading_audit_v3.py analyze"""
from __future__ import annotations

import argparse
import json
import math
import sqlite3
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grading_audit as ga  # noqa: E402

from replaygate import answers  # noqa: E402

OUT = ga.ROOT / "data/grading_audit/v3"
SEED, PER_CELL, PACKETS, BASE = 2028, 60, 8, 5
LAYERS = {"revised": 140, "continued": 80, "long-unmarked": 100, "fail": 100, "pass": 100}
CELLS = [(ds, lang, model, bits) for ds in ("mgsm", "ours") for lang, model in (("zh", "llama31-8b"), ("sw", "qwen3-8b")) for bits in ("bf16", "q4")]


def layer(parsed: str | None, mode: str, fail: int, parsed_v22: str | None, response: str) -> str:
    if parsed != parsed_v22:
        return "revised"
    if "####" in response:
        after = response.rsplit("####", 1)[1].partition("\n")
        if mode == "marker" and len(after[2].strip()) >= 20:
            return "continued"
    elif len(response) >= ga.LONG:
        return "long-unmarked"
    return "fail" if fail else "pass"


def scan(job: tuple[str, str]) -> list:
    name, raw = job
    items, rows = ga.items_of(name), []
    con = sqlite3.connect(f"file:{raw}/bank_{name}.sqlite?mode=ro", uri=True)
    for cfg, iid, temp, run, resp, old, old_fail, version in con.execute(
            "SELECT config, item_id, temp, run, response, parsed, fail, parser_version FROM runs ORDER BY config, item_id, temp, run"):
        assert version == "v2.2", "the sample needs the raw responses of release 1.0.0"
        it = items[iid]
        g = answers.grade(it, resp)
        rows.append((name, it["language"], cfg, iid, temp, run, it["answer_type"], it["answer"], g["parsed"], g["parse_mode"], g["fail"],
                     g["strict_fail"], old, old_fail, layer(g["parsed"], g["parse_mode"], g["fail"], old, resp or "")))
    return rows


def allocate(sizes: pd.Series, total: int) -> pd.Series:
    """BASE responses per dataset (or all it has), the rest in proportion to what is left, by largest remainders."""
    n = np.minimum(sizes, BASE)
    room, rest = sizes - n, total - int(np.minimum(sizes, BASE).sum())
    share = rest * room / room.sum()
    add = np.floor(share).astype(int)
    order = (share - add).sort_values(ascending=False, kind="stable").index
    add[order[: rest - int(add.sum())]] += 1
    return n + add


def used_items() -> set:
    from replaygate.benchmark.world import DATASETS, load_world
    return {(ds, i) for ds in DATASETS for i in load_world(ds).items["item_id"]}


def sample(raw: str) -> None:
    with ProcessPoolExecutor(len(ga.BANKS)) as ex:
        rows = [r for part in ex.map(scan, [(b, raw) for b in ga.BANKS]) for r in part]
    df = pd.DataFrame(rows, columns=["dataset", "language", "config", "item_id", "temp", "run", "answer_type", "gold", "parsed", "parse_mode",
                                     "fail", "strict_fail", "parsed_v22", "fail_v22", "layer"])
    df["stratum"] = df["layer"] + ":" + df["dataset"]
    sizes = df.groupby("stratum").size()
    known = pd.concat([pd.read_csv(OUT.parent / "v2/sample.csv"), pd.read_csv(OUT / "development/sample.csv")])[ga.KEY]
    seen = pd.MultiIndex.from_frame(df[ga.KEY]).isin(pd.MultiIndex.from_frame(known))
    rng = np.random.default_rng(SEED)
    picks, n = [], {}
    for name, total in LAYERS.items():
        part = sizes[[s for s in sizes.index if s.startswith(name + ":")]]
        for h, k in allocate(part, total).items():
            free = df.index[(df["stratum"] == h) & ~seen]
            n[h] = int(k)
            picks.append(df.loc[np.sort(rng.choice(free, size=int(k), replace=False))].assign(part="bank"))
    taken, used, cells = seen.copy(), used_items(), []
    taken[df.index.get_indexer(pd.concat(picks).index)] = True
    is_used = np.array([(d, i) in used for d, i in zip(df["dataset"], df["item_id"])])
    for ds, lang, model, bits in CELLS:
        cell = (df["dataset"] == ds) & (df["language"] == lang) & (df["config"] == f"{model}-{bits}") & (df["temp"] > 0) & is_used
        picks.append(df.loc[np.sort(rng.choice(df.index[cell & ~taken], size=PER_CELL, replace=False))].assign(part="harm"))
        cells.append({"dataset": ds, "language": lang, "model": model, "bits": bits, "responses": int(cell.sum()), "fail_rate": df.loc[cell, "fail"].mean(),
                      "fail_rate_v22": df.loc[cell, "fail_v22"].mean(), "revised": (df.loc[cell, "layer"] == "revised").mean()})
    s = pd.concat(picks, ignore_index=True)
    s = s.iloc[rng.permutation(len(s))].reset_index(drop=True)
    s.insert(0, "id", [f"B{k + 1:04d}" for k in range(len(s))])
    s["N_stratum"] = np.where(s["part"] == "bank", s["stratum"].map(sizes), 1)
    s["n_stratum"] = np.where(s["part"] == "bank", s["stratum"].map(n), 1)

    records = []
    for name in ga.BANKS:
        items = ga.items_of(name)
        con = sqlite3.connect(f"file:{raw}/bank_{name}.sqlite?mode=ro", uri=True)
        for r in s[s["dataset"] == name].itertuples():
            resp = con.execute("SELECT response FROM runs WHERE config=? AND item_id=? AND temp=? AND run=?", (r.config, r.item_id, r.temp, r.run)).fetchone()[0]
            it = items[r.item_id]
            rec = {"id": r.id, "language": ga.LANGUAGE[it["language"]], "expects": ga.EXPECTS[it["answer_type"]], "question": it["question"]}
            if it["answer_type"] == "choice":
                rec["options"] = [f"{c}. {o}" for c, o in zip("ABCD", it["options"])]
            records.append(rec | {"response": resp or ""})
    records.sort(key=lambda r: r["id"])
    (OUT / "packets").mkdir(parents=True, exist_ok=True)
    s.to_csv(OUT / "sample.csv", index=False)
    pd.DataFrame({"N": sizes, "n": pd.Series(n)}).rename_axis("stratum").reset_index().to_csv(OUT / "population.csv", index=False)
    pd.DataFrame(cells).to_csv(OUT / "cells.csv", index=False, float_format="%.6g")
    size = math.ceil(len(records) / PACKETS)
    for k in range(PACKETS):
        (OUT / "packets" / f"packet_{k + 1:02d}.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records[k * size:(k + 1) * size]), encoding="utf-8")
    info = {"responses": len(df), "parser": answers.PARSER_VERSION, "sampled": len(s), "seed": SEED,
            "readings_changed": int((df["layer"] == "revised").sum()), "grades_changed": int((df["fail"] != df["fail_v22"]).sum()),
            "wrong_to_right": int((df["fail"] < df["fail_v22"]).sum()), "right_to_wrong": int((df["fail"] > df["fail_v22"]).sum()),
            "responses_by_layer": {k: int((df["layer"] == k).sum()) for k in LAYERS}}
    (OUT / "population.json").write_text(json.dumps(info, indent=1) + "\n")
    files = [OUT / f for f in ("PROTOCOL.md", "PROMPT.md", "sample.csv", "population.csv", "population.json", "cells.csv")] + sorted((OUT / "packets").iterdir())
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    (OUT / "FROZEN.sha256").write_text(f"# frozen {stamp}, before any judge saw a packet\n" + "".join(f"{ga.sha(f)}  {f.relative_to(OUT)}\n" for f in files)
                                       + f"{ga.sha(ga.ROOT / 'replaygate/answers.py')}  replaygate/answers.py\n")
    print(json.dumps(info, indent=1))
    print(pd.DataFrame(cells).round(3).to_string(index=False))


def shift_interval(gap: dict[str, pd.Series]) -> tuple[float, float, float]:
    """The correction (mean change of the grades with 4 bits minus that with 16 bits) and its interval, from the Wilson
    intervals of the four rates behind it: changes to a fail and to a pass, with 4 and with 16 bits. The distances to their
    ends are squared and added (Newcombe's method for differences). A Wilson interval has a width when no change was seen: 0 of 60
    gives 0 to 6%. The normal interval of the plan has none then, so this one was added (PROTOCOL.md, Deviations)."""
    value, down, up = 0.0, 0.0, 0.0
    for version, sign in (("q4", 1), ("bf16", -1)):
        g = gap[version]
        for k, s in ((g.clip(lower=0).sum(), sign), ((-g).clip(lower=0).sum(), -sign)):
            p, (lo, hi) = k / len(g), ga.wilson(k / len(g), len(g))
            value, down, up = value + s * p, down + (p - lo if s > 0 else hi - p) ** 2, up + (hi - p if s > 0 else p - lo) ** 2
    return value, value - math.sqrt(down), value + math.sqrt(up)


def harm(s: pd.DataFrame) -> pd.DataFrame:
    """Harm of 4-bit quantization in the four comparisons under both parsers, and as corrected by the judges, with the
    planned normal interval (lo, hi) and with the one of shift_interval (wilson_lo, wilson_hi)."""
    judges = sorted(c.removesuffix("_pass") for c in s if c.endswith("_pass") and c.startswith("judge_"))
    s = s[s["part"] == "harm"].copy()
    s["judged_fail"] = 1 - s[[f"{j}_pass" for j in judges]].astype(float).mean(axis=1)           # one half where the judges differ
    cells, rows = pd.read_csv(OUT / "cells.csv").set_index(["dataset", "language", "bits"]), []
    for (ds, lang), x in s.groupby(["dataset", "language"], sort=False):
        a, b = cells.loc[(ds, lang, "bf16")], cells.loc[(ds, lang, "q4")]
        row = {"dataset": ds, "language": lang, "model": a["model"], "n": len(x)}
        for name, col in (("v3", "fail"), ("v22", "fail_v22")):
            gap = {k: (x["judged_fail"] - x[col])[x["config"].str.endswith(k)] for k in ("bf16", "q4")}
            measured = b["fail_rate" + ("_v22" if name == "v22" else "")] - a["fail_rate" + ("_v22" if name == "v22" else "")]
            shift = gap["q4"].mean() - gap["bf16"].mean()
            half = 1.959964 * math.sqrt(sum(g.var(ddof=1) / len(g) for g in gap.values()))
            _, lo, hi = shift_interval(gap)
            row |= {f"harm_{name}": measured, f"judged_from_{name}": measured + shift, f"judged_from_{name}_lo": measured + shift - half,
                    f"judged_from_{name}_hi": measured + shift + half, f"grade_changes_{name}": int(sum((g != 0).sum() for g in gap.values())),
                    f"judged_from_{name}_wilson_lo": measured + lo, f"judged_from_{name}_wilson_hi": measured + hi}
        rows.append(row)
    return pd.DataFrame(rows)


def parsers(s: pd.DataFrame) -> pd.DataFrame:
    """Share of the grades that both judges would change, under parsers v2.2 and v3.0, on the same responses of the part
    "bank". This comparison was added after the results were known (PROTOCOL.md, Deviations)."""
    s = s[s["part"] == "bank"]
    judges, rows = [c for c in s if c.endswith("_pass") and c.startswith("judge_")], []
    agree = s[judges].nunique(axis=1) == 1
    for layer in ("all", *LAYERS):
        m = np.ones(len(s), bool) if layer == "all" else (s["layer"] == layer).to_numpy()
        for name, fail in (("v2.2", "fail_v22"), ("v3.0", "fail")):
            wrong = agree & (s[judges[0]] == (s[fail] == 1))
            rows.append({"layer": layer, "parser": name} | ga.rate(wrong[m], s.loc[m, "weight"]))
    return pd.DataFrame(rows)


def later_judges(s: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Every judge that was added after the two planned ones: alone, against each planned judge, and together with both.
    "confirmed": all three give the same final answer, and it changes the grade."""
    planned, rows, harms = sorted(d.name for d in (OUT / "judgments").iterdir() if d.is_dir()), [], []
    kind, lang = s["answer_type"].tolist(), s["language"].tolist()
    parsed = [None if pd.isna(p) else p for p in s["parsed"]]
    read = {j: [v or None for v in s[j]] for j in planned}
    bank, w = (s["part"] == "bank").to_numpy(), s.loc[s["part"] == "bank", "weight"]
    for d in sorted(d for d in (OUT / "later_judges").iterdir() if d.is_dir()):
        name, got = d.name, ga.read_judgments(d)
        assert name.startswith("judge_") and name not in planned and sorted(got["id"]) == sorted(s["id"]), f"{d}: name or responses are wrong"
        mine = [ga.canon(a, t) for a, t in zip(got.set_index("id").reindex(s["id"])["answer"], kind)]
        same = lambda other: np.array([ga.same(a, b, t, l) for a, b, t, l in zip(other, mine, kind, lang)])  # noqa: E731
        right = np.array([bool(v is not None and answers._correct({"answer_type": t, "answer": g, "language": l}, v))
                          for v, t, g, l in zip(mine, kind, s["gold"], lang)])
        fail = (s["fail"] == 1).to_numpy()
        change, everyone = right == fail, s["judges_agree"].to_numpy(bool) & np.all([same(read[j]) for j in planned], axis=0)
        confirmed = everyone & change & s["consensus_grade_change"].to_numpy(bool)
        for judge, what, x in ((name, "misread", ~same(parsed)), (name, "grade_change", change), (name, "false_pass", change & ~fail),
                               (name, "false_fail", change & fail), (name, "no_final_answer", np.array([v is None for v in mine])),
                               *((f"{j}+{name}", "grade_agreement", right == s[f"{j}_pass"].to_numpy(bool)) for j in planned),
                               ("+".join((*planned, name)), "judges_agree", everyone), ("+".join((*planned, name)), "confirmed_grade_change", confirmed)):
            rows.append({"judge": judge, "measure": what} | ga.rate(x[bank], w))
        harms.append(harm(s.drop(columns=[f"{j}_pass" for j in planned]).assign(**{f"{name}_pass": right})).assign(judge=name))
    return pd.DataFrame(rows), pd.concat(harms, ignore_index=True)


def analyze() -> None:
    ga.OUT = OUT
    s = ga.analyze(only="bank")
    C = parsers(s)
    C.to_csv(OUT / "parsers.csv", index=False, float_format="%.6g")
    print(C.round(4).to_string(index=False))
    H = harm(s)
    H.to_csv(OUT / "harm.csv", index=False, float_format="%.6g")
    print(H.round(3).T.to_string())
    if (OUT / "later_judges").exists():
        for x, f in zip(later_judges(s), ("later_judges.csv", "later_judges_harm.csv")):
            x.to_csv(OUT / f, index=False, float_format="%.6g")
            print(x.round(4).to_string(index=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="step", required=True)
    sub.add_parser("sample").add_argument("--raw", default=str(ga.ROOT / "data/raw"), help="folder with the raw response databases of release 1.0.0")
    sub.add_parser("analyze")
    a = ap.parse_args()
    sample(a.raw) if a.step == "sample" else analyze()
