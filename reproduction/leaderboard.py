"""Write LEADERBOARD.md: the reference gates and every gate under results/gates/, at the settings of the reference run.

    python reproduction/leaderboard.py

To add a gate, run it with the default settings and write the results to a folder of its own:

    python -m replaygate benchmark --gate my_gate.py:MyGate --out results/gates/my_gate

A folder is listed only if its run used the configuration of the reference run in full (no --quick, the same replicates,
datasets, thresholds and grader) and the same major version of the benchmark. Results are deterministic, so anyone can
repeat a listed run and compare the files."""
from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace

import pandas as pd

from replaygate.benchmark import main
from replaygate.benchmark.metrics import _masks
from replaygate.benchmark.world import EPS, EPS_LANG

ROOT = Path(__file__).resolve().parents[1]
REF, GATES = ROOT / "results/benchmark", ROOT / "results/gates"
SAME = ("config", "quick", "grading", "datasets", "replicates")           # what a listed run shares with the reference run
major = lambda run: str(run.get("replaygate", "0")).split(".")[0]         # noqa: E731  results are comparable within a major version

HOW = """## Add your gate

1. Write a gate: a class with one method that receives a call budget and decides to ship or to block
   (`docs/BENCHMARK.md`, `examples/`).
2. Run it with the default settings: `python -m replaygate benchmark --gate my_gate.py:MyGate --out results/gates/my_gate`.
   The harness counts the model calls and stops a gate that exceeds its budget.
3. Run `python reproduction/leaderboard.py` to write this file again.
4. Run `python experiments/benchmark/unseen_questions.py --gate my_gate.py:MyGate --out results/gates/my_gate`. A gate samples the
   same questions that define the true change. This run also scores it on questions that it never saw.
5. Open a pull request with the gate file and the folder `results/gates/my_gate`. A run is deterministic: we repeat it
   and list the gate if the files agree.

Gates marked "(submitted)" are not reference gates. The first three come with the benchmark and are the case study of the
paper. They were designed with results of this benchmark, so their scores are optimistic:

- replay + check (`examples/replay_check.py`): past failures raise the alarm, a multilingual sample decides.
- fixed questions (`examples/fixed_questions.py`): repeats a balanced set of questions and counts only the variation between
  runs as noise. It was written to exploit that the questions of a gate also define the labels. With 4,000 calls it has the
  lowest decision error, and also on questions that it never saw. There its error is 4.3 points higher.
- early stopping (`examples/early_stopping.py`): an anytime-valid test that may stop as soon as the new version is clearly worse.
  It saves calls and has a higher decision error than the same tests with one look at the end
  (`experiments/benchmark/early_stopping.py`).
"""


def read(folder: Path, mark: str) -> tuple:
    sep = folder / "separation.csv"
    return (pd.read_csv(folder / "scores.csv").assign(yours=mark), pd.read_csv(sep).assign(yours=mark) if sep.exists() else None,
            pd.read_csv(folder / "differences.csv") if mark else None)


def build() -> str:
    ref_run = json.loads((REF / "run.json").read_text())
    cfg, harm = ref_run["config"], ref_run["config"].get("harm", {})
    scores, seps, diffs = [], [], []
    for folder, mark in [(REF, ""), *((f, "*") for f in sorted(GATES.iterdir()) if (f / "scores.csv").exists())]:
        run = json.loads((folder / "run.json").read_text())
        differs = [k for k in SAME if run[k] != ref_run[k]] + (["version of the benchmark"] if major(run) != major(ref_run) else [])
        if differs:
            print(f"not listed: {folder.name} (its run does not use the settings of the reference run: {', '.join(differs)})")
            continue
        s, sep, d = read(folder, mark)
        scores.append(s)
        seps += [] if sep is None else [sep]
        diffs += [] if d is None else [d]
    board = pd.concat(scores, ignore_index=True)
    taken = board[board["yours"] == ""]["gate"]
    clash = set(board[board["yours"] == "*"]["gate"]) & set(taken)
    if clash or board.duplicated(["yours", "traffic", "gate", "budget"]).any():
        raise SystemExit(f"two listed gates have the same name: {', '.join(sorted(clash)) or 'see results/gates'}")
    board = board.merge(pd.concat(seps, ignore_index=True), on=["yours", "gate", "budget"], how="left")
    lab = pd.read_csv(REF / "releases.csv")
    m = _masks(lab, harm.get("overall", EPS), harm.get("language", EPS_LANG))
    size = (f"{int(m['harmful'].sum())} harmful and {int((~m['harmful']).sum())} harmless transitions, of which {int(m['harmful_certified'].sum())} and "
            f"{int(m['harmless_certified'].sum())} have a certain label")
    s = SimpleNamespace(alpha=cfg["alpha"], eps=harm.get("overall", EPS), eps_lang=harm.get("language", EPS_LANG))
    text = main.leaderboard(board, main.mix_name(main.mix_of(cfg["releases"])), s, size,
                            pd.concat(diffs, ignore_index=True) if diffs else None, mark=" (submitted)")
    r = ref_run["replicates"]
    note = (f"Benchmark version {ref_run.get('replaygate', 'not recorded')}. "
            f"Written by `reproduction/leaderboard.py` from `results/benchmark/` and `results/gates/`. Every gate decides "
            f"{r['release']} times on each transition and {r['unchanged']} times on each unchanged pair, with the same call "
            f"budget. A transition is a change from one stored model configuration to another: the responses are real, the "
            f"traffic and the decisions are replayed, and no configuration was deployed to users.\n")
    return text.rstrip("\n") + "\n\n" + HOW + "\n" + note


if __name__ == "__main__":
    (ROOT / "LEADERBOARD.md").write_text(build())
    print(f"wrote {ROOT / 'LEADERBOARD.md'}")
