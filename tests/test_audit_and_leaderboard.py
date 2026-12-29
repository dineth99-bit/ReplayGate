"""The audits of the grader (data/grading_audit/) and the leaderboard: helpers worked out by hand, and stored files that
must follow from the stored inputs."""
import importlib.util
import json
import math
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from replaygate import __version__
from replaygate.benchmark import main

ROOT = Path(__file__).resolve().parents[1]
AUDIT, AUDIT3 = ROOT / "data/grading_audit/v2", ROOT / "data/grading_audit/v3"


def script(path: str):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ga = script("experiments/benchmark/grading_audit.py")
g3 = script("experiments/benchmark/grading_audit_v3.py")
lb = script("reproduction/leaderboard.py")


# ------------------------------------------------------------------------------------------ the audit: helpers
@pytest.mark.parametrize("answer, kind, want", [
    ("none", "int", None), ("N/A", "id", None), ("", "span", None), (float("nan"), "choice", None), (None, "int", None),
    (" 42 ", "int", "42"), ("1,234", "int", "1234"), ("-7", "int", "-7"), ("(b)", "choice", "B"), ("R-9001", "id", "R-9001"),
    ("the Eiffel Tower", "span", "the Eiffel Tower")])
def test_the_answer_of_a_judge_is_read_like_an_answer_of_a_model(answer, kind, want):
    assert ga.canon(answer, kind) == want


def test_two_readings_are_compared_like_the_grader_compares_answers():
    assert ga.same(None, None, "int", "en") and ga.same(float("nan"), None, "span", "en")
    assert not ga.same(None, "3", "int", "en") and not ga.same("3", None, "int", "en")
    assert ga.same("3", "3", "int", "en") and not ga.same("3", "4", "int", "en")
    assert ga.same("Paris", "in Paris, France", "span", "en") and not ga.same("Paris", "London", "span", "en")
    assert ga.same("北京 大学", "北京大学", "span", "zh") and not ga.same("北京 大学", "北京大学", "span", "en")   # spaces count outside Chinese


def test_the_interval_and_the_weighted_rate_on_examples_worked_out_by_hand():
    lo, hi = ga.wilson(0.5, 100)
    assert (lo, hi) == pytest.approx((0.40383, 0.59617), abs=1e-5)
    assert ga.wilson(0.0, 10) == pytest.approx((0.0, 1.959964 ** 2 / (10 + 1.959964 ** 2)))
    assert all(math.isnan(v) for v in ga.wilson(0.5, 0))
    r = ga.rate([1, 0], [3, 1])                                # weights 3 and 1: the rate is 3/4, the effective size 16/10
    assert r["estimate"] == 0.75 and r["n_eff"] == pytest.approx(1.6) and (r["n"], r["events"]) == (2, 1)
    r = ga.rate([1, 0, 1, 1], [1, 1, 1, 1])                    # equal weights: the plain share and the plain size
    assert r["estimate"] == 0.75 and r["n_eff"] == 4 and (r["lo"], r["hi"]) == pytest.approx(ga.wilson(0.75, 4))


def test_kappa_uses_the_weights_of_the_sample():
    assert ga.kappa([1, 1, 0, 0], [1, 0, 1, 0], [1, 1, 1, 1]) == pytest.approx(0)        # agreement as by chance
    assert ga.kappa([1, 0, 1], [1, 0, 1], [1, 5, 2]) == pytest.approx(1)                 # full agreement
    # weights 2, 1, 1: observed agreement 3/4; chance 3/4 * 1/2 + 1/4 * 1/2 = 1/2; kappa (3/4 - 1/2) / (1 - 1/2)
    assert ga.kappa([1, 1, 0], [1, 0, 0], [2, 1, 1]) == pytest.approx(0.5)
    assert math.isnan(ga.kappa([1, 1], [1, 1], [1, 1]))                                  # no variation: not defined


