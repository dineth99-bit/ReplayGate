"""The benchmark layer: what a gate can see and spend, reproducibility, scores, and agreement with the paper."""
import json
import textwrap
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from replaygate.benchmark import BudgetExceeded, Decision, Gate, GateContext, Suite, make_gate
from replaygate.benchmark.api import REGISTRY
from replaygate.benchmark.metrics import Scorer, level_tables, load_labels, score_table
from replaygate.benchmark.runner import Settings, _decision_chunk, run_decisions
from replaygate.benchmark.tools import clustered_test, floor_allocation, mcnemar, stratified_units
from replaygate.benchmark.world import DATASETS, History, Scenario, load_world, releases, suite_sources, tag, traffic_mix

ROOT = Path(__file__).resolve().parents[1]
REFERENCE = ["always-ship", "all-pass", "recorded-drop", "sample-drop", "language-drop", "recorded-test", "replay",
             "representative", "balanced", "per-language", "language+recurrence", "stratified"]


def scenario(kind="release", index=1, rep=0, dataset="ours"):
    w = load_world(dataset)
    return Scenario(w, releases(w, kind)[index], [0, tag(dataset), 1, 0, index, rep])


# ------------------------------------------------------------------------------------------ the gate's view
def test_every_model_run_is_counted_and_the_budget_is_hard():
    ctx = scenario().context("t", 0.05, budget=10)
    items = ctx.sample(3)
    ctx.run_pair(items)
    assert ctx.calls == 6 and ctx.calls_left == 4 and ctx.pairs_left(99) == 2
    ctx.run("candidate", items)
    with pytest.raises(BudgetExceeded):
        ctx.run("candidate", ctx.sample(2))
    assert ctx.calls == 9                                    # a refused request costs nothing
    with pytest.raises(ValueError):
        ctx.run("truth", items)


def test_the_context_does_not_expose_the_truth():
    ctx = scenario().context("t", 0.05)
    public = [n for n in dir(ctx) if not n.startswith("_")]
    assert set(public) == {"alpha", "budget", "calls", "calls_left", "items", "language_of", "languages", "pairs_left",
                           "release_index", "rng", "run", "run_pair", "sample", "suite", "task_of", "traffic", "weight"}


def test_gates_never_see_truth_runs():
    w = load_world("ours")
    for kind in ("release", "unchanged"):
        sc = scenario(kind)
        base, cand = set(sc.runs["baseline"]), set(sc.runs["candidate"])
        assert not (base | cand) & set(w.pools.select)
        if kind == "release":
            assert not (base | cand) & set(w.pools.truth)
        else:                                               # two arms of one model: as if collected separately
            assert not base & cand and len(base) == len(cand) == len(w.pools.gate)


def test_samples_follow_the_traffic():
    ctx = scenario().context("t", 0.05)
    lang = ctx.language_of(ctx.sample(40000))
    share = np.bincount(lang, minlength=5) / 40000
    assert np.allclose(share, [ctx.traffic[l] for l in ctx.languages], atol=0.01)
    assert (ctx.language_of(ctx.sample(50, "sw")) == ctx.languages.index("sw")).all()
    assert ctx.weight(ctx.items()).sum() == pytest.approx(1)


def test_stratified_units_are_unbiased_for_the_traffic_mean():
    ctx = scenario().context("t", 0.05)
    value = np.random.default_rng(0).random(len(ctx.items()) + 2000)
    items, _, w = stratified_units(ctx, 200000, 0.15)
    assert (w * value[items]).mean() == pytest.approx(float(ctx.weight(ctx.items()) @ value[ctx.items()]), abs=0.01)
    q = floor_allocation({"en": 0.8, "sw": 0.2}, ("en", "sw"), 0.5)
    assert q.sum() == pytest.approx(1) and q[1] == pytest.approx(0.5 / 1.3)


def test_suites_hold_what_their_names_say():
    sc = scenario()
    fixed, unfixed = sc.suite("fixed"), sc.suite("unfixed")
    assert not fixed.recorded.any() and unfixed.recorded.all()
    assert len(np.unique(fixed.items)) == len(fixed) <= 300
    assert sc.setup_calls["fixed"] >= len(fixed)


