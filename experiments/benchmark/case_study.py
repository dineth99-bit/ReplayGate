"""Case study: use the benchmark to improve a gate, and check the gain on datasets that played no part in choosing it.

The benchmark shows that a replay suite detects change but not harm. examples/replay_check.py therefore lets replay raise
the alarm and blocks only if a multilingual sample also measures harm. Three questions:

  1. Does the check help? The gate with and without it, everything else equal.
  2. Do the settings matter? 36 settings: share of the calls for the suite, runs per test, share of the error level for
     replay, with and without the check (tuning_grid.csv).
  3. Do the chosen settings hold on other data? For every call budget and held-out dataset, the setting with the lowest
     decision error on the other four datasets is chosen among those that keep the error level there, and scored on the
     held-out one. The best reference gate is chosen in the same way. The models are shared between datasets, so held-out
     datasets are new items and tasks, not new models. Two more splits hold out models. By group: the transitions of one
     deployed model. By family (Qwen3, Gemma 3, Llama 3): settings are chosen on the transitions in which neither version
     belongs to the family and scored on the transitions whose deployed model belongs to it, so the gate decides for a
     family that played no part in the choice.
  4. Do other costs of the two errors change the picture? The gate with its default settings in the official run
     (results/gates/replay_check, the replicates of the reference gates) against the best reference gate when a harmful
     transition that ships weighs w and a harmless transition that is blocked weighs 1 - w (tuning_costs.csv, which has the
     same rows for the gate of fixed questions, results/gates/fixed_questions).

This tests the choice of settings. It is not an independent test of the idea: the idea came from results on all five
datasets and all models, so no part of this benchmark is new to it.

Writes results/benchmark/tuning_grid.csv, tuning_choices.csv, tuning_heldout.csv, tuning_costs.csv and tuning_parts.csv
(the decision error of the gate and of every reference gate per dataset, model group, model family and kind of change).
Usage: python experiments/benchmark/case_study.py [--jobs N]"""
import argparse
import itertools
import json
from pathlib import Path

import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels, score_table
from replaygate.benchmark.runner import Settings, run_decisions
from replaygate.stats import wilson_interval

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results/benchmark"
OFFICIAL = {"replay_check": "replay_check.py:ReplayCheck", "fixed_questions": "fixed_questions.py:FixedQuestions"}
BUDGETS = [250, 500, 1000, 2000, 4000]
WEIGHTS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
FILE = str(ROOT / "examples/replay_check.py") + ":ReplayCheck"
SHARES, REPEATS, ALPHAS = (0.25, 0.5, 0.75), (1, 3), (0.25, 0.5, 0.75)
X3 = {"gate": "replay", "label": "replay x3", "params": {"repeats": 3}}
REFERENCE = ["replay", X3, "representative", "balanced", "per-language", "language+recurrence", "stratified"]
NAMES = [g if isinstance(g, str) else g["label"] for g in REFERENCE]
MEASURES = ("decision_error", "shipped_harm", "blocked_harmless", "miss_nonen", "shipped_hidden")
ap = argparse.ArgumentParser()
ap.add_argument("--jobs", type=int, default=0)
a = ap.parse_args()

name = lambda s, m, r, c: f"share{s}_x{m}_alpha{r}_{'check' if c else 'nocheck'}"  # noqa: E731
grid = {name(*x): dict(zip(("suite_share", "repeats", "replay_alpha", "check"), x)) for x in itertools.product(SHARES, REPEATS, ALPHAS, (True, False))}
OURS, NOCHECK = name(0.5, 3, 0.5, True), name(0.5, 3, 0.5, False)           # the defaults of the example, in the middle of the grid
s = Settings(gates=[{"gate": FILE, "label": k, "params": p} for k, p in grid.items()] + REFERENCE, n_release=80, n_unchanged=50, jobs=a.jobs)
D = run_decisions(s, [{"traffic": "english-80", "budgets": BUDGETS}])
L = load_labels()
G = score_table(D, {"english-80": L}, n_boot=0)
G.to_csv(OUT / "tuning_grid.csv", index=False, float_format="%.6g")


