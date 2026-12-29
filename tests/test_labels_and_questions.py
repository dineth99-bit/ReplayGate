"""How far the labels and the questions of the benchmark carry: certain labels, noise of the labels, repeated responses and
questions that a gate never saw. Also the options that rebuild the banks, and the tables of docs/BENCHMARK.md."""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from replaygate.bank.store import Bank
from replaygate.benchmark.metrics import load_labels
from replaygate.benchmark.world import DATASETS, Scenario, half_of_questions, load_world, release_table, releases

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results/benchmark"


def script(path: str):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


labels, banks, fixed = (script(f) for f in ("experiments/benchmark/labels.py", "scripts/export_banks.py", "examples/fixed_questions.py"))


# ------------------------------------------------------------------------------------------ certain labels
def test_the_class_of_a_label_follows_from_its_interval():
    L = pd.read_csv(ROOT / "data/benchmark/labels.csv")
    limit = np.where(L["quantity"] == "d_pop", 0.01, 0.02)
    want = np.where(L["ci_low"] > limit, "regression", np.where(L["ci_high"] <= limit, "absence", "uncertain"))
    assert (L["class"] == want).all() and set(L["source"]) == {"items+runs bootstrap", "24 new runs"}
    new = pd.read_csv(RES / "label_check.csv").query("task != task").drop_duplicates(["dataset", "pair", "quantity"]).set_index(["dataset", "pair", "quantity"])
    x = L[L["source"] == "24 new runs"].set_index(["dataset", "pair", "quantity"])
    assert np.allclose(new.loc[x.index, "new_lo"], x["ci_low"], atol=1e-5) and np.allclose(new.loc[x.index, "new_hi"], x["ci_high"], atol=1e-5)


def test_the_estimates_of_the_certain_labels_are_those_of_the_benchmark():
    L = pd.read_csv(ROOT / "data/benchmark/labels.csv").pivot(index=["dataset", "pair"], columns="quantity", values="estimate")
    B = load_labels().set_index(["dataset", "pair"])
    for q in L.columns:
        assert np.allclose(L[q].reindex(B.index), B[q], atol=1e-9, equal_nan=True), q


def test_the_bootstrap_of_a_label_resamples_items_and_runs():
    rng = np.random.default_rng(0)
    a = np.zeros((40, 6))
    b = np.repeat([[1.0], [0.0]], 20, axis=0) * np.ones((40, 6))         # half of the items always fail in the second version
    d = labels.bootstrap(a, b, np.full(40, 1 / 40), [np.arange(40)], rng, 2000)
    assert d.mean() == pytest.approx(0.5, abs=0.01) and d.std() == pytest.approx(np.sqrt(0.25 / 40), rel=0.1)
    d = labels.bootstrap(a, b, np.full(40, 1 / 40), [np.arange(20), np.arange(20, 40)], rng, 50)
    assert np.allclose(d, 0.5)                                           # the size of every language and task stays fixed


# ------------------------------------------------------------------------------------------ questions that a gate never saw
def test_the_two_halves_share_no_question_and_keep_languages_together():
    for ds in DATASETS:
        items = load_world(ds).bank.items
        a, b = (half_of_questions(items, (0, side)) for side in (0, 1))
        assert (a ^ b).all() and not set(items["case_id"][a]) & set(items["case_id"][b])
        assert abs(items["case_id"][a].nunique() - items["case_id"][b].nunique()) <= 1
        assert not (a == half_of_questions(items, (1, 0))).all()                          # another split
        assert (a == half_of_questions(items, (0, 0))).all()                              # the same split again


def test_a_gate_on_one_half_sees_only_its_questions_and_the_label_follows_from_them():
    full, half = load_world("xquad"), load_world("xquad", half=(2, 1))
    assert set(half.items["item_id"]) < set(full.items["item_id"])
    assert set(half.items["case_id"]).isdisjoint(load_world("xquad", half=(2, 0)).items["case_id"])
    t = release_table(("xquad",), half=(2, 1)).set_index("pair")
    r = releases(half, "release")[0]
    names = [c["name"] for c in half.bank.configs]
    assert t.loc[f"{names[r.base]}->{names[r.cand]}", "d_pop"] == half.d_pop(r.cand, r.base) != full.d_pop(r.cand, r.base)


