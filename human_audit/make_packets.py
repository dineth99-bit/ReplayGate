"""Reviewer packets ready to send. For each language, a zip with
  audit_<l>.xlsx  the sheet from sheets/audit_<l>.csv, with drop-down lists for every check (values from audit_rules.py)
  README.md       the reviewer instructions
Reviewers return the .xlsx; save it as completed/audit_<l>.xlsx and run this script with --ingest to convert it to the
CSV that second_review.py / ingest.py read. Usage: .venv/bin/python human_audit/make_packets.py [--second [lang ...] | --ingest]"""
import sys
import zipfile
from pathlib import Path

import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, str(Path(__file__).parent))
from audit_rules import ALLOWED, FIELDS  # noqa: E402

H = Path(__file__).parent
OUT = H / "packets"
LANGS = ("es", "zh", "hi", "sw")


def to_xlsx(csv_path: Path, xlsx_path: Path):
    d = pd.read_csv(csv_path, dtype=str).fillna("")
    wb = Workbook()
    ws = wb.active
    ws.title = "audit"
    ws.append(list(d.columns))
    for row in d.itertuples(index=False):
        ws.append(list(row))
    for c in ws[1]:
        c.font = Font(bold=True)
    widths = {"english_source": 60, "translation": 60, "proposed_wording": 40, "comment": 40}
    for j, col in enumerate(d.columns, 1):
        letter = ws.cell(1, j).column_letter
        ws.column_dimensions[letter].width = widths.get(col, 16)
        for i in range(2, len(d) + 2):
            ws.cell(i, j).alignment = Alignment(wrap_text=True, vertical="top")
        if col in ALLOWED:
            dv = DataValidation(type="list", formula1='"' + ",".join(sorted(ALLOWED[col])) + '"', allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{letter}2:{letter}{len(d) + 1}")
    ws.freeze_panes = "A2"
    wb.save(xlsx_path)


def from_xlsx(xlsx_path: Path, csv_path: Path):
    ws = load_workbook(xlsx_path).active
    rows = list(ws.values)
    pd.DataFrame(rows[1:], columns=rows[0]).fillna("").to_csv(csv_path, index=False)


if "--second" in sys.argv:           # Reviewer 2's packet, after second_review.py <l> has written sheets/second_<l>.csv
    OUT.mkdir(exist_ok=True)
    for l in [a for a in sys.argv[1:] if a in LANGS] or LANGS:
        src = H / f"sheets/second_{l}.csv"
        if not src.exists():
            print(f"{l}: run second_review.py {l} first")
            continue
        x = OUT / f"second_{l}.xlsx"
        to_xlsx(src, x)
        with zipfile.ZipFile(OUT / f"second_reviewer_packet_{l}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(x, x.name)
            z.write(H / "README.md", "README.md")
        print("second packet", l, len(pd.read_csv(src)), "pairs")
    sys.exit(0)
if "--ingest" in sys.argv:
    for p in sorted((H / "completed").glob("*.xlsx")):
        from_xlsx(p, p.with_suffix(".csv"))
        print("converted", p.name)
    sys.exit(0)
OUT.mkdir(exist_ok=True)
for l in LANGS:
    x = OUT / f"audit_{l}.xlsx"
    to_xlsx(H / f"sheets/audit_{l}.csv", x)
    with zipfile.ZipFile(OUT / f"reviewer_packet_{l}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(x, x.name)
        z.write(H / "README.md", "README.md")
    print("packet", l, len(pd.read_csv(H / f"sheets/audit_{l}.csv")), "pairs")
assert set(FIELDS) >= set(ALLOWED)