# ------------------------------------------------------------------------------------------ gates
@pytest.mark.parametrize("name", REFERENCE)
@pytest.mark.parametrize("budget", [2, 50, 333, 1000])
def test_reference_gates_respect_every_budget(name, budget):
    repeats = {"params": {"repeats": 3}} if name in ("replay", "language+recurrence", "stratified") and budget % 2 else {}
    _, gate = make_gate({"gate": name, **repeats})
    for kind in ("release", "unchanged"):
        ctx = scenario(kind).context(name, 0.05, budget)
        gate.decide(ctx)
        assert ctx.calls <= budget


def test_results_do_not_depend_on_the_other_gates_or_on_the_number_of_processes():
    s = dict(datasets=("mgsm",), n_release=3, n_unchanged=2, seed=5)
    plan = [{"traffic": "english-80", "budgets": [100, 1000]}]
    alone = run_decisions(Settings(gates=["replay"], jobs=1, **s), plan, log=lambda *_: None)
    many = run_decisions(Settings(gates=["stratified", "replay", "representative"], jobs=4, **s), plan, log=lambda *_: None)
    pd.testing.assert_frame_equal(alone, many[many.gate == "replay"].reset_index(drop=True))


def test_a_gate_from_a_file_runs_next_to_the_reference_gates(tmp_path):
    f = tmp_path / "mine.py"
    f.write_text("from replaygate.benchmark import Gate\n"
                 "class Mine(Gate):\n    name = 'mine'\n    def __init__(self, tol=0.5):\n        self.tol = tol\n"
                 "    def decide(self, ctx):\n        b, c = ctx.run_pair(ctx.sample(ctx.pairs_left(10)))\n"
                 "        return c.mean() - b.mean() > self.tol\n"
                 "class NotAGate:\n    pass\n")
    label, gate = make_gate({"gate": f"{f}:Mine", "label": "mine at 0.2", "params": {"tol": 0.2}})
    assert label == "mine at 0.2" and gate.tol == 0.2 and isinstance(gate, Gate)
    r = _decision_chunk(Settings(gates=[], n_release=2), "mgsm", "english-80", "release", 0, (40,), [f"{f}:Mine"])
    assert r[0]["gate"] == "mine" and r[0]["calls"] == 40
    with pytest.raises(TypeError):
        make_gate(f"{f}:NotAGate")
    with pytest.raises(KeyError, match="unknown gate"):
        make_gate("no-such-gate")


@pytest.mark.parametrize("page", ["README.md", "docs/BENCHMARK.md"])
def test_the_gate_shown_in_the_documentation_runs(tmp_path, page):
    blocks = [b.split("```")[0] for b in (ROOT / page).read_text().split("```python\n")[1:]]
    code = textwrap.dedent(next(b for b in blocks if "class MyGate" in b))
    (tmp_path / "shown.py").write_text(code)
    label, gate = make_gate(f"{tmp_path / 'shown.py'}:MyGate")
    ctx = scenario().context(label, 0.05, 300)
    assert isinstance(gate.decide(ctx), (bool, np.bool_, Decision)) and 0 < ctx.calls <= 300


def test_the_table_in_the_readme_matches_the_results():
    table = (ROOT / "reproduction/generated/readme_table.md").read_text()
    assert table in (ROOT / "README.md").read_text()                        # the README shows the generated table, unchanged
    head, _, *shown = [[c.strip(" *") for c in l.strip("|\n ").split("|")] for l in table.splitlines()]
    read = lambda f: pd.read_csv(ROOT / f).query("traffic == 'english-80'").set_index(["gate", "budget"])  # noqa: E731
    reference, submitted = read("results/benchmark/scores.csv"), pd.concat(read(f"results/gates/{g}/scores.csv") for g in ("replay_check", "fixed_questions", "early_stopping"))
    listed = sorted(name.split(" (")[0] for name, *_ in shown)              # 13 reference gates and the three gates of the case study
    assert head[0] == "Gate" and len(shown) == 16 and listed == sorted([*reference.index.unique("gate"), *submitted.index.unique("gate")])
    for name, *cells in shown:
        s, gate = (submitted if name.endswith("(submitted)") else reference), name.split(" (")[0]
        want = [s.loc[(gate, b), "decision_error"] for b in (250, 1000, 4000)] + [s.loc[(gate, 4000), c] for c in ("decision_error_certified", "shipped_harm", "blocked_harmless", "false_block")]
        assert cells == [f"{100 * w:.1f}" for w in want], name
        assert all((s.loc[(gate, b), "false_block_lo"] > 0.05) == name.endswith("(not valid)") for b in (250, 1000, 4000)), name