def test_the_gate_for_fixed_questions_keeps_its_budget_and_finds_a_clear_change():
    gate, w = fixed.FixedQuestions(), load_world("mgsm")
    t = release_table(("mgsm",)).set_index("pair")
    names = [c["name"] for c in w.bank.configs]
    worst = max(releases(w, "release"), key=lambda r: t.loc[f"{names[r.base]}->{names[r.cand]}", "d_pop"])
    same = releases(w, "unchanged")
    for b in (50, 250, 1000, 4000):
        ctx = Scenario(w, worst, [0]).context(gate.name, 0.05, b)
        d = gate.decide(ctx)
        assert 0 < ctx.calls <= b and (b < 1000 or d.block)
    blocked = [gate.decide(Scenario(w, r, [k]).context(gate.name, 0.05, 1000)).block for r in same for k in range(20)]
    assert np.mean(blocked) < 0.08


def test_the_scores_on_all_questions_agree_with_the_main_results():
    u = pd.read_csv(RES / "unseen_questions.csv").query("questions == 'all'").set_index(["gate", "budget"])
    s = pd.read_csv(RES / "scores.csv").query("traffic == 'english-80'").set_index(["gate", "budget"])
    x = [k for k in u.index if k in s.index]
    assert len(x) == 18 and (u.loc[x, "decision_error"] - s.loc[x, "decision_error"]).abs().max() < 0.012


# ------------------------------------------------------------------------------------------ the tables of the guide
def table(after: str) -> dict[str, list[str]]:
    lines = (ROOT / "docs/BENCHMARK.md").read_text(encoding="utf-8").split(after)[1].splitlines()
    k = next(i for i, l in enumerate(lines) if l.startswith("|"))
    rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines[k:lines.index("", k)]]
    return {r[0]: r[1:] for r in [rows[0], *rows[2:]]}


def test_the_guide_shows_the_stored_shares_of_repeated_responses():
    R = pd.read_csv(RES / "repeated_responses.csv").query("gate == 'stratified' and pool == 'stored'").set_index(["budget", "dataset"])["repeated"]
    t = table("return a response for the second time")
    assert t.pop("Calls per decision") == ["Ours", "Belebele", "Global-MMLU", "MGSM-Rev2", "XQuAD"]
    for b, cells in t.items():
        assert cells == [f"{100 * R[int(b.replace(',', '')), d]:.0f}%" for d in ("ours", "belebele", "global_mmlu", "mgsm", "xquad")], b
    stored = pd.read_csv(RES / "repeated_responses.csv").query("pool == 'stored'").groupby("dataset")["stored"].first()
    for d, n in stored.items():
        w = load_world(d)
        assert n == 2 * w.n * len(w.pools.gate)                         # two versions, all gate runs of all used items


def test_the_guide_shows_the_stored_scores_on_unseen_questions():
    U = pd.read_csv(RES / "unseen_questions.csv").set_index(["gate", "budget", "questions"])["decision_error"]
    t = table("### Questions that the gate never saw")
    t.pop("Gate")
    assert len(t) == 8
    for g, cells in t.items():
        assert cells == [f"{100 * U[g.split(' (')[0], b, q]:.1f}" for b in (250, 1000, 4000) for q in ("same", "unseen")], g


def test_the_documents_quote_the_stored_noise_of_the_labels():
    N = pd.read_csv(RES / "label_noise.csv").set_index("dataset")["harmful"]
    card = (ROOT / "data/DATA_CARD.md").read_text(encoding="utf-8")
    row = "| A configuration against itself is labelled harmful | " + " | ".join(f"{100 * N[d]:.0f}%" for d in ("ours", "belebele", "mgsm", "global_mmlu", "xquad", "all")) + " |"
    assert row in card


# ------------------------------------------------------------------------------------------ rebuilding the banks
def test_the_script_that_rebuilds_the_banks_uses_the_options_of_the_released_banks():
    for name, (_, items, configs, later) in banks.BANKS.items():
        for f in (f"bank_{name}.npz", f"bank_{name}_strict.npz"):
            m = Bank.load(ROOT / "data/banks" / f).manifest
            assert m["truth_only_from"] == {"t": later} and m["parser_versions"] == ["v3.0"], f
        assert (ROOT / f"data/items/{items}.jsonl").exists() and (ROOT / f"configs/{configs}.json").exists()
    meta = json.loads(bytes(np.load(ROOT / "data/banks/bank_validation.npz")["meta"]).decode())
    assert set(meta["configs"]) <= set(DATASETS)
