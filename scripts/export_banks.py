"""Rebuild every outcome bank in data/banks/ from the raw responses in data/raw/ (a separate file of the release).

The first runs of an item are split over the pools "select", "gate" and "truth". The runs that were added later belong to the
reference pool only: from run 8 on our dataset, from run 6 on the public ones. The option --truth-only-from of
`replaygate export-bank` says the same for a single bank; without it, the runs would be split in another way.
Then run experiments/benchmark/export_extra_banks.py, experiments/benchmark/labels.py and scripts/export_tables.py.

--regrade grades all responses again with the current parser, in place, before the export (about a minute).
Usage: python scripts/export_banks.py [--raw data/raw] [--out data/banks] [--regrade]"""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from replaygate.bank.builder import export, regrade
from replaygate.models.configs import load_configs
from replaygate.tasks import read_items

ROOT = Path(__file__).resolve().parents[1]
REVIEWED = "ours_llmreview_primary"                       # our items without the templates that the translation review excluded
BANKS = {"ours": ("ours", REVIEWED, "main/ours", 8), "ours_all": ("ours", "ours", "main/ours", 8),
         "ours_r3": ("ours_r3", REVIEWED, "ours_extended", 8), "belebele": ("belebele", "belebele", "main/belebele", 6),
         "mgsm": ("mgsm", "mgsm", "main/mgsm", 6), "global_mmlu": ("global_mmlu", "gmmlu", "main/global_mmlu", 6),
         "xquad": ("xquad", "xquad", "main/xquad", 6)}


def grade_again(path: Path) -> tuple[str, dict]:
    items = {}
    for name in ("ours", "belebele", "mgsm", "gmmlu", "xquad", "r4", "r4_dev", "r4_hidden"):
        for it in map(json.loads, (ROOT / f"data/items/{name}.jsonl").read_text(encoding="utf-8").splitlines()):
            items.setdefault(it["item_id"], it)
    return path.name, regrade(path, list(items.values()), log=lambda *_: None)


def build(job: tuple[str, str, Path, Path]) -> str:
    name, grading, raw, out = job
    db, items, configs, later = BANKS[name]
    items = ROOT / f"data/items/{items}.jsonl"
    path = out / f"bank_{name}{'_strict' if grading == 'strict' else ''}.npz"
    bank = export(raw / f"bank_{db}.sqlite", read_items(items), load_configs(ROOT / f"configs/{configs}.json"), path, items,
                  grading=grading, truth_only_from={"t": later})
    if name != "ours_r3":
        bank.summary().to_csv(path.with_name(path.stem + "_fail_rates.csv"), index=False)
    return path.name


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, default=ROOT / "data/raw")
    ap.add_argument("--out", type=Path, default=ROOT / "data/banks")
    ap.add_argument("--regrade", action="store_true")
    a = ap.parse_args()
    with ProcessPoolExecutor(14) as ex:
        if a.regrade:
            for name, info in ex.map(grade_again, sorted(a.raw.glob("*.sqlite"))):
                print(name, info)
        for name in ex.map(build, [(n, g, a.raw, a.out) for g in ("lenient", "strict") for n in BANKS]):
            print(name)