def test_the_sample_gives_every_stratum_a_base_and_shares_the_rest_by_size():
    # 3, 5, 5 and 5 first; the other 982 by what is left (0, 5, 995, 99995): 0.05, 9.67 and 972.28, so 0, 9 and 972, and
    # the one response that remains goes to the largest remainder
    assert ga.allocate(pd.Series([3, 10, 1000, 100000])).tolist() == [3, 5, 15, 977]


# ------------------------------------------------------------------------------------------ the audit: stored files
def test_the_stored_sample_follows_the_frozen_plan():
    pop, s = pd.read_csv(AUDIT / "population.csv"), pd.read_csv(AUDIT / "sample.csv")
    assert pop["N"].sum() == 944450 and len(s) == ga.N == 1000 and s["id"].is_unique
    assert (ga.allocate(pop.set_index("stratum")["N"]).to_numpy() == pop["n"].to_numpy()).all()
    assert (s.groupby("stratum").size().reindex(pop["stratum"]).to_numpy() == pop["n"].to_numpy()).all()
    assert set(pop["layer"]) == set(ga.LAYERS) and set(pop["language"]) == set(ga.LANGUAGE)


def test_the_frozen_files_of_the_audit_are_unchanged():
    """Sample, instructions and packets as frozen before the judges ran; the protocol up to its section on later deviations."""
    import hashlib
    lines = [l.split() for l in (AUDIT / "FROZEN.sha256").read_text().splitlines() if l.strip() and not l.startswith("#")]
    packets = {f"packets/packet_{k:02d}.{kind}" for k in range(1, ga.PACKETS + 1) for kind in ("csv", "jsonl")}
    assert {name for _, name in lines} == {"PROTOCOL.md", "PROMPT.md", "sample.csv", "population.csv", "population.json"} | packets
    for digest, name in lines:
        data = (AUDIT / name).read_bytes()
        if name == "PROTOCOL.md":                             # the plan is frozen; the section after it reports what happened later
            head = data.decode("utf-8").split("## Deviations")[0]
            data = (head + "## Deviations\n\nNone at the time of freezing.\n").encode("utf-8")
        assert hashlib.sha256(data).hexdigest() == digest, name


def test_the_packets_hide_what_a_judge_must_not_see():
    hidden = {"gold", "parsed", "parse_mode", "fail", "strict_fail", "config", "layer", "stratum", "dataset", "run", "temp"}
    ids = []
    for f in sorted((AUDIT / "packets").glob("*.jsonl")):
        rows = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
        assert rows and not hidden & set().union(*(r.keys() for r in rows)), f.name
        ids += [r["id"] for r in rows]
    assert sorted(ids) == sorted(pd.read_csv(AUDIT / "sample.csv")["id"])


def test_no_stored_judgment_is_changed_by_the_way_it_is_read():
    r = pd.read_csv(AUDIT / "results.csv", dtype=str, keep_default_na=False)
    judges = sorted(d.name for d in (AUDIT / "judgments").iterdir() if d.is_dir())
    assert len(judges) >= 2
    for j in judges:
        x = r[(r["answer_type"] != "span") & ~r[f"{j}_raw"].str.strip().str.upper().isin(["", "NONE", "NULL", "NAN", "N/A"])]
        assert len(x) > 500 and (x[f"{j}_raw"].str.strip() == x[j]).all(), j


def test_the_stored_audit_results_follow_from_the_stored_judgments(tmp_path, monkeypatch):
    for f in ("sample.csv", "posthoc_categories.csv"):
        (tmp_path / f).write_bytes((AUDIT / f).read_bytes())
    (tmp_path / "judgments").symlink_to(AUDIT / "judgments")
    monkeypatch.setattr(ga, "OUT", tmp_path)
    ga.analyze()
    for f in ("results.csv", "summary.csv", "disagreements.csv"):
        assert (tmp_path / f).read_bytes() == (AUDIT / f).read_bytes(), f
    s = pd.read_csv(tmp_path / "summary.csv").set_index(["by", "level", "judge", "measure"])
    change = s.loc[("all", "all", "consensus", "grade_change")]
    parts = s.loc[("all", "all", "consensus", "false_fail"), "estimate"] + s.loc[("all", "all", "consensus", "false_pass"), "estimate"]
    assert change["events"] == 40 and change["estimate"] == pytest.approx(parts, abs=1e-6)       # false fails and false passes
    assert 0.021 < change["estimate"] < 0.023 and change["lo"] < change["estimate"] < change["hi"]


