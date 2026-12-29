"""The two submitted gates, the later runs, the checks of the labels and of shared models, and the sheet for a human audit of the
grader. The tables that the documents quote are compared with the stored results."""
import importlib.util
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from replaygate.benchmark.api import make_gate
from replaygate.benchmark.metrics import load_labels
from replaygate.benchmark.world import EPS, EPS_LANG, NEW_RUNS, Scenario, later_runs, load_later_world, load_world, releases

ROOT = Path(__file__).resolve().parents[1]
RES, PUBLIC = ROOT / "results/benchmark", ("belebele", "mgsm", "global_mmlu", "xquad")
VALID = ["replay", "replay x3", "representative", "balanced", "per-language", "language+recurrence", "stratified"]


def script(path: str):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


check, fixed, sheet = (script(f) for f in ("examples/replay_check.py", "examples/fixed_questions.py", "human_audit/grading_check.py"))


# ------------------------------------------------------------------------------------------ replay + check
class Noted(Scenario):
    def draw(self, version, items, rng):
        self.requests.append(np.asarray(items))
        return super().draw(version, items, rng)


def shares(gate, budget: int = 4000) -> np.ndarray:
    """Share of each language in the sample of the gate: the last request."""
    w = load_world("belebele")
    s = Noted(w, releases(w, "release")[0], [0])
    s.requests = []
    gate.decide(s.context(gate.name, 0.05, budget))
    n = np.array([np.isin(s.requests[-1], w.lang_items[l]).sum() for l in w.langs])
    return n / n.sum()


@pytest.mark.parametrize("floor, english", [(None, 0.5), (1.0, 0.2), (0.0, 0.8)])
def test_the_sample_of_replay_check_has_the_documented_language_shares(floor, english):
    x = shares(check.ReplayCheck(floor=floor))
    assert abs(x[0] - english) < 0.05 and abs(x.sum() - 1) < 1e-9
    if floor != 0.0:
        assert np.ptp(x[1:]) < 0.05


def test_the_stored_calls_of_replay_check_agree_with_the_documents():
    c = pd.read_csv(RES / "check_calls.csv")
    five = c[c["dataset"].isin(["ours", "belebele", "global_mmlu"])]
    assert (five["share_en"] == 0.5).all() and (five[["share_es", "share_zh", "share_hi", "share_sw"]] == 0.125).all().all()
    assert (c["suite"] + c["sample"] <= c["budget"] + 0.01).all() and (c["suite"] <= c["budget"] / 2).all()   # stored with six digits
    guide = (ROOT / "docs/BENCHMARK.md").read_text(encoding="utf-8").replace("\n", " ")
    guide = re.sub(r"\s+", " ", guide)
    share = (c["sample"] / (c["suite"] + c["sample"])).groupby(c["budget"]).agg(["min", "max"])
    for b, text in ((250, "calls at a budget of 250"), (1000, "at 1,000"), (4000, "at 4,000")):
        lo, hi = (f"{100 * v:.0f}%" for v in share.loc[b])
        assert re.search(f"{lo} to {hi} (of the )?{text}", guide), (b, lo, hi)


def test_other_language_shares_keep_the_level_and_the_released_split_is_the_leaderboard_run():
    x = pd.read_csv(RES / "check_sample.csv").set_index(["split", "budget"])
    s = pd.read_csv(ROOT / "results/gates/replay_check/scores.csv").query("traffic == 'english-80'").set_index("budget")
    assert (x["false_block_lo"] <= 0.05).all()
    for b in (250, 1000, 4000):
        assert x.loc[("replay + check", b), "decision_error"] == pytest.approx(s.loc[b, "decision_error"], abs=1e-6)