def test_the_examples_in_the_documentation_load():
    for f in sorted((ROOT / "examples").glob("*.py")):
        names = [l.split("class ")[1].split("(")[0] for l in f.read_text().splitlines() if l.startswith("class ")]
        for n in names:
            _, gate = make_gate(f"{f}:{n}")
            for b in (50, 1000):
                ctx = scenario().context("example", 0.05, b)
                assert isinstance(gate.decide(ctx), (bool, np.bool_, Decision)) and ctx.calls <= b


# ------------------------------------------------------------------------------------------ scores
def test_scores_on_a_small_example_worked_out_by_hand():
    lab = pd.DataFrame([
        {"dataset": "a", "pair": "x->c1", "candidate": "c1", "d_pop": 0.05, "d_en": 0.05, "d_es": 0.10, "d_sw": 0.03,
         "c_es": "regression", "c_sw": "uncertain"},
        {"dataset": "a", "pair": "x->c2", "candidate": "c2", "d_pop": 0.0, "d_en": 0.0, "d_es": 0.00, "d_sw": 0.04,
         "c_es": "absence", "c_sw": "regression"},
        {"dataset": "a", "pair": "x->c3", "candidate": "c3", "d_pop": -0.01, "d_en": 0.0, "d_es": 0.0, "d_sw": 0.0,
         "c_es": "absence", "c_sw": "absence"}])
    dec = pd.DataFrame([{"traffic": "t", "dataset": "a", "kind": "release", "pair": p, "gate": "g", "budget": 100, "n": 10,
                         "blocks": b, "calls": 90.0, "max_calls": 100} for p, b in (("x->c1", 8), ("x->c2", 4), ("x->c3", 1))] +
                       [{"traffic": "t", "dataset": "a", "kind": "unchanged", "pair": "x", "gate": "g", "budget": 100, "n": 50,
                         "blocks": 2, "calls": 90.0, "max_calls": 100}])
    r = score_table(dec, {"t": lab}, n_boot=50).iloc[0]
    assert r.false_block == pytest.approx(0.04)
    assert r.shipped_harm == pytest.approx((0.2 + 0.6) / 2) and r.blocked_harmless == pytest.approx(0.1)
    assert r.decision_error == r.decision_error_certified == pytest.approx((0.4 + 0.1) / 2)     # all three classes are certain
    assert r.miss_es == pytest.approx(0.2) and r.miss_sw == pytest.approx((0.2 + 0.6) / 2)
    assert r.miss_nonen == pytest.approx((0.2 + 0.4) / 2) and r.miss_worst == pytest.approx(0.4)
    assert r.miss_certified == pytest.approx((0.2 + 0.6) / 2)
    assert r.shipped_hidden == r.shipped_hidden_certified == pytest.approx(0.6)      # only c2 hurts Swahili alone
    assert r.miss_nonen_lo <= r.miss_nonen <= r.miss_nonen_hi


def test_mixups_on_a_small_example_worked_out_by_hand():
    lab = pd.DataFrame([{"dataset": "a", "pair": "x->c1", "candidate": "c1", "d_pop": 0.05, "d_en": 0.05, "d_es": 0.10},
                        {"dataset": "a", "pair": "x->c2", "candidate": "c2", "d_pop": -0.05, "d_en": 0.0, "d_es": 0.0}])
    row = lambda gate, level, kind, pair, blocks: {"gate": gate, "budget": 100, "alpha": level, "kind": kind, "dataset": "a",  # noqa: E731
                                                   "pair": pair, "n": 10, "blocks": blocks}
    dec = pd.DataFrame([row("test", a, k, p, b) for a, *x in ((0.05, 2, 0, 0), (0.5, 6, 5, 1))
                        for (k, p), b in zip((("release", "x->c1"), ("release", "x->c2"), ("unchanged", "x")), x)] +
                       [row("rule", 0.05, "release", "x->c1", 7), row("rule", 0.05, "release", "x->c2", 4), row("rule", 0.05, "unchanged", "x", 1)])
    curve, sep = level_tables(dec, lab, n_boot=20)
    sep = sep.set_index("gate")
    # harmful releases that ship against harmless ones that are blocked: (0, 1), (0, 0.8), (0.5, 0.4), (1, 0)
    assert sep.loc["test", "mixup_harmless"] == pytest.approx(0.5 * 1.2 / 2 + 0.5 * 0.4 / 2)
    assert sep.loc["test", "mixup_unchanged"] == pytest.approx(0.1 * 1.2 / 2 + 0.9 * 0.4 / 2)
    assert sep.loc["rule", "mixup_harmless"] == pytest.approx((0.3 + 0.4) / 2)     # one point: the area is the decision error
    assert len(curve) == 3


