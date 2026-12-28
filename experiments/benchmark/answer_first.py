"""How often does a model give its answer first and work the problem out afterwards?

The prompts ask for the working first and the answer in the last line, after "####". Some responses begin with the marked
answer and go on. The answer is then a guess, and the text after it can arrive at another one. The grader takes the last
answer that a response states (replaygate/answers.py).

  data/benchmark/answer_first.csv   per dataset, configuration, language and task, over the responses at temperature 0.7 to the
                                    items that the benchmark uses:
      answer_first   share of responses with at least 20 characters after the line of the first marked answer
      revised        share of responses whose final answer differs from that first one
      wrong_first    failure rate if the first marked answer is graded (responses without a marker: as wrong_final)
      wrong_final    failure rate under the grader

Needs the raw responses in data/raw/. Usage: python experiments/benchmark/answer_first.py [--raw data/raw]"""
import argparse
import json
import re
import sqlite3
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

from replaygate import answers
from replaygate.benchmark.world import DATASETS, ROOT, load_world

FIRST = re.compile(r"\A(.*?####[^\n]*)(\n.*)?\Z", re.S)
FILE = {"ours": "ours", "global_mmlu": "gmmlu"}


def one(job: tuple[str, str]) -> pd.DataFrame:
    dataset, raw = job
    lines = (ROOT / f"data/items/{FILE.get(dataset, dataset)}.jsonl").read_text(encoding="utf-8").splitlines()
    used, rows = set(load_world(dataset).items["item_id"]), []
    items = {it["item_id"]: it for it in map(json.loads, lines) if it["item_id"] in used}
    con = sqlite3.connect(f"file:{raw}/bank_{dataset}.sqlite?mode=ro", uri=True)
    for config, item, text in con.execute("SELECT config, item_id, response FROM runs WHERE temp > 0"):
        if item not in items:
            continue
        it, text = items[item], text or ""
        final, m = answers.grade(it, text), FIRST.match(text)
        first = answers.grade(it, m[1]) if m else final
        begins = bool(m) and first["parsed"] is not None and len((m[2] or "").strip()) >= 20
        first = first if begins else final
        rows.append((config, it["language"], it["task"], begins, first["parsed"] != final["parsed"], first["fail"], final["fail"]))
    T = pd.DataFrame(rows, columns=["configuration", "language", "task", "answer_first", "revised", "wrong_first", "wrong_final"])
    g = T.groupby(["configuration", "language", "task"], sort=True)
    return g.mean().assign(responses=g.size()).reset_index().assign(dataset=dataset)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", default=str(ROOT / "data/raw"))
    raw = ap.parse_args().raw
    with ProcessPoolExecutor(len(DATASETS)) as ex:
        T = pd.concat(ex.map(one, [(d, raw) for d in DATASETS]), ignore_index=True)
    T = T[["dataset", "configuration", "language", "task", "responses", "answer_first", "revised", "wrong_first", "wrong_final"]]
    T.to_csv(ROOT / "data/benchmark/answer_first.csv", index=False, float_format="%.6g")
    base = T[T["configuration"].str.endswith("-bf16")].assign(model=lambda x: x["configuration"].str.removesuffix("-bf16"))
    low = T[T["configuration"].str.endswith("-q4")].assign(model=lambda x: x["configuration"].str.removesuffix("-q4"))
    both = base.merge(low, on=["dataset", "model", "language", "task"], suffixes=("_16", "_4"))
    both["rise"] = both["answer_first_4"] - both["answer_first_16"]
    print(both.sort_values("rise", ascending=False).head(16)[["dataset", "model", "language", "task", "answer_first_16", "answer_first_4", "wrong_first_16",
          "wrong_first_4", "wrong_final_16", "wrong_final_4"]].round(3).to_string(index=False))