# ------------------------------------------------------------------------------------------ fixed questions
def test_the_gate_for_fixed_questions_is_the_one_on_the_leaderboard():
    settings = json.loads((ROOT / "results/gates/fixed_questions/run.json").read_text())
    assert settings["gates"][-1].endswith("examples/fixed_questions.py:FixedQuestions") and not settings["quick"]
    assert make_gate(str(ROOT / "examples/fixed_questions.py") + ":FixedQuestions")[0] == fixed.FixedQuestions().name == "fixed questions"
    s = pd.read_csv(ROOT / "results/gates/fixed_questions/scores.csv").query("traffic == 'english-80'")
    assert (s["false_block_lo"] <= 0.05).all()                                           # valid at every budget
    board = (ROOT / "LEADERBOARD.md").read_text(encoding="utf-8")
    assert board.count("fixed questions (submitted)") >= 6 and board.count("replay + check (submitted)") >= 6


def test_fixed_questions_runs_every_question_at_least_twice_and_equally_often():
    w = load_world("mgsm")
    for b in (250, 4000):
        s = Noted(w, releases(w, "release")[0], [0])
        s.requests = []
        fixed.FixedQuestions().decide(s.context("fixed questions", 0.05, b))
        for items in s.requests:
            n = np.unique(items, return_counts=True)[1]
            assert n.min() == n.max() >= 2


# ------------------------------------------------------------------------------------------ later runs
def test_later_runs_cover_complete_languages_and_only_usable_configurations_are_replayed():
    n = 0
    for d in PUBLIC:
        w, base = load_later_world(d), load_world(d)
        runs = later_runs(d)
        assert w.f.shape[2] == base.f.shape[2] + NEW_RUNS and len(w.pools.gate) == NEW_RUNS
        assert set(w.pools.gate).isdisjoint(w.pools.select) and set(w.pools.gate).isdisjoint(w.pools.truth)
        for kind in ("release", "unchanged"):
            for r in releases(w, kind):
                for k in {r.base, r.cand}:
                    assert (w.f[k][:, w.pools.gate] <= 1).all()
                    assert runs[w.bank.configs[k]["name"]][1] == frozenset(w.langs)
        for r in releases(w, "release"):
            assert w.d_pop(r.cand, r.base) == base.d_pop(r.cand, r.base)                 # the labels do not move
        n += len(releases(w, "release"))
    x = pd.read_csv(RES / "later_runs.csv")
    assert set(x["transitions"]) == {n} == {52}


def test_the_two_arms_of_an_unchanged_pair_share_no_later_run():
    w = load_later_world("xquad")
    s = Scenario(w, releases(w, "unchanged")[0], [0])
    a, b = (set(s.runs[v]) for v in ("baseline", "candidate"))
    assert len(a) == len(b) == NEW_RUNS // 2 and not a & b and a | b == set(w.pools.gate)


def test_the_guide_shows_the_stored_scores_with_later_runs():
    x = pd.read_csv(RES / "later_runs.csv").set_index(["gate", "budget", "pool"])["decision_error"]
    text = (ROOT / "docs/BENCHMARK.md").read_text(encoding="utf-8").split("The decision error on these 52 transitions, in percent:")[1]
    rows = [[c.strip() for c in l.strip("|").split("|")] for l in text.strip().split("\n\n")[0].splitlines()[2:]]
    assert len(rows) == 9
    for g, *cells in rows:
        assert cells == [f"{100 * x[g.split(' (')[0], b, p]:.1f}" for b in (250, 1000, 4000) for p in ("stored", "later")], g


# ------------------------------------------------------------------------------------------ labels
def test_labels_from_more_runs_follow_from_their_estimates():
    x = pd.read_csv(RES / "labels_30_runs.csv")
    limit = np.where(x["quantity"] == "d_pop", EPS, EPS_LANG)
    assert ((x["lo"] > limit) == (x["class"] == "regression")).all() and ((x["hi"] <= limit) >= (x["class"] == "absence")).all()
    assert (x["lo_simultaneous"] <= x["lo"] + 0.004).all() and (x["hi_simultaneous"] >= x["hi"] - 0.004).all()
    lab = load_labels()
    old, new = ((x[c] > limit).groupby([x["dataset"], x["pair"]]).any() for c in ("reference", "all_runs"))
    key = pd.MultiIndex.from_frame(lab[["dataset", "pair"]])
    assert (old.loc[key].to_numpy() == lab["harmful"].to_numpy(dtype=bool)).all()        # the reference estimates give the released labels
    moved = (old != new).sum()
    y = pd.read_csv(RES / "label_checks.csv").query("labels == 'all runs'").iloc[0]
    assert moved == y["to_harmful"] + y["to_harmless"] == 4