def test_a_higher_error_level_only_adds_blocks():
    names = ["replay", "representative", "balanced", "per-language", "language+recurrence", "stratified"]
    s = Settings(gates=[*names, "sample-drop"], n_levels=4)
    levels = (0.001, 0.05, 0.3, 0.9)
    d = pd.DataFrame(_decision_chunk(s, "ours", "english-80", "release", 1, (250, 1000), s.gates, levels))
    for (g, b), x in d.groupby(["gate", "budget"]):
        assert list(x["alpha"]) == (list(levels) if g in names else [levels[0]])        # a rule without a test runs once
        assert (np.diff(x["blocks"]) >= 0).all(), g


def test_no_candidate_is_judged_by_a_suite_of_its_own_bugs():
    own = 0
    for ds in DATASETS:
        w = load_world(ds)
        for r in releases(w, "release"):
            src, families = suite_sources(w, r), [c["family"] for c in w.bank.configs]
            assert r.cand not in src and r.base not in src
            if suite_sources(w, r, returns=True) == [r.cand]:
                own += 1
                assert len(src) > 1 and all(families[c] != families[r.base] for c in src)
            else:
                assert len(src) == 1 and src == suite_sources(w, r, returns=True)
    assert own == 20


def test_labels_follow_from_the_open_table():
    """The reference estimates, computed in another way: from the released parquet file and not from the banks."""
    pytest.importorskip("pyarrow")
    pairs = pd.read_csv(ROOT / "data/tables/release_pairs.csv").set_index(["dataset", "pair"])
    items = pd.read_csv(ROOT / "data/tables/items.csv").query("used").set_index(["dataset", "item_id"])
    out = pd.read_parquet(ROOT / "data/tables/outcomes.parquet").query("pool == 'truth'")
    rate = out.astype({"dataset": str, "configuration": str, "item_id": str}).groupby(["dataset", "item_id", "configuration"])["wrong"].mean().unstack()
    rate = rate.join(items[["language", "traffic_weight"]], how="inner")
    lab = load_labels().set_index(["dataset", "pair"])
    for (ds, pair), r in lab.iterrows():
        x, (base, cand) = rate.loc[ds], pair.split("->")
        d, w = x[cand] - x[base], x["traffic_weight"]
        want = {"d_pop": (d * w).sum() / w.sum()} | {f"d_{l}": (d[i] * w[i]).sum() / w[i].sum() for l, i in x.groupby("language").groups.items()}
        for q, v in want.items():
            assert r[q] == pytest.approx(v, abs=1e-9) and pairs.loc[(ds, pair), q] == pytest.approx(v, abs=1e-6), (ds, pair, q)
        assert r["harmful"] == (want.pop("d_pop") > 0.01 or max(want.values()) > 0.02)


def test_labels_are_close_to_those_of_the_study():
    """The study used an earlier grader, so its labels differ a little; the pools, weights and items are the same."""
    new = load_labels(("ours",)).set_index("pair")
    old = pd.read_csv(ROOT / "results/matched/ours/truth.csv").query("mode == 't'").set_index("pair").reindex(new.index)
    assert (new["d_pop"] - old["d_pop"]).abs().max() < 0.012 and new["d_pop"].corr(old["d_pop"]) > 0.99


def test_traffic_changes_the_overall_label_but_not_the_language_labels():
    a, b = load_labels(("ours",), 0.8), load_labels(("ours",), 0.2)
    assert np.allclose(a["d_sw"], b["d_sw"]) and not np.allclose(a["d_pop"], b["d_pop"])
    assert sum(traffic_mix(0.2).values()) == pytest.approx(1) and traffic_mix(0.8)["sw"] == pytest.approx(0.02)


