"""A small human check of the grader, on the responses where a mistake matters most.

After 4-bit quantization, two models often state an answer, work the problem out, and arrive at another answer, in Chinese and in
Swahili. The grader takes the last answer that a response states; its predecessor took the first one. The sheet holds
responses of these two models in which the two readings differ. All answers are whole numbers, so a reader with a
translation tool can do it, but a person who reads the language is better. The sheet does not show the key, the model, or what the
grader and the language-model judges read.

    python human_audit/grading_check.py make      # writes human_audit/grading/grading_check.xlsx and .csv
    python human_audit/grading_check.py score     # reads the filled .xlsx (or .csv) from human_audit/completed/

`score` prints how often the reader agrees with the grader, with its predecessor and with both judges, per language."""
import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
AUDIT, OUT, DONE = ROOT / "data/grading_audit/v3", ROOT / "human_audit/grading", ROOT / "human_audit/completed"
PER_LANGUAGE, NAMES = 30, {"zh": "Chinese", "sw": "Swahili"}
CELLS = {("llama31-8b", "zh"), ("qwen3-8b", "sw")}
HOW = ["Each row holds a question and the response of a language model.",
       "Column 'answer': write the whole number that the response gives as its final answer, in the digits 0-9, without units.",
       "If the response states an answer and later corrects it, the later answer counts.",
       "A step of a calculation is not a final answer.",
       "Write NONE if the response does not settle on one number, for example because it is cut off or ends with two different answers.",
       "Report what the response says. Do not solve the question, and do not judge whether the answer is right.",
       "Column 'note' is for doubts. Leave it empty if there are none.",
       "Column 'reads_language': yes if you read the language, translator if you used a translation tool.",
       "Save the file in human_audit/completed/ under the same name."]


def packets() -> pd.DataFrame:
    return pd.DataFrame([json.loads(l) for f in sorted((AUDIT / "packets").glob("*.jsonl")) for l in f.read_text(encoding="utf-8").splitlines()])


def chosen() -> pd.DataFrame:
    s = pd.read_csv(AUDIT / "sample.csv", dtype={"parsed": str, "parsed_v22": str})
    model = s["config"].str.replace(r"-(bf16|q8|q4|k2)(-fix)?$", "", regex=True)
    keep = pd.Series([(m, l) in CELLS for m, l in zip(model, s["language"])], index=s.index)
    s = s[keep & s["answer_type"].eq("int") & s["dataset"].isin(["ours", "mgsm"]) & (s["parsed"].fillna("") != s["parsed_v22"].fillna(""))]
    return pd.concat(x.sample(min(PER_LANGUAGE, len(x)), random_state=0) for _, x in s.groupby("language")).sort_values(["language", "id"])


def make() -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font
    x = chosen()[["id"]].merge(packets()[["id", "language", "question", "response"]], on="id").assign(answer="", note="", reads_language="")
    OUT.mkdir(parents=True, exist_ok=True)
    x.to_csv(OUT / "grading_check.csv", index=False)
    wb = Workbook()
    ws = wb.active
    ws.title = "instructions"
    for line in HOW:
        ws.append([line])
    ws.column_dimensions["A"].width = 120
    ws = wb.create_sheet("responses")
    ws.append(list(x.columns))
    for r in x.itertuples(index=False):
        ws.append(["'" + v if isinstance(v, str) and v[:1] in "=+-@" else v for v in r])
    for c, w in zip("ABCDEFG", (9, 10, 45, 90, 12, 30, 15)):
        ws.column_dimensions[c].width = w
    for line in ws.iter_rows():
        for cell in line:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            cell.font = Font(bold=cell.row == 1)
    ws.freeze_panes = "A2"
    wb.save(OUT / "grading_check.xlsx")
    print(f"{len(x)} responses ({x['language'].value_counts().to_dict()}) -> {OUT}")


def score() -> None:
    files = [f for f in (DONE / "grading_check.xlsx", DONE / "grading_check.csv") if f.exists()]
    if not files:
        raise SystemExit(f"no filled sheet in {DONE}")
    x = pd.read_excel(files[0], sheet_name="responses", dtype=str) if files[0].suffix == ".xlsx" else pd.read_csv(files[0], dtype=str)
    clean = lambda v: "NONE" if pd.isna(v) or str(v).strip().upper() in ("", "NONE", "NAN") else str(v).strip().replace(",", "").removesuffix(".0")  # noqa: E731
    x = x[x["answer"].notna()].assign(reader=lambda d: d["answer"].map(clean))
    ref = pd.read_csv(AUDIT / "sample.csv", dtype=str).set_index("id")
    for name in ("parsed", "parsed_v22"):
        x[name] = x["id"].map(ref[name]).map(clean)
    for judge in ("judge_a", "judge_b"):
        said = {r["id"]: r["answer"] for f in (AUDIT / "judgments" / judge).glob("*.jsonl") for r in map(json.loads, f.read_text(encoding="utf-8").splitlines())}
        x[judge] = x["id"].map(said).map(clean)
    for part, y in [*x.groupby("language"), ("all", x)]:
        print(f"{part}: {len(y)} filled; the reader agrees with " + ", ".join(
            f"{label} on {(y['reader'] == y[c]).sum()}" for c, label in (("parsed", "the grader"), ("parsed_v22", "its predecessor"), ("judge_a", "judge_a"), ("judge_b", "judge_b"))))


if __name__ == "__main__":
    {"make": make, "score": score}[sys.argv[1] if len(sys.argv) > 1 else "make"]()