def family(config: str) -> str:
    """The model family of a configuration: qwen3-8b-q4 -> qwen3; Llama 3.1 and 3.2 are one family."""
    name = config.split("-")[0]
    return "llama3" if name.startswith("llama3") else name


L["family"], L["other_family"] = L["baseline"].map(family), L["candidate"].map(family)      # of the deployed and of the new version
D = D.join(L.set_index(["dataset", "pair"])[["family", "other_family"]], on=["dataset", "pair"])
same = D["kind"] == "unchanged"                                                               # there, "pair" is the configuration
D.loc[same, "family"] = D.loc[same, "other_family"] = D.loc[same, "pair"].map(family)


def folds(by: str):
    """(held-out part, labels and decisions to choose on, decisions to score). The scored parts never overlap, and together
    they are all transitions."""
    for k in sorted(L[by].unique()):
        if by == "family":
            away = lambda x: (x["family"] != k) & (x["other_family"] != k)  # noqa: E731
            yield k, L[away(L)], D[away(D)], D[D["family"] == k]
        else:
            yield k, L[L[by] != k], D[D[by] != k], D[D[by] == k]


choices, held = [], []
for by in ("dataset", "group", "family"):
    parts = {}
    for k, lab, rest, test in folds(by):
        assert lab["harmful"].nunique() == 2, (by, k)
        real, aa = rest[rest["kind"] == "release"], rest[rest["kind"] == "unchanged"].groupby(["gate", "budget"])[["blocks", "n"]].sum()
        fb, sc = aa["blocks"] / aa["n"], Scorer(lab, n_boot=0)
        scored = test[test["kind"] == "release"].drop_duplicates(["dataset", "pair"])
        for b in BUDGETS:
            x = real[real["budget"] == b]
            err = {g: float(sc.draws(sc.align(x[x["gate"] == g]))["decision_error"][0]) for g in [*grid, *NAMES] if fb[(g, b)] <= s.alpha}
            for what, options in (("tuned", [*grid, *NAMES]), ("best reference gate", NAMES)):
                best = min((g for g in options if g in err), key=err.get)
                choices.append({"held_out_by": by, "held_out": k, "budget": b, "what": what, "choice": best, **grid.get(best, {}), "error_elsewhere": err[best],
                                "releases_chosen_on": len(lab), "harmless_chosen_on": int((~lab["harmful"]).sum()), "releases_scored": len(scored)})
                parts.setdefault((what, b), []).append(test[(test["budget"] == b) & (test["gate"] == best)])
            for label, g in (("replay + check", OURS), ("without the check", NOCHECK), *((n, n) for n in NAMES)):
                parts.setdefault((label, b), []).append(test[(test["budget"] == b) & (test["gate"] == g)])
    sc = Scorer(L, n_boot=2000)
    for b in BUDGETS:
        gates = ["tuned", "best reference gate", "replay + check", "without the check", *NAMES]
        x = {g: pd.concat(parts[(g, b)]) for g in gates}
        dr = {g: sc.draws(sc.align(v[v["kind"] == "release"])) for g, v in x.items()}
        for g in gates:
            aa = x[g][x[g]["kind"] == "unchanged"]
            k_, n_ = int(aa["blocks"].sum()), int(aa["n"].sum())
            row = {"held_out_by": by, "budget": b, "gate": g, "false_block": k_ / n_}
            row["false_block_lo"], row["false_block_hi"] = wilson_interval(k_, n_)
            for m in MEASURES:
                row[m], (row[m + "_lo"], row[m + "_hi"]) = float(dr[g][m][0]), interval(dr[g][m])
            for first, short in (("tuned", "tuned"), ("replay + check", "check")):
                d = dr[first]["decision_error"] - dr[g]["decision_error"]
                row[f"{short}_minus"], (row[f"{short}_minus_lo"], row[f"{short}_minus_hi"]) = float(d[0]), interval(d)
            row["calls"] = float(x[g][x[g]["kind"] == "release"]["calls"].mean())
            held.append(row)