def test_the_reference_gates_reproduce_the_published_comparison():
    """Same releases, new code: miss rates on our benchmark against results/calibration/CL_breakdown.csv. In the study the
    bugs always come from the earlier release, even if the candidate is that release (returns=True)."""
    old = pd.read_csv(ROOT / "results/calibration/CL_breakdown.csv").query("by == 'dataset' and key == 'ours'").set_index("gate")
    lab = {"english-80": load_labels(("ours",))}
    for gates, alpha, names in ((["replay", "representative"], 0.05, ("G2_fixed", "G3_clustered")),
                                (["language+recurrence", "stratified"], 0.025, ("lang+rec_clustered", "G4_clustered"))):
        s = Settings(gates=gates, datasets=("ours",), alpha=alpha, n_release=60, n_unchanged=2, jobs=4)
        plan, quiet = [{"traffic": "english-80", "budgets": [None]}], lambda *_: None
        back = run_decisions(replace(s, returns=True), plan, log=quiet)
        d = run_decisions(s, plan, log=quiet)
        assert set(back["change"]) == {"model_size"} and len(back) == 4 * len(gates)
        d = pd.concat([d[~d["pair"].isin(back["pair"])], back])
        new = score_table(d, lab, n_boot=10).set_index("gate")
        for g, o in zip(gates, names):
            assert abs(new.loc[g, "miss_nonen"] - old.loc[o, "nonen_miss"]) < 0.04, (g, new.loc[g, "miss_nonen"], old.loc[o, "nonen_miss"])


def test_development_histories_are_close_to_the_published_labels():
    """The study used an earlier grader. One proposal is now a regression, in Hindi, and was not then."""
    old = pd.read_csv(ROOT / "results/sequential/R4_proposals.csv").set_index("proposal")
    changed = []
    for model in ("qwen3", "llama31"):
        h = History(model)
        for k, v in enumerate(h.versions):
            if v in old.index:
                parent = h.versions.index(old.loc[v, "parent"])
                assert h.data.delta(k, parent)["d_pop"] == pytest.approx(old.loc[v, "d_pop"], abs=0.003)
                changed += [v] if h.data.is_regression(k, parent) != old.loc[v, "regression_vs_parent"] else []
    assert changed == ["r4-llama31-p3"]


def test_separately_collected_runs_replace_only_what_gates_see():
    from replaygate.benchmark.world import load_fresh_world
    w, f = load_world("ours"), load_fresh_world()
    assert f.f.shape[2] == w.f.shape[2] + 3 and list(f.pools.gate) == [12, 13, 14] and list(w.pools.gate) == [2, 3, 4]
    r = releases(w, "release")[1]
    assert f.d_pop(r.cand, r.base) == w.d_pop(r.cand, r.base)
    sc = Scenario(f, releases(f, "unchanged")[0], [1, 2, 3])
    assert set(sc.runs["candidate"]) == {12, 13, 14} and max(sc.runs["baseline"]) < 12
    assert not set(sc.runs["baseline"]) & set(w.pools.select)


def own_bank(folder, name="mine", languages=("en", "es", "sw"), runs=8):
    """A small bank of three made-up models: the second fails more often, the third only in the last language."""
    from replaygate.bank.store import Bank
    rng = np.random.default_rng(1)
    items = pd.DataFrame([{"item_id": f"{l}{i}", "case_id": f"c{i}", "task": "quiz", "invariant": "quiz", "language": l,
                           "paraphrase": 0, "answer_type": "choice", "validated": None} for l in languages for i in range(60)])
    p = np.repeat(rng.beta(1, 3, size=(1, len(items))), 3, axis=0)
    p[1] = np.minimum(1, p[1] + 0.25)
    p[2] = np.where(items["language"] == languages[-1], np.minimum(1, p[2] + 0.4), p[2])
    f = (rng.random((3, len(items), runs)) < p[:, :, None]).astype(np.uint8)
    names = ["old", "worse", "worse-in-one"]
    bank = Bank(items, [{"name": n, "mechanism": None if n == "old" else "model_swap"} for n in names],
                [{"name": "g", "baseline": "old", "candidates": names[1:]}], {"t": f}, {"t": np.ones_like(f)}, {"t": 0.7})
    path = folder / f"{name}.npz"
    bank.save(path)
    return str(path)


def test_your_own_bank_runs_like_the_released_ones(tmp_path):
    bank = own_bank(tmp_path)
    s = Settings(gates=["replay", "per-language"], datasets=(bank,), n_release=5, n_unchanged=5, jobs=1)
    d = run_decisions(s, [{"traffic": "english-80", "budgets": [2000]}], log=lambda *_: None)
    assert set(d["dataset"]) == {"mine"} and set(d["pair"]) == {"old", "worse", "worse-in-one", "old->worse", "old->worse-in-one"}
    lab = load_labels((bank,)).set_index("pair")
    assert lab.loc["old->worse-in-one", "d_sw"] > 0.2 > 0.1 > abs(lab.loc["old->worse-in-one", "d_es"])
    t = score_table(d, {"english-80": lab.reset_index()}, n_boot=20).set_index("gate")
    assert t.loc["per-language", "miss_nonen"] < 0.5 and np.isnan(t.loc["per-language", "miss_certified"])
    # with only four runs per item, an unchanged model still gets two disjoint arms of the same size
    w = load_world(own_bank(tmp_path, "short", runs=4))
    sc = Scenario(w, releases(w, "unchanged")[0], [1])
    assert len(sc.runs["baseline"]) == len(sc.runs["candidate"]) > 0 and not set(sc.runs["baseline"]) & set(sc.runs["candidate"])