# ------------------------------------------------------------------------------------------ the third audit: parser v3.0
def test_the_frozen_files_of_the_third_audit_and_the_parser_are_unchanged():
    import hashlib
    lines = [l.split() for l in (AUDIT3 / "FROZEN.sha256").read_text().splitlines() if l.strip() and not l.startswith("#")]
    packets = {f"packets/packet_{k:02d}.jsonl" for k in range(1, g3.PACKETS + 1)}
    assert {name for _, name in lines} == {"PROTOCOL.md", "PROMPT.md", "sample.csv", "population.csv", "population.json", "cells.csv",
                                           "replaygate/answers.py"} | packets
    for digest, name in lines:
        data = (ROOT / name if name.startswith("replaygate") else AUDIT3 / name).read_bytes()
        if name == "PROTOCOL.md":
            head = data.decode("utf-8").split("## Deviations")[0]
            data = (head + "## Deviations\n\nNone at the time of freezing.\n").encode("utf-8")
        assert hashlib.sha256(data).hexdigest() == digest, name


def test_the_sample_of_the_third_audit_holds_new_responses_only():
    key = ["dataset", "config", "item_id", "temp", "run"]
    new = pd.read_csv(AUDIT3 / "sample.csv")
    seen = pd.concat([pd.read_csv(AUDIT / "sample.csv")[key], pd.read_csv(AUDIT3 / "development/sample.csv")[key]])
    assert len(new) == new["id"].nunique() == 1000 and not set(map(tuple, new[key].values)) & set(map(tuple, seen.values))
    assert new["part"].value_counts().to_dict() == {"bank": 520, "harm": 480}
    pop = pd.read_csv(AUDIT3 / "population.csv")
    assert pop["N"].sum() == 944450 and pop["n"].groupby(pop["stratum"].str.split(":").str[0]).sum().to_dict() == g3.LAYERS