rows = []
for by in ("dataset", "group", "family", "change"):
    for k in sorted(k for k, x in L.groupby(by) if x["harmful"].nunique() == 2):       # both harmful and harmless transitions
        sc = Scorer(L[L[by] == k], n_boot=0)
        for b in BUDGETS:
            x = D[(D[by] == k) & (D["budget"] == b) & (D["kind"] == "release")]
            v = {g: float(sc.draws(sc.align(x[x["gate"] == o]))["decision_error"][0]) for g, o in (("replay + check", OURS), *((n, n) for n in NAMES))}
            rows.append({"by": by, "part": k, "budget": b, **v, "best": min(v, key=v.get)})
P = pd.DataFrame(rows)
P.to_csv(OUT / "tuning_parts.csv", index=False, float_format="%.6g")
print(P.round(3).to_string())

# other costs of the two errors, in the official run of the gate with its default settings
ref, ref_run = pd.read_csv(OUT / "decisions.csv").query("traffic == 'english-80' and kind == 'release'"), json.loads((OUT / "run.json").read_text())
sc, rows = Scorer(load_labels(), n_boot=2000), []
dr = {(g, b): sc.draws(sc.align(ref[(ref["gate"] == g) & (ref["budget"] == b)])) for g in NAMES for b in sorted(ref["budget"].unique())}
for folder, file in OFFICIAL.items():
    path = ROOT / "results/gates" / folder
    if not (path / "decisions.csv").exists():
        raise SystemExit(f"{path} is missing. Run: python -m replaygate benchmark --gate examples/{file} --out {path}")
    run = json.loads((path / "run.json").read_text())
    assert not run["quick"] and all(run[k] == ref_run[k] for k in ("config", "grading", "datasets", "replicates")), "the two runs use different settings"
    official = pd.read_csv(path / "decisions.csv").query("traffic == 'english-80' and kind == 'release'")
    gate = official["gate"].iloc[0]
    for b in sorted(official["budget"].unique()):
        own = sc.draws(sc.align(official[official["budget"] == b]))
        for w in WEIGHTS:
            cost = {g: w * d["shipped_harm"] + (1 - w) * d["blocked_harmless"] for g, d in (("own", own), *((n, dr[(n, b)]) for n in NAMES))}
            best = min(NAMES, key=lambda g: cost[g][0])
            d = cost["own"] - cost[best]
            lo, hi = interval(d)
            rows.append({"budget": b, "weight_harmful_shipped": w, "gate": gate, "cost": float(cost["own"][0]), "best_reference": best,
                         "best_reference_cost": float(cost[best][0]), "difference": float(d[0]), "lo": lo, "hi": hi})
W = pd.DataFrame(rows)
W.to_csv(OUT / "tuning_costs.csv", index=False, float_format="%.6g")
print(W[W["budget"].isin([250, 1000, 4000])].round(3).to_string())
C, H = pd.DataFrame(choices), pd.DataFrame(held)
C.to_csv(OUT / "tuning_choices.csv", index=False, float_format="%.6g")
H.to_csv(OUT / "tuning_heldout.csv", index=False, float_format="%.6g")
print(C.pivot_table(index=["held_out_by", "what", "held_out"], columns="budget", values="choice", aggfunc="first").to_string())
for m in (*MEASURES, "false_block", "calls", "tuned_minus", "tuned_minus_lo", "tuned_minus_hi", "check_minus", "check_minus_lo", "check_minus_hi"):
    print(m)
    print(H.pivot_table(index=["held_out_by", "gate"], columns="budget", values=m, sort=False).round(3).to_string())
