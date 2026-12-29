"""The gate that may stop early, the size of the production sample, the simulated error of a perfect gate, the harmless transitions,
the prompts of the prompt track and its uncertain labels, and other costs of the two errors."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from scipy.stats import binom

from replaygate.benchmark.metrics import load_labels
from replaygate.benchmark.world import DATASETS, Scenario, load_world, releases
from replaygate.models.configs import load_configs
from replaygate.stats import log_mixture_bf_worse
from replaygate.tasks.prompts import build_messages

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results/benchmark"


def script(path: str):
    spec = importlib.util.spec_from_file_location(Path(path).stem + "_script", ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def prompt_script(name: str):
    sys.path.insert(0, str(ROOT / "experiments/prompt_changes"))                 # its scripts import score.py
    try:
        return script(f"experiments/prompt_changes/{name}")
    finally:
        sys.path.pop(0)


early = script("examples/early_stopping.py")
scores = pd.read_csv(RES / "scores.csv").query("traffic == 'english-80'").set_index(["gate", "budget"])


# ------------------------------------------------------------------------------------------ early stopping
@pytest.mark.parametrize("n", [1, 7, 40, 200])
def test_the_expected_evidence_against_an_unchanged_model_is_one_and_smaller_against_a_better_one(n):
    k = np.arange(n + 1)
    e = np.array([np.exp(log_mixture_bf_worse(int(i), int(n - i))) for i in k])
    assert e @ binom.pmf(k, n, 0.5) == pytest.approx(1, abs=1e-6)
    assert e @ binom.pmf(k, n, 0.4) < 1


def test_the_evidence_exceeds_the_limit_at_any_look_in_at_most_five_percent_of_unchanged_sequences():
    rng, crossed = np.random.default_rng(0), 0
    for _ in range(1000):
        worse = np.cumsum(rng.random(200) < 0.5)
        crossed += any(log_mixture_bf_worse(int(w), int(i + 1 - w)) >= np.log(20) for i, w in enumerate(worse))
    assert crossed / 1000 <= 0.05


class Noted(Scenario):
    def draw(self, version, items, rng):
        self.requests.append((version, np.asarray(items)))
        return super().draw(version, items, rng)


def test_early_stopping_uses_every_question_once_keeps_its_budget_and_stops_on_a_clear_change():
    w = load_world("belebele")
    table = {r.name: r for r in releases(w, "release")}
    lab = load_labels(("belebele",)).set_index("pair")["d_pop"]
    calls = {}
    for name in (lab.idxmax(), lab.idxmin()):
        s = Noted(w, table[name], [0])
        s.requests = []
        ctx = s.context("early stopping", 0.05, 1000)
        decision = early.EarlyStopping().decide(ctx)
        calls[name] = ctx.calls
        items = np.concatenate([i for v, i in s.requests if v == "candidate"])
        assert len(set(items)) == len(items) and ctx.calls == 2 * len(items) <= 1000
        assert (decision if isinstance(decision, bool) else decision.block) == (name == lab.idxmax())
    assert calls[lab.idxmax()] < 500 and calls[lab.idxmin()] == 1000


def test_the_stored_price_of_early_stopping_follows_from_its_parts():
    t = pd.read_csv(RES / "early_stopping.csv").set_index(["gate", "budget"])
    for b in (250, 500, 1000, 2000, 4000):
        a, one, peek = (t.loc[(g, b)] for g in ("early stopping", "one look", "peeking"))
        assert a["minus_one_look"] == pytest.approx(a["decision_error"] - one["decision_error"], abs=2e-5)
        assert a["calls_harmful"] < one["calls_harmful"] and a["calls_unchanged"] <= one["calls_unchanged"]
        assert a["false_block_hi"] < 0.05 and one["false_block_hi"] < 0.05
        assert t.loc[("balanced", b), "decision_error"] == pytest.approx(scores.loc[("balanced", b), "decision_error"], abs=2e-5)
        assert b < 500 or peek["false_block_lo"] > 0.05           # looking again and again with an ordinary test is not valid


# ------------------------------------------------------------------------------------------ production volume, alarm, noise floor
def test_the_suite_from_4000_production_answers_gives_the_scores_of_the_leaderboard():
    v = pd.read_csv(RES / "production_volume.csv").set_index(["gate", "budget", "answers", "largest_suite"])
    for g in ("replay", "replay x3", "language+recurrence", "stratified"):
        for b in (250, 1000, 4000):
            assert v.loc[(g, b, 4000, 300), "decision_error"] == pytest.approx(scores.loc[(g, b), "decision_error"], abs=2e-5)
    tests = v.xs(("replay", 250), level=["gate", "budget"])["tests"]
    assert tests.is_monotonic_increasing and tests.iloc[0] < 30
    own = pd.read_csv(ROOT / "results/gates/replay_check/scores.csv").query("traffic == 'english-80'").set_index("budget")
    alarm = pd.read_csv(RES / "alarm.csv").set_index(["split", "alarm", "budget"])
    for b in (250, 1000, 4000):
        assert v.loc[("replay + check", b, 4000, 300), "decision_error"] == pytest.approx(own.loc[b, "decision_error"], abs=2e-5)
        assert alarm.loc[("released split", "past failures", b), "decision_error"] == pytest.approx(own.loc[b, "decision_error"], abs=2e-5)


def test_the_noise_floor_uses_runs_that_the_labels_do_not_use():
    f = pd.read_csv(RES / "noise_floor.csv").set_index("labels")
    assert f.loc["separate runs", "decision_error"] == pytest.approx((f.loc["separate runs", "shipped_harm"] + f.loc["separate runs", "blocked_harmless"]) / 2, abs=1e-5)
    floor, L, wrong = script("experiments/benchmark/noise_floor.py"), load_labels(), 0
    for ds in ("belebele", "xquad"):
        w = load_world(ds)
        other = np.setdiff1d(np.arange(w.f.shape[2]), w.pools.truth)
        assert not set(other) & set(w.pools.truth) and set(w.pools.gate) <= set(other)
        y = floor.harmful(w, w.f[:, :, w.pools.truth].mean(axis=2), releases(w, "release"))
        assert (y == L.loc[L["dataset"] == ds, "harmful"].to_numpy()).all()
        wrong += (floor.harmful(w, w.f[:, :, other].mean(axis=2), releases(w, "release")) != y).sum()
    assert wrong <= f.loc["separate runs", "different"]


def test_the_rates_of_the_harmless_transitions_agree_with_the_leaderboard():
    h, p = pd.read_csv(RES / "harmless.csv").set_index(["gate", "budget"]), pd.read_csv(RES / "harmless_pairs.csv")
    for g in ("replay", "stratified", "balanced"):
        for b in (250, 1000, 4000):
            x = p[(p["gate"] == g) & (p["budget"] == b)]["rate"]
            assert len(x) == 31 and x.mean() == pytest.approx(scores.loc[(g, b), "blocked_harmless"], abs=2e-5)
            assert h.loc[(g, b), "mean"] == pytest.approx(x.mean(), abs=2e-5) and h.loc[(g, b), "median"] == pytest.approx(x.median(), abs=2e-5)
    without = pd.read_csv(RES / "harmless_without.csv").set_index(["without", "gate", "budget"])
    assert without.loc[("none", "replay", 4000), "decision_error"] == pytest.approx(scores.loc[("replay", 4000), "decision_error"], abs=2e-5)
    assert without.loc[("qwen3-8b-bf16", "replay", 4000), ["transitions", "harmless"]].tolist() == [71, 19]


# ------------------------------------------------------------------------------------------ the prompt track
def test_the_frozen_files_of_the_prompt_track_are_unchanged():
    lines = [l.split() for l in (ROOT / "data/protocol/PROMPT_TRACK.sha256").read_text().splitlines() if l and not l.startswith("#")]
    assert len(lines) == 14
    for digest, name in lines:
        text = (ROOT / name).read_bytes()
        if name.endswith("PROMPT_TRACK.md"):                          # only the section on deviations may grow
            text = text[: text.index(b"## Deviations")] + b"## Deviations\n\nNone at the time of freezing.\n"
        assert hashlib.sha256(text).hexdigest() == digest, name


def test_the_new_prompts_change_only_the_instruction():
    doc = {c["name"]: c for c in load_configs(ROOT / "configs/prompt_track.json")["configs"]}
    items = [json.loads(l) for l in (ROOT / "data/items/belebele.jsonl").read_text(encoding="utf-8").splitlines()]
    text = lambda it, name: "\n".join(m["content"] for m in build_messages(it, doc[name]))  # noqa: E731
    for it in (next(i for i in items if i["language"] == l) for l in ("en", "es", "zh", "hi", "sw")):
        old, english, last, short = (text(it, "gemma3-12b-qat" + k) for k in ("", "-english", "-last", "-short"))
        assert (english == old) == (it["language"] == "en")
        assert sorted(last.split()) == sorted(old.split()) and last != old
        assert len(short) < len(old) and short.split("####")[1] in old
    groups = load_configs(ROOT / "configs/prompt_track.json")["groups"]
    assert [len(g["candidates"]) for g in groups] == [3, 3, 3]


def test_the_prompt_track_has_the_transitions_and_runs_of_its_protocol():
    names = {f"{m}-{k}" for m in ("qwen3-8b-bf16", "gemma3-12b-qat", "llama31-8b-q8d") for k in ("english", "last", "short")}
    pairs = []
    for ds in DATASETS:
        w = load_world(str(ROOT / f"data/banks/prompts_{ds}.npz"))
        assert not (w.f > 1).any() and w.f.shape[2] == load_world(ds).f.shape[2]                     # no response is missing
        assert [len(p) for p in (w.pools.select, w.pools.gate, w.pools.truth)] == ([2, 3, 7] if ds == "ours" else [2, 2, 6])
        pairs += [(ds, r.name) for r in releases(w, "release")]
    L = pd.read_csv(ROOT / "results/prompt_changes/labels.csv")
    assert len(pairs) == 45 and {p.split("->")[1] for _, p in pairs} == names
    assert {(d.removeprefix("prompts_"), p) for d, p in zip(L["dataset"], L["pair"])} == set(pairs)


def test_the_verdicts_on_the_predictions_follow_from_the_scores_and_the_protocol():
    P, S = (pd.read_csv(ROOT / f"results/prompt_changes/{f}.csv") for f in ("predictions", "scores"))
    S, sign = S.set_index(["gate", "budget"]), {1: -1, 2: -1, 3: -1, 4: 1, 5: 1}
    assert list(P["prediction"]) == [1, 2, 3, 3, 3, 4, 4, 4, 5]
    for r in P.itertuples():
        a, b = S.loc[(r.first, r.budget), r.score], S.loc[(r.second, r.budget), r.score]
        assert (r.first_value, r.second_value, r.difference) == pytest.approx((a, b, a - b), abs=2e-5)
        d, lo, hi = (sign[r.prediction] * x for x in (r.difference, r.lo, r.hi))
        assert r.verdict == ("not tested" if r.transitions < 5 else "does not hold" if d <= 0 else "clear" if min(lo, hi) > 0 else "holds")


def test_the_prompt_track_does_not_enter_the_main_scores():
    main = pd.read_csv(ROOT / "results/benchmark/decisions.csv", usecols=["dataset"])["dataset"].unique()
    assert set(main) == set(DATASETS) and not any(str(d).startswith("prompts") for d in main)


def test_the_comparisons_that_were_chosen_later_agree_with_the_scores_and_are_kept_apart():
    A, S = (pd.read_csv(ROOT / f"results/prompt_changes/{f}.csv") for f in ("after", "scores"))
    S = S.set_index(["gate", "budget"])["decision_error"]
    other = A[A["part"] == "comparison"]
    for r in other.itertuples():
        assert (r.first_value, r.second_value) == pytest.approx((S[(r.first, r.budget)], S[(r.second, r.budget)]), abs=2e-5)
    cut = A[A["part"] == "leave out"]
    assert len(other) + len(cut) == len(A) and set(cut["without"]) == {*DATASETS, "qwen3-8b-bf16", "gemma3-12b-qat", "llama31-8b-q8d"}
    assert (cut.groupby("without").size() == 9).all()


def test_the_lead_with_other_labels_is_the_difference_of_the_decision_errors():
    lc = prompt_script("label_changes.py")
    # two harmful and two harmless transitions; the first gate blocks 0.9, 0.5, 0.2, 0 and the second 0.6, 0.5, 0.1, 0.1:
    # errors ((0.1 + 0.5) / 2 + 0.2 / 2) / 2 = 0.2 and ((0.4 + 0.5) / 2 + 0.2 / 2) / 2 = 0.275
    d = np.array([0.9, 0.5, 0.2, 0.0]) - np.array([0.6, 0.5, 0.1, 0.1])
    h = np.array([[True, True, False, False], [True, True, True, False]])
    assert lc.lead(d, h) == pytest.approx([0.075, (0.4 / 3 + 0.1) / 2])       # third label wrong: (0.3 + 0 + 0.1) / 3 and a block less by 0.1


def test_the_stored_label_changes_agree_with_the_scores_and_with_a_direct_count():
    T, P = (pd.read_csv(ROOT / f"results/prompt_changes/{f}.csv") for f in ("label_changes", "predictions"))
    S = pd.read_csv(ROOT / "results/prompt_changes/scores.csv").set_index(["gate", "budget"])["decision_error"]
    C = pd.read_csv(ROOT / "results/prompt_changes/labels.csv")
    W = C.pivot(index=["dataset", "pair"], columns="quantity", values="class")
    E = C.pivot(index=["dataset", "pair"], columns="quantity", values="estimate")
    harm = pd.concat([E[q] > (0.01 if q == "d_pop" else 0.02) for q in E], axis=1).any(axis=1)
    sure = np.where(harm, (W == "regression").any(axis=1), ((W == "absence") | W.isna()).all(axis=1))
    assert (~sure).sum() == 32 and (sure & harm).sum() == 12 and (T["uncertain"] == 32).all() and (T["transitions"] == 45).all()
    D = pd.read_csv(ROOT / "results/prompt_changes/decisions.csv").query("kind == 'release' and budget == 4000")
    rate = (D.set_index(["dataset", "pair", "gate"])["blocks"] / D.set_index(["dataset", "pair", "gate"])["n"]).unstack().loc[harm.index]
    error = lambda x, h: ((1 - x[h]).mean() + x[~h].mean()) / 2  # noqa: E731
    for (g, k), x in T.groupby(["first", "second"]):
        assert x["lead"].to_numpy() == pytest.approx(S[(k, 4000)] - S[(g, 4000)], abs=2e-5)
        worst = x[x["part"] == "worst case"].set_index("changed")
        assert worst["sets"].tolist() == [32, 496, 4960] and worst["value"].is_monotonic_decreasing and worst["value"].iloc[0] < x["lead"].iloc[0]
        assert ((worst["value"] > 0) == (worst["not_positive"] == 0)).all()
        one = []                                                    # every single wrong label, counted without the script
        for i in np.flatnonzero(~sure):
            h = harm.to_numpy().copy()
            h[i] = ~h[i]
            one.append(error(rate[k].to_numpy(), h) - error(rate[g].to_numpy(), h))
        assert min(one) == pytest.approx(worst["value"].loc[1], abs=1e-5)
        new = x[x["part"] == "redrawn"].iloc[0]
        assert new["sets"] == 1000 and new["lo"] < new["value"] < new["hi"]
    guide = (ROOT / "docs/BENCHMARK.md").read_text(encoding="utf-8").split("points at 4,000 calls:\n")[1].strip().split("\n\n")[0].splitlines()[2:]
    assert len(guide) == 3
    for line, (_, x) in zip(guide, T.groupby(["first", "second"], sort=False)):
        v, new = [f"{100 * a:.1f}" for a in (x["lead"].iloc[0], *x[x["part"] == "worst case"]["value"])], x[x["part"] == "redrawn"].iloc[0]
        assert [c.strip() for c in line.split("|")[2:-1]] == [*v, f"{100 * new['value']:.1f} ({100 * new['lo']:.1f} to {100 * new['hi']:.1f})", f"{100 - new['not_positive'] / 10:.0f}%"]
    assert set(zip(P["first"], P["second"])) >= {("replay + check", "stratified"), ("fixed questions", "stratified")}


# ------------------------------------------------------------------------------------------ other costs of the two errors
def test_the_weighted_errors_of_the_submitted_gates_follow_from_their_scores():
    T, W = pd.read_csv(RES / "tuning_costs.csv"), pd.read_csv(RES / "weights.csv")
    assert set(T["gate"]) == {"replay + check", "fixed questions"} and not T.duplicated(["gate", "budget", "weight_harmful_shipped"]).any()
    best = W.groupby(["budget", "harmful_share"])["wrong"].min()
    for g, folder in (("replay + check", "replay_check"), ("fixed questions", "fixed_questions")):
        s = pd.read_csv(ROOT / f"results/gates/{folder}/scores.csv").query("traffic == 'english-80'").set_index("budget")
        for r in T[T["gate"] == g].itertuples():
            w = r.weight_harmful_shipped
            assert r.cost == pytest.approx(w * s.loc[r.budget, "shipped_harm"] + (1 - w) * s.loc[r.budget, "blocked_harmless"], abs=2e-5)
            assert r.best_reference_cost == pytest.approx(best[(r.budget, w)], abs=2e-5) and r.difference == pytest.approx(r.cost - r.best_reference_cost, abs=2e-5)
    t = T.set_index(["gate", "budget", "weight_harmful_shipped"])
    fixed, check = t.loc["fixed questions"], t.loc["replay + check"]
    assert (fixed.loc[4000, "cost"] < check.loc[4000, "cost"]).all() and (fixed.loc[4000, "difference"] < 0).all()      # lowest at every weight
    assert (fixed.loc[250, "difference"] > 0).all()                                                                     # and not at 250 calls


# ------------------------------------------------------------------------------------------ the documents
def test_the_new_tables_of_the_guide_match_the_results():
    guide = (ROOT / "docs/BENCHMARK.md").read_text(encoding="utf-8")
    cells = lambda after: [[c.strip() for c in l.strip().split("|")[1:-1]] for l in guide.split(after)[1].strip().split("\n\n")[0].splitlines()[2:]]  # noqa: E731
    v = pd.read_csv(ROOT / "results/benchmark/production_volume.csv").set_index(["budget", "answers", "largest_suite", "gate"])
    for b, g, *shown, best in cells("Decision error in percent:\n"):
        b = int(b.replace(",", ""))
        assert shown == [f"{100 * v.loc[(b, n, 300, g), 'decision_error']:.1f}" for n in (250, 500, 1000, 4000, 40000)], (b, g)
        if best:
            assert best == f"{100 * v.loc[(b, 4000, 300, g), 'best_without_suite_error']:.1f} ({v.loc[(b, 4000, 300, g), 'best_without_suite']})"
    f = pd.read_csv(ROOT / "results/benchmark/noise_floor.csv").set_index("labels")
    for (_, shown), k in zip(cells("(`experiments/benchmark/noise_floor.py`):\n"), ("true classes", "separate runs", "all gate runs")):
        r = f.loc[k]
        assert shown == f"{100 * r['decision_error']:.1f}% ({100 * r['decision_error_lo']:.1f} to {100 * r['decision_error_hi']:.1f})", k


def test_the_new_findings_in_the_readme_match_the_results():
    text = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    p = lambda x: f"{100 * x:.1f}"  # noqa: E731
    calm = pd.read_csv(ROOT / "results/benchmark/harmless.csv").set_index(["gate", "budget"]).loc[("replay", 4000)]
    left = pd.read_csv(ROOT / "results/benchmark/harmless_without.csv").set_index(["without", "gate", "budget"]).loc[("qwen3-8b-bf16", "replay", 4000)]
    look = pd.read_csv(ROOT / "results/benchmark/early_stopping.csv").set_index(["gate", "budget"])
    for claim in (f"The average of {p(calm['mean'])}% at 4,000 calls has a wide interval ({p(calm['lo'])} to {p(calm['hi'])}), the median transition is blocked in "
                  f"{p(calm['median'])}% of its replays, and three of the 31 transitions make up {100 * calm['share_of_top_3']:.0f}% of the blocks",
                  f"blocks {p(left['blocked_harmless'])}% ({p(left['blocked_harmless_lo'])} to {p(left['blocked_harmless_hi'])}) of the harmless transitions",
                  f"blocks {p(look.loc[('peeking', 4000), 'false_block'])}% of the unchanged pairs at a budget of 4,000 calls",
                  f"decision error is higher ({p(look.loc[('early stopping', 4000), 'decision_error'])}% against {p(look.loc[('one look', 4000), 'decision_error'])}%)"):
        assert claim in text, claim


def test_the_reproduction_script_and_its_guide_have_the_same_steps():
    script = [l.split("; ")[0].split("echo ")[1].strip('" ') for l in (ROOT / "reproduction/run_all.sh").read_text().splitlines() if l.startswith("echo")]
    guide = [l for l in (ROOT / "reproduction/README.md").read_text().splitlines() if l.startswith("| ") and l[2].isdigit()]
    assert [int(s.split("/")[0]) for s in script] == [int(g[2:].split(".")[0]) for g in guide] == list(range(1, len(script) + 1))
    assert {s.split("/")[1].split()[0] for s in script} == {str(len(script))}


def test_the_prompt_track_table_of_the_guide_matches_the_results():
    guide = (ROOT / "docs/BENCHMARK.md").read_text(encoding="utf-8").split("eight of the nine intervals behind them exclude zero:\n")[1].strip().split("\n\n")[0].splitlines()[2:]
    P = pd.read_csv(ROOT / "results/prompt_changes/predictions.csv")
    assert len(guide) == len(P) == 9
    for line, r in zip(guide, P.itertuples()):
        what, calls, first, second, diff, verdict = [c.strip() for c in line.split("|")[1:-1]]
        v = [100 * x for x in (r.first_value, r.second_value, r.difference, r.lo, r.hi)]
        assert what.startswith(f"{r.prediction}. ") and what.endswith(f"`{r.second}`") and calls == f"{r.budget:,}" and verdict == r.verdict
        assert [first, second, diff] == [f"{v[0]:.1f}", f"{v[1]:.1f}", f"{v[2]:.1f} ({v[3]:.1f} to {v[4]:.1f})"]