def test_the_packets_of_the_third_audit_hide_what_a_judge_must_not_see():
    ids, keys = [], set()
    for f in sorted((AUDIT3 / "packets").glob("*.jsonl")):
        rows = [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
        ids, keys = ids + [r["id"] for r in rows], keys.union(*(r.keys() for r in rows))
    assert sorted(ids) == sorted(pd.read_csv(AUDIT3 / "sample.csv")["id"])
    assert keys == {"id", "language", "expects", "question", "options", "response"}


def test_the_results_of_the_third_audit_follow_from_the_stored_judgments(tmp_path, monkeypatch):
    for f in ("sample.csv", "cells.csv", "population.csv", "population.json"):
        (tmp_path / f).write_bytes((AUDIT3 / f).read_bytes())
    (tmp_path / "judgments").symlink_to(AUDIT3 / "judgments")
    monkeypatch.setattr(g3, "OUT", tmp_path)
    monkeypatch.setattr(g3.ga, "OUT", tmp_path)
    g3.analyze()
    for f in ("results.csv", "summary.csv", "disagreements.csv", "harm.csv", "parsers.csv"):
        assert (tmp_path / f).read_bytes() == (AUDIT3 / f).read_bytes(), f


def test_a_later_judge_is_scored_apart_and_leaves_the_planned_results_alone(tmp_path, monkeypatch):
    for f in ("sample.csv", "cells.csv", "population.csv", "population.json"):
        (tmp_path / f).write_bytes((AUDIT3 / f).read_bytes())
    for d in ("judgments", "later_judges"):
        (tmp_path / d).symlink_to(AUDIT3 / d)
    monkeypatch.setattr(g3, "OUT", tmp_path)
    monkeypatch.setattr(g3.ga, "OUT", tmp_path)
    g3.analyze()
    for f in ("summary.csv", "harm.csv", "parsers.csv", "later_judges.csv", "later_judges_harm.csv"):
        assert (tmp_path / f).read_bytes() == (AUDIT3 / f).read_bytes(), f
    x = pd.read_csv(tmp_path / "later_judges.csv").set_index(["judge", "measure"])
    planned = pd.read_csv(tmp_path / "summary.csv").set_index(["by", "level", "judge", "measure"]).loc[("all", "all")]
    assert x.loc[("judge_c", "false_pass"), "events"] + x.loc[("judge_c", "false_fail"), "events"] == x.loc[("judge_c", "grade_change"), "events"] == 29
    three = "judge_a+judge_b+judge_c"                       # more judges can only agree less often, so they are not merged with the planned two
    assert x.loc[(three, "judges_agree"), "estimate"] <= planned.loc[("all", "judges_agree"), "estimate"]
    assert x.loc[(three, "confirmed_grade_change"), "estimate"] <= planned.loc[("consensus", "grade_change"), "estimate"]


def test_the_harm_under_both_parsers_follows_from_the_cells():
    c = pd.read_csv(AUDIT3 / "cells.csv").set_index(["dataset", "language", "bits"])
    h = pd.read_csv(AUDIT3 / "harm.csv").set_index(["dataset", "language"])
    assert len(c) == 8 and len(h) == 4
    for (ds, l), r in h.iterrows():
        for name, col in (("harm_v22", "fail_rate_v22"), ("harm_v3", "fail_rate")):
            assert r[name] == pytest.approx(c.loc[(ds, l, "q4"), col] - c.loc[(ds, l, "bf16"), col], abs=2e-6)
        assert r["judged_from_v3_lo"] - 1e-9 <= r["harm_v3"] <= r["judged_from_v3_hi"] + 1e-9        # in line with the judges
        for v in ("v3", "v22"):                                                                    # the second interval has a width
            assert r[f"judged_from_{v}_wilson_hi"] - r[f"judged_from_{v}"] > 0.05 < r[f"judged_from_{v}"] - r[f"judged_from_{v}_wilson_lo"]
        assert r["judged_from_v3_wilson_lo"] < r["harm_v3"] < r["judged_from_v3_wilson_hi"]
    # Llama-3.1-8B, Chinese, MGSM-Rev2: 0.726 - 0.332667 under parser v2.2 and 0.454667 - 0.294 under v3.0
    assert h.loc[("mgsm", "zh"), ["harm_v22", "harm_v3"]].astype(float).tolist() == pytest.approx([0.393333, 0.160667], abs=2e-6)


def test_the_interval_of_a_correction_has_a_width_when_no_grade_changes():
    none = pd.Series(np.zeros(60))
    # 0 of 60: the upper end of the Wilson interval is z^2 / (n + z^2) = 3.8415 / 63.8415 = 0.06017; two such rates can move each end
    assert ga.wilson(0, 60) == pytest.approx((0, 0.060172), abs=1e-5)
    assert g3.shift_interval({"q4": none, "bf16": none}) == pytest.approx((0, -0.060172 * 2 ** 0.5, 0.060172 * 2 ** 0.5), abs=1e-5)
    # 6 of 60 grades of the 4-bit version change to a fail: Wilson 0.04663 to 0.20146, the other three rates are 0
    six = pd.Series([1.0] * 6 + [0.0] * 54)
    value, lo, hi = g3.shift_interval({"q4": six, "bf16": none})
    assert value == pytest.approx(0.1)
    assert (value - lo) ** 2 == pytest.approx((0.1 - 0.04663) ** 2 + 2 * 0.060172 ** 2, abs=1e-5)
    assert (hi - value) ** 2 == pytest.approx((0.20149 - 0.1) ** 2 + 0.060172 ** 2, abs=1e-5)
    # the same change in both versions does not move the correction, and the signs of the two versions are opposite
    assert g3.shift_interval({"q4": six, "bf16": six})[0] == pytest.approx(0)
    assert g3.shift_interval({"q4": none, "bf16": six})[1:] == pytest.approx((-hi, -lo))


# ------------------------------------------------------------------------------------------ the leaderboard
def board(rows):
    """Scores of gates with given (name, yours, decision error, lower and upper end of unchanged blocked)."""
    cols = {"shipped_harm": 0.3, "blocked_harmless": 0.1, "miss_nonen": 0.4, "shipped_hidden": 0.5, "calls": 240.0, "mixup_harmless": 0.2}
    return pd.DataFrame([{"traffic": "english-80", "budget": 250, "gate": g, "yours": y, "decision_error": e, "decision_error_lo": e - 0.05,
                          "decision_error_hi": e + 0.05, "false_block": (lo + hi) / 2, "false_block_lo": lo, "false_block_hi": hi} | cols
                         for g, y, e, lo, hi in rows])


def test_the_leaderboard_ranks_valid_gates_and_stars_those_that_are_not_strictly_valid():
    s = SimpleNamespace(alpha=0.05, eps=0.01, eps_lang=0.02)
    text = main.leaderboard(board([("safe", "", 0.30, 0.01, 0.03), ("open", "", 0.20, 0.03, 0.07), ("loud", "", 0.10, 0.20, 0.30),
                                   ("mine", "*", 0.25, 0.02, 0.05)]), "english-80", s, "2 harmful and 2 harmless transitions")
    lines = {l.split("|")[2].strip(): [c.strip() for c in l.split("|")[1:-1]] for l in text.splitlines() if l.startswith("| ") and "Gate" not in l}
    assert [lines[g][0] for g in ("open", "mine (yours)", "safe", "loud")] == ["1", "2", "3", "not valid"]     # by decision error
    assert lines["open"][6].endswith("*")                    # its interval reaches above the error level: valid, not strictly
    assert not lines["safe"][6].endswith("*") and not lines["mine (yours)"][6].endswith("*")     # an upper end at the level is within it
    assert not lines["loud"][6].endswith("*")                # the whole interval lies above the level: not valid, no star
    assert all(lines[g][3] == "" for g in lines)             # no certain labels known: the column stays empty
    assert "2 harmful and 2 harmless transitions" in text and "no configuration was deployed to users" in text
    assert "release" not in text.replace("release gate", "").lower()


def test_the_leaderboard_file_follows_from_the_stored_results():
    text = lb.build()
    assert text == (ROOT / "LEADERBOARD.md").read_text()
    tables = text.split("## At most ")[1:4]
    assert [t.split(" model calls")[0] for t in tables] == ["250", "1,000", "4,000"]
    for t in tables:
        rows = [l for l in t.splitlines() if l.startswith("| ") and not l.startswith("| Rank")]
        assert len(rows) == 16 and sum("(submitted)" in r for r in rows) == 3 and sum("not valid" in r for r in rows) == 5
        assert "replay + check (submitted) minus " in t and "fixed questions (submitted) minus " in t
    assert f"Benchmark version {__version__}." in text and "74 harmful and 31 harmless transitions, of which 49 and 8 have a certain label" in text


def test_a_run_of_another_major_version_or_with_other_settings_is_not_listed(tmp_path, monkeypatch, capsys):
    import shutil
    shutil.copytree(ROOT / "results/gates", tmp_path / "gates")
    for name, change in (("older", {"replaygate": "0.9.0"}), ("quick", {"quick": True})):
        shutil.copytree(ROOT / "results/gates/replay_check", tmp_path / "gates" / name)
        run = json.loads((tmp_path / "gates" / name / "run.json").read_text()) | change
        (tmp_path / "gates" / name / "run.json").write_text(json.dumps(run))
    monkeypatch.setattr(lb, "GATES", tmp_path / "gates")
    assert lb.build() == (ROOT / "LEADERBOARD.md").read_text()
    said = capsys.readouterr().out
    assert "not listed: older" in said and "version of the benchmark" in said and "not listed: quick" in said