def test_a_language_without_a_traffic_share_is_an_error_not_a_blind_spot(tmp_path):
    bank = own_bank(tmp_path, languages=("en", "te"))
    with pytest.raises(ValueError, match="no traffic share for te"):
        load_labels((bank,))
    lab = load_labels((bank,), {"en": 0.9, "te": 0.1}).set_index("pair")
    assert lab.loc["old->worse-in-one", "d_te"] > 0.2 and lab.loc["old->worse-in-one", "harmful"]
    sc = Scorer(lab.reset_index(), n_boot=0)
    assert sc.draws(np.array([1.0, 0.0]))["miss_te"][0] == pytest.approx(0.5)


def test_banks_that_cannot_be_used_are_refused(tmp_path):
    with pytest.raises(ValueError, match="fewer than 3 sampled runs"):
        load_world(own_bank(tmp_path, runs=2))
    with pytest.raises(ValueError, match="name of a released bank"):
        load_world(own_bank(tmp_path, "xquad"))


@pytest.mark.parametrize("command", [["replaygate", "benchmark"], ["replaygate.benchmark"]])
def test_the_command_line_writes_a_leaderboard_with_your_gate(tmp_path, command):
    import subprocess
    import sys
    cfg = json.loads((ROOT / "configs/benchmark/default.json").read_text())
    cfg.update(datasets=["xquad"], replicates={"unchanged": 2, "release": 2, "levels": 2, "sequences": 2})
    cfg["releases"]["budgets"] = cfg["levels"]["budgets"] = [250]
    (tmp_path / "c.json").write_text(json.dumps(cfg))
    base = [sys.executable, "-m", *command, "--config", str(tmp_path / "c.json"), "--jobs", "2", "--out", str(tmp_path / "out")]
    r = subprocess.run([*base, "--gate", "examples/simple_gate.py:SimpleGate"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    board = (tmp_path / "out/leaderboard.md").read_text()
    assert "simple-gate (yours)" in board and "| replay x3 |" in board
    assert "simple-gate (yours) minus " in board and "16 harmful and 6 harmless transitions" in board
    d = pd.read_csv(tmp_path / "out/differences.csv")
    assert set(d["first"]) == {"simple-gate"} and len(d["second"].unique()) == 13 and set(d["first_budget"]) == {250}
    s = pd.read_csv(tmp_path / "out/scores.csv").query("traffic == 'english-80'").iloc[0]
    x = d[(d["second"] == "always-ship") & (d["score"] == "decision_error")].iloc[0]
    assert x["diff"] == pytest.approx(s["decision_error"] - 0.5, abs=1e-5) and x["lo"] <= x["diff"] <= x["hi"]
    # a second run with fewer tracks leaves nothing of the first one behind
    r = subprocess.run([*base, "--gate", "examples/simple_gate.py:SimpleGate", "--tracks", "releases"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    run = json.loads((tmp_path / "out/run.json").read_text())
    assert run["tracks"] == ["releases"] and run["datasets"] == ["xquad"]
    assert {f.name for f in (tmp_path / "out").iterdir()} == {"releases.csv", "decisions.csv", "scores.csv", "differences.csv", "leaderboard.md", "run.json"}
    r = subprocess.run([*base, "--gate", "no-such-gate"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode != 0 and r.stderr.startswith("error: unknown gate")


def test_the_default_configuration_names_only_registered_gates():
    cfg = json.loads((ROOT / "configs/benchmark/default.json").read_text())
    names = [make_gate(g)[0] for g in cfg["gates"]]
    assert names == REFERENCE[:7] + ["replay x3"] + REFERENCE[7:] and set(REFERENCE) <= set(REGISTRY)


def test_the_balanced_test_set_has_distinct_items_and_equal_language_shares():
    seen = {}

    class Spy(GateContext):
        def run(self, version, items):
            seen[version] = np.asarray(items)
            return super().run(version, items)

    gate = make_gate("balanced")[1]
    for budget, n in ((1000, 500), (100000, 1667)):           # 1,667 items: the whole dataset, each item once
        ctx = scenario().context("b", 0.05, budget)
        ctx.__class__ = Spy
        gate.decide(ctx)
        assert ctx.calls == 2 * n and (seen["baseline"] == seen["candidate"]).all()
        assert len(np.unique(seen["baseline"])) == n
        if n == 500:
            assert (np.bincount(ctx.language_of(seen["baseline"])) == 100).all()


def test_the_harm_check_can_only_remove_blocks():
    spec = lambda check: {"gate": str(ROOT / "examples/replay_check.py") + ":ReplayCheck", "params": {"check": check}}  # noqa: E731
    (_, with_check), (_, without) = make_gate(spec(True)), make_gate(spec(False))
    reasons = set()
    for index in range(8):
        for rep in range(4):
            a, b = (g.decide(scenario(index=index, rep=rep, dataset="belebele").context("c", 0.05, 1000)) for g in (with_check, without))
            assert b.block or not a.block
            reasons.add(a.reason)
    assert "replay alarm without measured harm" in reasons and "replay alarm and measured harm" in reasons


def test_repeats_use_the_budget_they_are_given():
    sc = scenario()
    n = len(sc.suite("fixed"))
    gate = make_gate({"gate": "replay", "params": {"repeats": 3}})[1]
    for budget, runs in ((2 * n, 1), (4 * n, 2), (6 * n, 3), (20 * n, 3), (None, 3)):
        ctx = sc.context("r", 0.05, budget)
        gate.decide(ctx)
        assert ctx.calls == 2 * n * runs
    hybrid = make_gate({"gate": "language+recurrence", "params": {"repeats": 3, "suite_share": 1.0}})[1]
    ctx = sc.context("h", 0.0, 10 * n)                        # alpha 0: nothing blocks early, so every part runs
    hybrid.decide(ctx)
    assert ctx.calls == 10 * n


def bad_of(lab, eps, eps_lang):
    return ((lab["d_pop"] > eps) | (lab[["d_en", "d_es", "d_zh", "d_hi", "d_sw"]].max(axis=1) > eps_lang)).tolist()


def test_reference_gates_are_scored_on_the_datasets_and_thresholds_of_the_run():
    from replaygate.benchmark.main import reference_results, true_changes
    ref, s = ROOT / "results/benchmark", Settings(gates=[])
    stored = pd.read_csv(ref / "scores.csv")
    again, sep, _ = reference_results(ref, s, {}, "english-80", [250])
    assert again.equals(stored) and sep is not None                          # the settings of the stored run: read as they are
    few = Settings(gates=[], datasets=("belebele", "xquad"), eps=0.03, eps_lang=0.05)
    lab = true_changes(few, "english-80")
    part, sep, used = reference_results(ref, few, {"english-80": lab}, "english-80", [250])
    dec = pd.read_csv(ref / "decisions.csv").query("dataset in ('belebele', 'xquad') and kind == 'release' and traffic == 'english-80'")
    x = dec[(dec["gate"] == "replay") & (dec["budget"] == 1000)].merge(lab, on=["dataset", "pair"])
    bad = (x["d_pop"] > 0.03) | (x[["d_en", "d_es", "d_zh", "d_hi", "d_sw"]].max(axis=1) > 0.05)
    rate = x["blocks"] / x["n"]
    got = part.set_index(["gate", "budget"]).loc[("replay", 1000)]
    assert got["shipped_harm"] == pytest.approx(1 - rate[bad].mean()) and got["blocked_harmless"] == pytest.approx(rate[~bad].mean())
    assert sep is None and np.isnan(got["decision_error_certified"])         # certain classes exist for the default thresholds only
    assert set(used["dataset"]) == {"belebele", "xquad"} and lab["harmful"].tolist() == bad_of(lab, 0.03, 0.05)
    for other, traffic, budgets in ((Settings(gates=[], alpha=0.1), "english-80", [250]), (s, "english-70", [250]), (s, "english-80", [300])):
        assert reference_results(ref, other, {}, traffic, budgets) == (None, None, None)


def test_the_stored_scores_follow_from_the_stored_decisions():
    dec = pd.read_csv(ROOT / "results/benchmark/decisions.csv").query("traffic == 'english-80'")
    t = score_table(dec, {"english-80": load_labels()}).set_index(["gate", "budget"])
    old = pd.read_csv(ROOT / "results/benchmark/scores.csv").query("traffic == 'english-80'").set_index(["gate", "budget"])
    for c in ("false_block", "decision_error", "decision_error_lo", "decision_error_hi", "miss_nonen", "shipped_hidden"):
        assert np.allclose(t[c], old[c].reindex(t.index), atol=1e-5), c


def test_the_history_labels_follow_the_thresholds():
    from replaygate.benchmark.runner import _history_chunk
    strict, loose = (pd.DataFrame(_history_chunk(Settings(gates=[], n_sequences=1, eps=e, eps_lang=l), "llama31", "always-ship", False))
                     for e, l in ((0.01, 0.02), (0.5, 0.5)))
    assert strict["harmful"].sum() == 4 and not loose["harmful"].any()


def test_only_the_plain_command_writes_to_the_reference_results(tmp_path):
    import argparse
    import shutil

    from replaygate.benchmark.main import add_arguments, output_folder
    p = argparse.ArgumentParser()
    add_arguments(p)
    where = lambda *x: output_folder(p.parse_args(x)).name  # noqa: E731
    copy = shutil.copy(ROOT / "configs/benchmark/default.json", tmp_path / "mine.json")
    assert where() == where("--jobs", "4") == "benchmark"
    for x in (("--config", str(copy)), ("--quick",), ("--tracks", "releases"), ("--strict-grading",), ("--gate", "a.py:B"), ("--bank", "b.npz")):
        assert where(*x) == "benchmark_custom", x
    assert where("--out", str(tmp_path / "x")) == "x"


def test_a_later_stage_can_ask_for_new_items_and_for_languages_by_code_or_position():
    ctx = scenario().context("t", 0.05, None)
    first = ctx.sample(50)
    assert not set(ctx.sample(500, exclude=first)) & set(first)
    j = ctx.languages.index("sw")
    assert np.array_equal(ctx.items("sw"), ctx.items(j)) and set(ctx.language_of(ctx.sample(20, j))) == {j}
    assert len(ctx.sample(5, "sw", exclude=ctx.items("sw"))) == 0
    for wrong in ("te", 7):
        with pytest.raises(ValueError, match="no language"):
            ctx.sample(3, wrong)


def test_the_settings_and_snippets_in_the_guide_work(tmp_path, monkeypatch):
    text = (ROOT / "docs/BENCHMARK.md").read_text()
    blocks = [textwrap.dedent(b.split("```")[0]) for b in text.split("```python\n")[1:]]
    blocks = [b if b.startswith(("from", "import", "#")) else textwrap.dedent("   " + b) for b in blocks]
    gate = next(b for b in blocks if "class MyGate" in b)
    (tmp_path / "my_gate.py").write_text(gate)
    monkeypatch.chdir(tmp_path)
    monkeypatch.syspath_prepend(str(tmp_path))
    shown = json.loads("{" + text.split("```json\n")[1].split("```")[0] + "}")["gates"]
    made = dict(make_gate(g) for g in shown)
    assert set(made) == {"replay", "my gate", "my gate, strict"} and made["my gate, strict"].strictness == 0.2
    exec(compile(next(b for b in blocks if "from my_gate import MyGate" in b), "single decision", "exec"), {})
    d = run_decisions(Settings(gates=shown[1:], n_release=1, n_unchanged=1, jobs=8, traffic={"english-60": 0.6}),
                      [{"traffic": "english-60", "budgets": [1000, 4000]}], log=lambda *_: None)
    (tmp_path / "results/benchmark_custom").mkdir(parents=True)
    d.to_csv(tmp_path / "results/benchmark_custom/decisions.csv", index=False)
    exec(compile(next(b for b in blocks if "import differences" in b), "differences", "exec"), {})


def test_every_column_of_the_result_files_is_explained_in_the_guide():
    text = (ROOT / "docs/BENCHMARK.md").read_text()
    known = {"dataset", "traffic", "gate", "budget", "alpha", "model", "candidate", "baseline", "first", "second", "first_budget",
             "second_budget", "score", "lo", "hi", "sequences", "calls"}
    for f in ("releases", "decisions", "scores", "differences", "tradeoff", "separation", "sequences", "histories", "histories_by_proposal"):
        for c in pd.read_csv(ROOT / f"results/benchmark/{f}.csv", nrows=1).columns:
            if c[:2] in ("d_", "c_"):                              # changes and their classes, one column per language
                continue
            c = c[:-3] if c.endswith(("_lo", "_hi")) and c != "miss_hi" else c       # miss_hi: Hindi
            assert c in known or f"`{c}`" in text, (f, c)