def test_released_labels_give_the_scores_of_the_leaderboard():
    x = pd.read_csv(RES / "label_checks.csv").query("labels == 'released'").set_index(["gate", "budget"])["decision_error"]
    s = pd.read_csv(RES / "scores.csv").query("traffic == 'english-80'").set_index(["gate", "budget"])["decision_error"]
    for g in VALID:
        for b in (250, 1000, 4000):
            assert x[g, b] == pytest.approx(s[g, b], abs=1e-6)


def test_certain_and_uncertain_transitions_add_up():
    x = pd.read_csv(RES / "certain_only.csv").set_index(["group", "labels", "gate", "budget"]).sort_index()
    for g, sizes in (("quantization", (22, 6, 16)), ("another model", (23, 17, 6)), ("hidden harm", (21, 9, 12))):
        a, c, u = (x.loc[(g, k)] for k in ("all", "certain", "uncertain"))
        assert (a["transitions"].iloc[0], c["transitions"].iloc[0], u["transitions"].iloc[0]) == sizes
        both = (c["shipped"] * sizes[1] + u["shipped"] * sizes[2]) / sizes[0]
        assert (both - a["shipped"]).abs().max() < 1e-5


# ------------------------------------------------------------------------------------------ shared models
def test_the_comparisons_without_a_part_use_the_stored_decisions():
    c, l = pd.read_csv(RES / "clusters.csv"), pd.read_csv(RES / "leave_out.csv")
    d = pd.read_csv(RES / "differences.csv")
    row = d[(d["first"] == "replay") & (d["second"] == "stratified") & (d["first_budget"] == 4000) & (d["second_budget"] == 4000) & (d["score"] == "decision_error")]
    if len(row):
        same = c[(c["resampled"] == "candidate configuration") & (c["first"] == "replay") & (c["budget"] == 4000) & (c["score"] == "decision_error")].iloc[0]
        assert same["diff"] == pytest.approx(row["diff"].iloc[0], abs=1e-6)
    assert set(l["left_out"]) == {"deployed model", "model family", "candidate checkpoint", "dataset"} and l.groupby("left_out")["part"].nunique().sum() == 20
    signs = l.groupby(["first", "second", "budget", "score"])["diff"].agg(lambda v: len(set(np.sign(v))))
    assert (signs == 1).sum() == 5 and signs[("fixed questions", "replay + check", 4000, "decision_error")] == 2


# ------------------------------------------------------------------------------------------ the sheet for a human audit of the grader
def test_the_grading_sheet_hides_the_readings_and_can_be_scored(tmp_path, monkeypatch, capsys):
    x = pd.read_csv(ROOT / "human_audit/grading/grading_check.csv", dtype=str)
    assert list(x.columns) == ["id", "language", "question", "response", "answer", "note", "reads_language"]
    assert x["language"].value_counts().to_dict() == {"Chinese": 30, "Swahili": 30} and x["answer"].isna().all()
    assert set(x["id"]) == set(sheet.chosen()["id"])
    ref = pd.read_csv(sheet.AUDIT / "sample.csv", dtype=str).set_index("id")["parsed"]
    x["answer"] = x["id"].map(ref).fillna("NONE")
    x.to_csv(tmp_path / "grading_check.csv", index=False)
    monkeypatch.setattr(sheet, "DONE", tmp_path)
    sheet.score()
    assert "all: 60 filled; the reader agrees with the grader on 60, its predecessor on 0" in capsys.readouterr().out
