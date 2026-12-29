"""Write every table, figure and number of the benchmark paper from the result files.

    python reproduction/generate_tables.py [--out reproduction/generated]

  tab_*.tex, fig_*.pdf   tables (tabular bodies) and figures
  numbers.tex            every number quoted in the text, as \\N{key}
  numbers.csv            the same numbers with their source file and how they are computed
  readme_table.md        the summary table of the README
Reads results/benchmark/, results/gates/, results/prompt_changes/, data/benchmark/, data/tables/, data/grading_audit/v2/ and v3/, and
results/calibration/. Takes a few seconds."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import figures
import numpy as np
import pandas as pd

from replaygate.bank.store import Bank
from replaygate.benchmark.metrics import LANGS, load_labels
from replaygate.benchmark.world import DATASETS, load_world

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results/benchmark"
MAIN, BUDGETS, SHOWN = "english-80", (50, 100, 250, 500, 1000, 2000, 4000, 8000), (250, 1000, 4000)
VALID = ["replay", "replay x3", "representative", "balanced", "per-language", "language+recurrence", "stratified"]
INVALID = ["sample-drop", "language-drop", "recorded-test", "recorded-drop", "all-pass"]
KEY = {"replay": "rep", "replay x3": "repx", "representative": "pop", "balanced": "bal", "per-language": "lang", "language+recurrence": "lr",
       "stratified": "str", "sample-drop": "sdrop", "language-drop": "ldrop", "recorded-test": "rtest", "recorded-drop": "rdrop", "all-pass": "all"}
NAME = {"replay x3": "replay \\texttimes 3", "language+recurrence": "language + recurrence", "per-language": "per language",
        "sample-drop": "sample drop", "language-drop": "language drop", "recorded-test": "recorded test",
        "recorded-drop": "recorded drop", "all-pass": "all pass", "always-ship": "always ship"}
DATA = {"ours": "Ours", "belebele": "Belebele", "mgsm": "MGSM-Rev2", "global_mmlu": "Global-MMLU", "xquad": "XQuAD"}
GROUP = {"qwen3-8b": "Qwen3-8B", "gemma3-12b": "Gemma-3-12B", "llama31-8b": "Llama-3.1-8B", "qwen3-30b-a3b": "Qwen3-30B-A3B"}
CHANGE = {"quantization": "Quantization", "model_swap": "Another model", "model_size": "Smaller model", "retriever": "Weaker retrieval", "prompt": "Prompt fix"}
LEVELS = ((0.005, 0.01), (0.01, 0.02), (0.02, 0.04), (0.03, 0.05), (0.05, 0.10))

ap = argparse.ArgumentParser()
ap.add_argument("--out", default=str(ROOT / "reproduction/generated"))
OUT = Path(ap.parse_args().out)
OUT.mkdir(parents=True, exist_ok=True)

read = lambda f: pd.read_csv(RES / f"{f}.csv")  # noqa: E731
S, D, INFO, STAB, WEIGHTS, CURVE = (read(f) for f in ("scores", "decisions", "information", "stability", "weights", "tradeoff"))
S0 = S[S["traffic"] == MAIN].set_index(["gate", "budget"])
SEP, SEQ, HIST = read("separation").set_index(["gate", "budget"]), read("sequences").set_index(["gate", "schedule"]), read("histories").set_index(["model", "releases", "gate"])
HELD, GRID = read("tuning_heldout").set_index(["held_out_by", "budget", "gate"]).sort_index(), read("tuning_grid")
FRESH, STRICT, RETURNS, PUBLIC = (read(f).set_index(["gate", "budget"]) for f in ("fresh", "strict", "returns", "public_only"))
PARTS, TRANSFER = read("tuning_parts"), read("transfer").set_index("dataset")
VAL, ALL_COSTS = read("validity"), read("tuning_costs")
COSTS = ALL_COSTS[ALL_COSTS["gate"] == "replay + check"]
GATE, MINE = ROOT / "results/gates/replay_check", "replay + check"         # the official run of the example gate
OFF, OFF_D, OFF_DEC = (pd.read_csv(GATE / f"{f}.csv") for f in ("scores", "differences", "decisions"))
OFF = OFF[OFF["traffic"] == MAIN].set_index("budget")
UNSEEN, SPLITS, UDIFF = read("unseen_questions").set_index(["gate", "budget", "questions"]), read("unseen_questions_splits"), read("unseen_questions_differences")
NOISE, REPEAT = read("label_noise").set_index("dataset"), read("repeated_responses").set_index(["pool", "gate", "budget", "dataset"]).sort_index()
LATER, REPEAT = REPEAT.loc["later"], REPEAT.loc["stored"]                   # 24 later runs per item; the gate runs of the bank
FIXED, FIX = "fixed questions", ROOT / "results/gates/fixed_questions"
FIX_S, FIX_DEC = pd.read_csv(FIX / "scores.csv").query("traffic == @MAIN").set_index("budget"), pd.read_csv(FIX / "decisions.csv")
FIX_SEP, OFF_SEP = (pd.read_csv(f / "separation.csv").set_index("budget") for f in (FIX, GATE))
ONLY, LCHECK = read("certain_only").set_index(["group", "labels", "gate", "budget"]).sort_index(), read("label_checks").set_index(["labels", "gate", "budget"]).sort_index()
MORE = read("labels_30_runs")
LR, LRD = read("later_runs").set_index(["pool", "gate", "budget"]).sort_index(), read("later_runs_differences").set_index(["gate", "budget", "what", "score"]).sort_index()
SPLIT, CALLS = read("check_sample").set_index(["split", "budget"]).sort_index(), read("check_calls").set_index(["dataset", "budget"]).sort_index()
CLUST, LEAVE = read("clusters"), read("leave_out")
EARLY, ES = "early stopping", ROOT / "results/gates/early_stopping"          # an anytime-valid gate that may stop early
ES_S, ES_SEP = pd.read_csv(ES / "scores.csv").query("traffic == @MAIN").set_index("budget"), pd.read_csv(ES / "separation.csv").set_index("budget")
LOOKS, FLOOR = read("early_stopping").set_index(["gate", "budget"]).sort_index(), read("noise_floor").set_index("labels")
VOLUME, ALARM = read("production_volume").set_index(["budget", "answers", "largest_suite", "gate"]).sort_index(), read("alarm").set_index(["split", "alarm", "budget"]).sort_index()
PT = {f: pd.read_csv(ROOT / f"results/prompt_changes/{f}.csv")
      for f in ("labels", "decisions", "scores", "predictions", "server_check", "after", "answer_length", "label_changes")}
PT_S = PT["scores"].set_index(["gate", "budget"])                            # new prompts: not part of the main scores
CALM, WITHOUT = read("harmless").set_index(["gate", "budget"]), read("harmless_without").set_index(["without", "gate", "budget"]).sort_index()
FIRST = pd.read_csv(ROOT / "data/benchmark/answer_first.csv")
AUDIT3 = ROOT / "data/grading_audit/v3"                                     # the audit of the current parser
AUDIT_DIR = ROOT / "data/grading_audit/v2"                                 # the audit of its predecessor
AUDIT = pd.read_csv(AUDIT_DIR / "summary.csv").set_index(["by", "level", "judge", "measure"])
KIND, KIND_DIFF = read("by_change").set_index(["change", "gate", "budget"]), read("by_change_differences")
THR = read("thresholds").set_index(["eps_lang", "gate", "budget"])
DIFF = read("differences")
DIFF = DIFF[DIFF["first"].isin(VALID) & DIFF["second"].isin(VALID)].set_index(["first", "second", "first_budget", "score"])
LAB, CERT = load_labels(), pd.read_csv(ROOT / "data/benchmark/labels.csv")
ITEMS = pd.read_csv(ROOT / "data/tables/items.csv")

pct = lambda x, d=1: f"{100 * x:.{d}f}"  # noqa: E731
sgn = lambda x, d=1: ("$-$" if round(100 * x, d) < 0 else "") + f"{abs(100 * x):.{d}f}"  # noqa: E731
ci = lambda lo, hi, d=1: f"[{sgn(lo, d)}, {sgn(hi, d)}]"  # noqa: E731
nm = lambda g: NAME.get(g, g)  # noqa: E731
bold = lambda txt, yes: f"\\textbf{{{txt}}}" if yes else txt  # noqa: E731

# ------------------------------------------------------------------------------------------------ numbers
NUM: dict[str, dict] = {}


def num(key: str, value, source: str, how: str) -> None:
    assert key not in NUM, key
    NUM[key] = {"key": key, "value": str(value), "source": source, "how": how}


def count(key: str, k: int, source: str, how: str) -> None:
    num(key, f"{int(k):,}", source, how)


non_en = [f"d_{l}" for l in LANGS if l != "en"]
harm, better = LAB["harmful"], LAB["d_pop"] < -0.01
hidden = harm & (LAB["d_pop"] <= 0.01) & (LAB["d_en"] <= 0.02)
everywhere = (LAB[[f"d_{l}" for l in LANGS]].max(axis=1) <= 0) & (LAB["d_pop"] <= 0)
src = "data/tables/release_pairs.csv"
for key, x, how in (("n-pairs", LAB["pair"].notna(), "transitions"), ("n-harm", harm, "harmful: d_pop > 0.01 or some d_language > 0.02"),
                    ("n-harmless", ~harm, "not harmful"), ("n-hidden", hidden, "harmful, d_pop <= 0.01 and d_en <= 0.02"),
                    ("n-hidden-better", hidden & (LAB["d_pop"] < 0), "the same with d_pop < 0"), ("n-worse-overall", LAB["d_pop"] > 0.01, "d_pop > 0.01"),
                    ("n-better", better, "d_pop < -0.01"), ("n-everywhere", everywhere, "no language worse at all, d_pop <= 0")):
    count(key, x.sum(), src, how)
count("n-own-bugs", LAB["incident_source"].str.contains(" or ").sum(), src, "pairs whose candidate is the earlier version; the bugs of their suites come from other families")
count("n-reg-nonen", sum((LAB[c] > 0.02).sum() for c in non_en), src, "pairs x non-English languages with d_language > 0.02")
count("n-change-nonen", LAB[non_en].notna().sum().sum(), src, "pairs x non-English languages")
for ch, k in LAB["change"].value_counts().items():
    count(f"n-change-{ch.replace('_', '-')}", k, src, f"pairs with change = {ch}")
src = "data/benchmark/labels.csv"
kind = np.where(CERT["quantity"] == "d_pop", "pop", np.where(CERT["quantity"] == "d_en", "en", "nonen"))
for (kd, cl), k in CERT.groupby([kind, "class"]).size().items():
    count(f"cert-{kd}-{cl}", k, src, f"labels of class {cl}, {kd}")
count("n-changes", len(CERT), src, "changes with an interval: overall and per language")
count("n-changes-new", (CERT["source"] == "24 new runs").sum(), src, "changes whose interval comes from 24 new runs per item")
cl = LAB[[f"c_{q}" for q in ("pop", *LANGS)]]
has = LAB[[f"d_{q}" for q in ("pop", *LANGS)]].notna().to_numpy()
count("n-harm-cert", (((cl == "regression").to_numpy() & has).any(axis=1) & harm).sum(), src, "harmful transitions with a certified regression, overall or in a language")
count("n-cert", ((((cl == "regression").any(axis=1)) & harm) | (((cl == "absence").to_numpy() | ~has).all(axis=1) & ~harm)).sum(), src, "transitions with a certain label")
count("n-harmless-cert", (((cl == "absence").to_numpy() | ~has).all(axis=1) & ~harm).sum(), src, "harmless transitions whose changes are all certified absences")

src = "data/tables/outcomes.parquet, items.csv"
banks = {ds: load_world(ds).bank for ds in DATASETS}
n_resp = {ds: int(sum((f != 255).sum() for f in b.fails.values())) for ds, b in banks.items()}
count("n-resp", sum(n_resp.values()), src, "stored responses of the five main banks")
used_of = ITEMS.set_index(["dataset", "item_id"])["used"].to_dict()
n_used = sum(int((f[:, [bool(used_of[(ds, i)]) for i in b.items["item_id"]]] != 255).sum()) for ds, b in banks.items() for f in b.fails.values())
count("n-resp-used", n_used, src, "stored responses to the items that the benchmark uses")
count("n-resp-out", sum(n_resp.values()) - n_used, src, "stored responses to the items of excluded templates")
n_t0 = sum(int((b.fails["t0"] != 255).sum()) for b in banks.values())
n_replay = sum(int((b.fails["t"][:, [bool(used_of[(ds, i)]) for i in b.items["item_id"]]] != 255).sum()) for ds, b in banks.items())
count("n-resp-t0", n_t0, src, "stored responses at temperature 0, which no replay uses")
count("n-resp-replay", n_replay, src, "stored responses at temperature 0.7 to the items that the benchmark uses: the three pools of the replays")
count("n-config", len({c["name"] for b in banks.values() for c in b.configs}), src, "distinct configurations")
count("n-items", len(ITEMS), src, "items")
count("n-items-used", ITEMS["used"].sum(), src, "items after the template exclusions")
count("n-items-out", (~ITEMS["used"]).sum(), src, "items of excluded templates")
count("n-items-ours", ITEMS[ITEMS["dataset"] == "ours"]["used"].sum(), src, "generated items that are used")
num("share-items-ours", pct(ITEMS[ITEMS["dataset"] == "ours"]["used"].sum() / ITEMS["used"].sum(), 0), src, "share of the generated items among the items used")
num("share-resp-ours", pct(n_resp["ours"] / sum(n_resp.values()), 0), src, "share of the responses that answer generated items")
count("n-unchanged-conf", len(D[(D["kind"] == "unchanged")].drop_duplicates(["dataset", "pair"])), "results/benchmark/decisions.csv", "pairs of a dataset and a configuration, used as unchanged pairs")

src = "results/benchmark/scores.csv (80% English)"
SCORE = {"err": "decision_error", "ship": "shipped_harm", "block": "blocked_harmless", "fb": "false_block", "errc": "decision_error_certified", "miss": "miss_nonen",
         "cert": "miss_certified", "worst": "miss_worst", "hid": "shipped_hidden", "hidc": "shipped_hidden_certified"}
for g, s in KEY.items():
    for b in BUDGETS:
        r = S0.loc[(g, b)]
        for k, col in SCORE.items():
            num(f"{k}-{s}-{b}", pct(r[col]), src, f"{col}, {g}, {b} calls")
            num(f"{k}-{s}-{b}-ci", ci(r[f"{col}_lo"], r[f"{col}_hi"], 0), src, f"95% interval of {col}, {g}, {b} calls")
        num(f"calls-{s}-{b}", f"{r['calls']:,.0f}", src, f"mean calls, {g}, {b} calls allowed")
v, iv = (S0.loc[(x, slice(None)), "false_block"] for x in (VALID, INVALID))
num("valid-fb-max", pct(v.max()), src, "largest false_block of a valid gate at any budget")
num("invalid-fb-min", pct(iv.min(), 0), src, "smallest false_block of a gate that is not valid, any budget")
num("invalid-fb-max", pct(iv.max(), 0), src, "largest false_block of a gate that is not valid, any budget")
for b in BUDGETS:
    x = S0.loc[(VALID, b), "decision_error"]
    num(f"best-{b}", x.idxmin()[0], src, f"valid gate with the lowest decision error, {b} calls")
    num(f"best-{b}-err", pct(x.min()), src, f"its decision error, {b} calls")
for name, group in (("sampling", ["representative", "balanced", "per-language"]), ("replay", ["replay", "replay x3"]), ("hybrid", ["language+recurrence", "stratified"])):
    x = S0.loc[(group, [250, 500, 1000, 2000, 4000, 8000]), "blocked_harmless"]
    num(f"block-{name}-lo", pct(x.min()), src, f"smallest blocked_harmless of the {name} gates, 250 to 8,000 calls")
    num(f"block-{name}-hi", pct(x.max()), src, f"largest blocked_harmless of the {name} gates, 250 to 8,000 calls")
    num(f"block-{name}-lo0", pct(x.min(), 0), src, f"smallest blocked_harmless of the {name} gates, 250 to 8,000 calls, rounded")
    num(f"block-{name}-hi0", pct(x.max(), 0), src, f"largest blocked_harmless of the {name} gates, 250 to 8,000 calls, rounded")

src = "results/benchmark/separation.csv"
for g, s in KEY.items():
    for b in SHOWN:
        for k, col in (("mix", "mixup_harmless"), ("mixu", "mixup_unchanged")):
            r = SEP.loc[(g, b)]
            num(f"{k}-{s}-{b}", pct(r[col]), src, f"{col}, {g}, {b} calls")
            num(f"{k}-{s}-{b}-ci", ci(r[f"{col}_lo"], r[f"{col}_hi"], 0), src, f"95% interval of {col}, {g}, {b} calls")

src = "results/benchmark/differences.csv"
for (g, h, b, col), r in DIFF.iterrows():
    k = {"decision_error": "err", "shipped_harm": "ship", "blocked_harmless": "block", "miss_nonen": "miss", "miss_certified": "cert", "shipped_hidden": "hid"}.get(col)
    if k:
        for first, second, d, lo, hi in ((g, h, r["diff"], r["lo"], r["hi"]), (h, g, -r["diff"], -r["hi"], -r["lo"])):
            num(f"d-{k}-{KEY[first]}-{KEY[second]}-{b}", sgn(d), src, f"{col}, {first} minus {second}, {b} calls, points")
            num(f"d-{k}-{KEY[first]}-{KEY[second]}-{b}-ci", ci(lo, hi), src, "95% interval of the difference above")

src = "results/benchmark/weights.csv"
for b in SHOWN:
    w = WEIGHTS[(WEIGHTS["budget"] == b)].pivot(index="harmful_share", columns="gate", values="wrong")
    k = [p for p in w.index if w.loc[p].idxmin().startswith("replay")]
    num(f"w-replay-from-{b}", pct(min(k), 0) if k else "never", src, f"smallest share of harmful transitions (in steps of 10 points) at which a replay gate has the lowest weighted decision error, {b} calls")
src = "results/benchmark/decisions.csv"
one = D[(D["gate"] == "replay") & (D["budget"] == 4000) & (D["traffic"] == MAIN) & (D["kind"] == "release")]
num("suite-tests", f"{one['suite_tests'].mean():.0f}", src, "mean tests per suite, transitions")
num("suite-setup", f"{one['suite_setup_calls'].mean():.0f}", src, "mean verification calls per suite, transitions")
num("suite-tests-lo", f"{one['suite_tests'].min():.0f}", src, "fewest tests, mean per transition")
num("suite-tests-hi", f"{one['suite_tests'].max():.0f}", src, "most tests, mean per transition")
EXAMPLES = {"ex1": ("ours", "qwen3-8b-bf16->qwen3-8b-q4"), "ex2": ("belebele", "qwen3-8b-bf16->qwen3-30b-a3b-q8")}
for k, (ds, pair) in EXAMPLES.items():
    r = LAB.set_index(["dataset", "pair"]).loc[(ds, pair)]
    for q in ("pop", *LANGS):
        num(f"{k}-{q}", sgn(r[f"d_{q}"]), "data/tables/release_pairs.csv", f"change d_{q} of {pair} on {ds}, estimated from the reference runs, points")
        num(f"{k}-{q}-abs", pct(abs(r[f"d_{q}"])), "data/tables/release_pairs.csv", f"size of the change above")
    x = D[(D["dataset"] == ds) & (D["pair"] == pair) & (D["traffic"] == MAIN)].set_index(["gate", "budget"])
    for g, s in KEY.items():
        for b in SHOWN:
            num(f"{k}-{s}-{b}", pct(x.loc[(g, b), "blocks"] / x.loc[(g, b), "n"], 0), src, f"blocks of {pair} on {ds}, {g}, {b} calls")
x = D[(D["traffic"] == MAIN) & (D["kind"] == "release")].merge(LAB.assign(everywhere=everywhere, better=better & ~harm)[["dataset", "pair", "everywhere", "better"]], on=["dataset", "pair"])
x["rate"] = x["blocks"] / x["n"]
for g in VALID:
    for b in SHOWN:
        y = x[(x["gate"] == g) & (x["budget"] == b)]
        num(f"every-{KEY[g]}-{b}", pct(y[y["everywhere"]]["rate"].mean(), 0), src, f"blocks of transitions that are not worse in any language, {g}, {b} calls")
        num(f"gain-{KEY[g]}-{b}", pct(y[y["better"]]["rate"].mean(), 0), src, f"blocks of harmless transitions with d_pop < -0.01, {g}, {b} calls")
count("n-gain", (better & ~harm).sum(), "data/tables/release_pairs.csv", "harmless transitions with d_pop < -0.01")
for g, n in LAB[~harm].groupby("group").size().items():
    count(f"n-harmless-{g}", n, "data/tables/release_pairs.csv", f"harmless transitions with the deployed model of group {g}")

src = "results/benchmark/information.csv"
for s, key in (("replay suite", "suite"), ("balanced test set", "bal"), ("traffic sample", "pop")):
    x = INFO[INFO["source"] == s]
    h, n, g = x[x["harmful"]], x[~x["harmful"]], x[x["true_change"] < -0.01]
    num(f"info-{key}-one", pct(h["one_fails"].mean(), 0), src, f"{s}: mean share of paired runs in which exactly one version fails, harmful transitions")
    num(f"info-{key}-pairs", f"{h['pairs_for_80_power'].median():,.0f}", src, f"{s}: median paired runs for 80% power, harmful transitions")
    count(f"info-{key}-worse", (x["change"] > 0).sum(), src, f"{s}: transitions (of {len(x)}) with an expected worsening on these items")
    count(f"info-{key}-never", np.isinf(h["pairs_for_80_power"]).sum(), src, f"{s}: harmful transitions without a worsening on these items")
    count(f"info-{key}-harmless-worse", (n["change"] > 0).sum(), src, f"{s}: harmless transitions with an expected worsening on these items")
    count(f"info-{key}-better-worse", (g["change"] > 0).sum(), src, f"{s}: transitions that are better by more than 1 point overall and look worse on these items")

src = "results/benchmark/by_change.csv"
WORST, KINDS = LAB[[f"d_{l}" for l in LANGS]].max(axis=1), {"quantization": "quant", "model_swap": "swap"}
for ch, k in KINDS.items():
    r = KIND.loc[ch].iloc[0]
    count(f"ch-n-{k}-harm", r["harmful"], src, f"harmful transitions, {ch}")
    count(f"ch-n-{k}-harmless", r["harmless"], src, f"harmless transitions, {ch}")
    num(f"ch-worst-{k}", pct(WORST[(LAB["change"] == ch) & harm].median()), "data/tables/release_pairs.csv", f"median change in the language that gets worst, harmful transitions, {ch}, points")
    for g in VALID:
        for b in BUDGETS:
            r = KIND.loc[(ch, g, b)]
            for s, c in (("ship", "shipped_harm"), ("block", "blocked_harmless"), ("err", "decision_error")):
                num(f"ch-{s}-{k}-{KEY[g]}-{b}", pct(r[c]), src, f"{c}, {g}, {b} calls, {ch}")
                num(f"ch-{s}-{k}-{KEY[g]}-{b}-ci", ci(r[f"{c}_lo"], r[f"{c}_hi"], 0), src, "its 95% interval")
    for b in SHOWN:
        for group, gates in (("", VALID), ("-noreplay", VALID[2:]), ("-replay", VALID[:2])):
            x = KIND.loc[ch].loc[(gates, b), :]
            for s, c in (("ship", "shipped_harm"), ("block", "blocked_harmless")):
                num(f"ch-{s}-{k}{group}-{b}-lo", pct(x[c].min(), 0), src, f"smallest {c} among {', '.join(gates)}, {b} calls, {ch}")
                num(f"ch-{s}-{k}{group}-{b}-hi", pct(x[c].max(), 0), src, f"the same, largest")
    for s, key in (("replay suite", "suite"), ("balanced test set", "bal"), ("traffic sample", "pop")):
        x = INFO[(INFO["source"] == s) & INFO["harmful"]].merge(LAB[["dataset", "pair", "change"]].rename(columns={"change": "kind"}), on=["dataset", "pair"])
        num(f"ch-pairs-{k}-{key}", f"{x[x['kind'] == ch]['pairs_for_80_power'].median():,.0f}", "results/benchmark/information.csv", f"{s}: median paired runs for 80% power, harmful transitions, {ch}")
    for b in (250, 500, 1000, 2000, 4000):
        r = PARTS[(PARTS["by"] == "change") & (PARTS["part"] == ch) & (PARTS["budget"] == b)].iloc[0]
        num(f"ch-case-{k}-check-{b}", pct(r["replay + check"]), "results/benchmark/tuning_parts.csv", f"decision_error, replay + check, {b} calls, {ch}")
        num(f"ch-case-{k}-ref-{b}", pct(min(r[g] for g in VALID)), "results/benchmark/tuning_parts.csv", f"decision_error, best reference gate, {b} calls, {ch}")
src = "results/benchmark/by_change_differences.csv"
for r in KIND_DIFF[KIND_DIFF["score"] == "decision_error"].to_dict("records"):
    for g, h, d, lo, hi in ((r["first"], r["second"], r["diff"], r["lo"], r["hi"]), (r["second"], r["first"], -r["diff"], -r["hi"], -r["lo"])):
        k = f"ch-d-err-{KINDS[r['change']]}-{KEY[g]}-{KEY[h]}-{r['first_budget']}"
        num(k, sgn(d), src, f"decision_error, {g} minus {h}, {r['first_budget']} calls, {r['change']}, points")
        num(f"{k}-ci", ci(lo, hi), src, "95% interval of the difference above")

src = "results/benchmark/scores.csv"
for share in (95, 60, 20):
    x = S[S["traffic"] == f"english-{share}"].set_index(["gate", "budget"])
    for g in VALID:
        for b in SHOWN:
            num(f"err-{KEY[g]}-{b}-en{share}", pct(x.loc[(g, b), "decision_error"]), src, f"decision_error, {g}, {b} calls, {share}% English")
            num(f"miss-{KEY[g]}-{b}-en{share}", pct(x.loc[(g, b), "miss_nonen"]), src, f"miss_nonen, {g}, {b} calls, {share}% English")
src = "results/benchmark/sequences.csv"
for sch in ("constant", "spent"):
    x = SEQ.loc[(VALID, sch), "any_false_block"]
    num(f"seq-{sch}-lo", pct(x.min(), 0), src, f"any false block in 20 unchanged pairs, valid gates, {sch} level, smallest ({x.idxmin()[0]})")
    num(f"seq-{sch}-hi", pct(x.max(), 0), src, f"the same, largest ({x.idxmax()[0]})")
src = "results/benchmark/histories.csv"
x = HIST.loc[("llama31", "all")].loc[VALID, "shipped_harm"]
num("hist-lo", f"{x.min():.1f}", src, f"harmful Llama proposals shipped per sequence, valid gates, smallest ({x.idxmin()})")
num("hist-hi", f"{x.max():.1f}", src, f"the same, largest ({x.idxmax()})")
num("hist-qwen", f"{HIST.loc[('qwen3', 'all')].loc[VALID, 'shipped_harm'].max():.0f}", src, "harmful Qwen proposals shipped, valid gates, largest")

src = "results/benchmark/validity.csv"
v, iv = VAL[VAL["gate"].isin(VALID)], VAL[VAL["gate"].isin(INVALID)]
num("valid-hi-max", pct(v["false_block_hi"].max()), src, "largest upper end of the interval of false_block, valid gates, any budget")
num("invalid-lo-min", pct(iv["false_block_lo"].min(), 0), src, "smallest lower end of the interval of false_block, gates that are not valid, any budget")
count("strict-pairs", len(v), src, "valid gates x budgets")
count("strict-fail", (~v["strictly_valid"]).sum(), src, "valid gates x budgets whose interval of false_block reaches above the error level")
for g in VALID:
    count(f"strict-fail-{KEY[g]}", (~v[v["gate"] == g]["strictly_valid"]).sum(), src, f"budgets (of {len(BUDGETS)}) at which {g} is not strictly valid")
top = v.loc[v["highest_dataset_rate"].idxmax()]
num("valid-ds-max", pct(top["highest_dataset_rate"]), src, f"highest false_block of a valid gate on one dataset ({top['gate']}, {top['highest_dataset']}, {top['budget']} calls)")
one = VAL.drop_duplicates("budget").set_index("budget")
moved = [b for b in BUDGETS if one.loc[b, "best_if_valid"] != one.loc[b, "best_if_strictly_valid"]]
count("strict-moved", len(moved), src, f"budgets (of {len(BUDGETS)}) at which the best gate differs under the strict criterion: {moved}")
for b in BUDGETS:
    g = one.loc[b, "best_if_strictly_valid"]
    num(f"strict-best-{b}", g, src, f"strictly valid gate with the lowest decision error, {b} calls")
    num(f"strict-best-{b}-err", pct(S0.loc[(g, b), "decision_error"]), src, f"its decision error, {b} calls")

src = "results/gates/replay_check/scores.csv"
for b in BUDGETS:
    r = OFF.loc[b]
    assert r["gate"] == MINE and r["replicates"] == S0.loc[("replay", b), "replicates"]
    for k, col in SCORE.items():
        num(f"off-{k}-{b}", pct(r[col]), src, f"{col}, {MINE}, {b} calls, official run")
        num(f"off-{k}-{b}-ci", ci(r[f"{col}_lo"], r[f"{col}_hi"], 1 if k == "fb" else 0), src, f"95% interval of {col}, {MINE}, {b} calls, official run")
    num(f"off-fb-{b}-hi", pct(r["false_block_hi"]), src, f"upper end of the interval of false_block, {MINE}, {b} calls")
    ahead = sum(S0.loc[(g, b), "decision_error"] < r["decision_error"] for g in VALID)
    count(f"off-rank-{b}", 1 + ahead, src + ", results/benchmark/scores.csv", f"rank of {MINE} among the valid gates by decision error, {b} calls")
count("off-strict", sum(OFF.loc[b, "false_block_hi"] <= 0.05 for b in BUDGETS), src, f"budgets (of {len(BUDGETS)}) at which {MINE} is strictly valid")
src = "results/gates/replay_check/differences.csv"
for b in BUDGETS:
    ref = NUM[f"best-{b}"]["value"]
    for k, col in (("err", "decision_error"), ("ship", "shipped_harm"), ("block", "blocked_harmless"), ("miss", "miss_nonen"), ("hid", "shipped_hidden")):
        r = OFF_D[(OFF_D["first"] == MINE) & (OFF_D["second"] == ref) & (OFF_D["first_budget"] == b) & (OFF_D["score"] == col)].iloc[0]
        num(f"off-d-{k}-{b}", sgn(r["diff"]), src, f"{col}, {MINE} minus {ref} (the best valid reference gate), {b} calls, points")
        num(f"off-d-{k}-{b}-ci", ci(r["lo"], r["hi"]), src, "95% interval of the difference above")
        num(f"off-d-{k}-{b}-abs", pct(abs(r["diff"])), src, "size of the difference above")
        num(f"off-d-{k}-{b}-abs-ci", ci(*sorted((abs(r["lo"]), abs(r["hi"])))) if r["lo"] * r["hi"] > 0 else ci(r["lo"], r["hi"]), src,
            "95% interval of that size (of the difference itself if the interval includes zero)")

src = "results/benchmark/tuning_costs.csv"
for b in SHOWN:
    x = COSTS[COSTS["budget"] == b].set_index("weight_harmful_shipped")
    for name, hit in (("lower", x[x["hi"] < 0].index), ("higher", x[x["lo"] > 0].index)):
        count(f"cost-{name}-{b}", len(hit), src, f"weights (of {len(x)}) at which {MINE} has a clearly {name} cost than the best reference gate, {b} calls")
        num(f"cost-{name}-{b}-from", f"{min(hit):.1f}" if len(hit) else "none", src, f"smallest of these weights, {b} calls")
        num(f"cost-{name}-{b}-to", f"{max(hit):.1f}" if len(hit) else "none", src, f"largest of these weights, {b} calls")
        assert not len(hit) or len(hit) == round(10 * (max(hit) - min(hit))) + 1, "these weights are not one range"
    for w, r in x.iterrows():
        num(f"cost-d-{b}-{round(100 * w)}", sgn(r["difference"]), src, f"cost of {MINE} minus that of {r['best_reference']}, weight {w} on harmful shipped, {b} calls, points")
        num(f"cost-d-{b}-{round(100 * w)}-ci", ci(r["lo"], r["hi"]), src, "95% interval of the difference above")

src = "results/benchmark/tuning_heldout.csv"
ROWS = {"tuned": "tuned", "best reference gate": "ref", "replay + check": "check", "without the check": "nocheck"}
for by, tag in (("dataset", ""), ("group", "-group"), ("family", "-family")):
    for b in (250, 500, 1000, 2000, 4000):
        t = HELD.loc[(by, b)]
        for g, s in ROWS.items():
            r = t.loc[g]
            for k, col in (("err", "decision_error"), ("ship", "shipped_harm"), ("block", "blocked_harmless"), ("fb", "false_block"), ("hid", "shipped_hidden")):
                num(f"case-{k}-{s}-{b}{tag}", pct(r[col]), src, f"{col}, {g}, {b} calls, held out by {by}")
            num(f"case-fb-{s}-{b}{tag}-ci", ci(r["false_block_lo"], r["false_block_hi"]), src, f"95% interval of false_block, {g}, {b} calls, held out by {by}")
        for first, second in (("tuned", "best reference gate"), ("check", "best reference gate"), ("check", "without the check"), ("tuned", "replay + check")):
            r = t.loc[second]
            num(f"case-d-{first}-{ROWS[second]}-{b}{tag}", sgn(r[f"{first}_minus"]), src, f"decision_error, {first} minus {second}, {b} calls, points, held out by {by}")
            num(f"case-d-{first}-{ROWS[second]}-{b}{tag}-ci", ci(r[f"{first}_minus_lo"], r[f"{first}_minus_hi"]), src, "95% interval of the difference above")
            num(f"case-d-{ROWS[second]}-minus-{first}-{b}{tag}", sgn(-r[f"{first}_minus"]), src, f"decision_error, {second} minus {first}, {b} calls, points, held out by {by}")
            num(f"case-d-{ROWS[second]}-minus-{first}-{b}{tag}-ci", ci(-r[f"{first}_minus_hi"], -r[f"{first}_minus_lo"]), src, "95% interval of the difference above")
grid = GRID[GRID["gate"].str.startswith("share")]
for b in (500, 1000, 2000, 4000):
    x = grid[grid["budget"] == b].assign(check=lambda y: ~y["gate"].str.endswith("nocheck"))
    pair = x.assign(core=x["gate"].str.replace("_nocheck", "").str.replace("_check", "")).pivot(index="core", columns="check", values="decision_error")
    count(f"grid-better-{b}", (pair[True] < pair[False]).sum(), "results/benchmark/tuning_grid.csv", f"settings (of {len(pair)}) in which the check lowers the decision error, {b} calls")
    ref = GRID[(GRID["budget"] == b) & GRID["gate"].isin(VALID)]["decision_error"].min()
    count(f"grid-beats-{b}", (x[x["check"]]["decision_error"] < ref).sum(), "results/benchmark/tuning_grid.csv", f"settings with the check (of {len(pair)}) that beat every reference gate, {b} calls")
count("grid-n", len(grid["gate"].unique()), "results/benchmark/tuning_grid.csv", "settings in the grid")
count("grid-pairs", len(pair), "results/benchmark/tuning_grid.csv", "settings with the check")
for by, t in (("dataset", "ds"), ("group", "gr"), ("family", "fam")):
    for b in (250, 500, 1000, 2000, 4000):
        count(f"case-best-{t}-{b}", (PARTS[(PARTS["by"] == by) & (PARTS["budget"] == b)]["best"] == "replay + check").sum(), "results/benchmark/tuning_parts.csv",
              f"{by}s in which replay + check has a lower decision error than every reference gate, {b} calls")

for name, T in (("fresh", FRESH), ("strict", STRICT), ("public_only", PUBLIC)):
    for g in VALID:
        for b in SHOWN:
            num(f"{name.split('_')[0]}-err-{KEY[g]}-{b}", pct(T.loc[(g, b), "decision_error"]), f"results/benchmark/{name}.csv", f"decision_error, {g}, {b} calls")
    num(f"{name}-fb-max", pct(T.loc[(VALID, slice(None)), "false_block"].max()), f"results/benchmark/{name}.csv", "largest false_block of a valid gate")
for g in VALID:
    for b in SHOWN:
        num(f"ret-{KEY[g]}-{b}", pct(RETURNS.loc[(g, b), "shipped"]), "results/benchmark/returns.csv", f"returns to the earlier version that ship, {g}, {b} calls")
src = "results/benchmark/stability.csv"
for b in SHOWN:
    for sc, k in (("decision_error", "err"), ("miss_nonen", "miss")):
        x = STAB[(STAB["budget"] == b) & (STAB["score"] == sc)]
        for by, t in (("dataset", "ds"), ("group", "gr")):
            y = x[x["by"] == by]["best"]
            count(f"stab-{k}-replay-{t}-{b}", y.isin(["replay", "replay x3"]).sum(), src, f"{by}s in which a replay gate has the lowest {sc}, {b} calls")
src = "results/benchmark/transfer.csv"
count("repr-n", TRANSFER.loc["ours", "pairs"], src, "version pairs tested on every dataset")
num("repr-r", f"{TRANSFER.loc['ours', 'pearson']:.2f}", src, "Pearson correlation of the overall change on our items with its mean on the public datasets")
num("repr-rho", f"{TRANSFER.loc['ours', 'spearman']:.2f}", src, "the same, Spearman")
num("repr-sign", pct(TRANSFER.loc["ours", "same_direction"], 0), src, "version pairs with the same direction of change on our items and on average on the public datasets")
x = TRANSFER.drop(index="ours")["pearson"]
num("repr-r-lo", sgn(x.min() / 100, 2), src, f"Pearson correlation of a public dataset with the mean of the others, smallest ({x.idxmin()})")
num("repr-r-hi", f"{x.max():.2f}", src, f"the same, largest ({x.idxmax()})")
for b in SHOWN:
    num(f"repr-tau-{b}", f"{TRANSFER.loc['ours', f'kendall_tau_gates_{b}']:.2f}", src, f"Kendall tau between the order of the gates on our items and on average on the public datasets, {b} calls")
src = "results/benchmark/thresholds.csv"
for b in SHOWN:
    w = [min(VALID, key=lambda g: THR.loc[(e, g, b), "decision_error"]) for _, e in LEVELS]
    count(f"thr-replay-{b}", sum(g.startswith("replay") for g in w), src, f"threshold pairs (of 5) at which a replay gate has the lowest decision error, {b} calls")
A = pd.read_csv(ROOT / "results/benchmark/pool_resampled_aa_summary.csv").query("dataset == 'all'").set_index(["gate", "kind"])
src = "results/benchmark/pool_resampled_aa_summary.csv"
num("naive-fb", pct(A.loc[("G3", "naive"), "aa_rate"], 0), src, "false blocks of a traffic sample tested as if repeated units were independent")
num("clustered-fb", pct(A.loc[("G3", "clustered"), "aa_rate"], 0), src, "the same with the item-clustered test")
cfg = json.loads((ROOT / "configs/benchmark/default.json").read_text())
src = "configs/benchmark/default.json"
count("n-gates", len(cfg["gates"]), src, "reference gates, with always-ship")
count("n-valid", len(VALID), "results/benchmark/scores.csv", "valid gates that are ranked")
count("n-invalid", len(INVALID), "results/benchmark/scores.csv", "gates that block unchanged models clearly more often than the error level")
count("n-levels", len(cfg["levels"]["alphas"]), src, "error levels in the track that varies the level")
for k in ("release", "unchanged", "levels", "sequences"):
    count(f"rep-{k}", cfg["replicates"][k], src, f"replicates: {k}")
for k, x in (("case", GRID), ("strict", STRICT), ("fresh", FRESH)):
    f = f"results/benchmark/{'tuning_grid' if k == 'case' else k}.csv"
    count(f"rep-{k}", x["replicates"].max(), f, f"replicates per transition: {k}")
count("n-unchanged", S0.loc[("replay", 250), "n_unchanged"], "results/benchmark/scores.csv", "decisions on unchanged pairs per gate and budget")
one = D[(D["gate"] == "replay") & (D["budget"] == 250) & (D["traffic"] == MAIN)]
count("n-decisions", one["n"].sum(), "results/benchmark/decisions.csv", "decisions per gate and budget in the main track: transitions and unchanged pairs")
count("n-seq", SEQ.loc[("replay", "spent"), "sequences"], "results/benchmark/sequences.csv", "sequences of 20 unchanged pairs per gate")

CHOICES = read("tuning_choices")
x = CHOICES[CHOICES["held_out_by"] == "family"].drop_duplicates("held_out")
count("fam-n", len(x), "results/benchmark/tuning_choices.csv", "model families that are held out in turn")
count("fam-chosen-lo", x["releases_chosen_on"].min(), "results/benchmark/tuning_choices.csv", "fewest transitions on which settings are chosen when a family is held out")
count("fam-chosen-hi", x["releases_chosen_on"].max(), "results/benchmark/tuning_choices.csv", "most transitions on which settings are chosen when a family is held out")
assert x["releases_scored"].sum() == len(LAB), "the held-out families do not cover every transition exactly once"

src = "data/grading_audit/v2/summary.csv"
pop = json.loads((AUDIT_DIR / "population.json").read_text())
for key, k in (("audit-pop", "responses"), ("audit-n", "sampled"), ("audit-strata", "strata"), ("audit-regrade", "stored_grades_not_reproduced")):
    count(key, pop[k], "data/grading_audit/v2/population.json", k.replace("_", " "))
assert pop["responses"] == sum(n_resp.values()), "the audit does not cover the bank of the paper"
LAYER = {"pass": "pass", "fail": "fail", "sensitive": "sens", "long-unmarked": "long"}
for layer, k in LAYER.items():
    count(f"audit-pop-{k}", pop["responses_by_layer"][layer], "data/grading_audit/v2/population.json", f"responses of the bank in the layer {layer}")
    num(f"audit-share-{k}", pct(pop["responses_by_layer"][layer] / pop["responses"]), "data/grading_audit/v2/population.json", f"share of the bank in the layer {layer}")


def audit(key: str, by: str, level: str, judge: str, measure: str) -> None:
    r = AUDIT.loc[(by, level, judge, measure)]
    num(key, pct(r["estimate"]), src, f"{measure}, {judge}, {by} = {level}: weighted share of the bank")
    num(f"{key}-ci", f"[{pct(r['lo'])}, {pct(r['hi'])}]", src, "its 95% interval (Wilson, effective sample size)")
    count(f"{key}-k", r["events"], src, f"sampled responses with {measure}, {judge}, {by} = {level}")
    count(f"{key}-of", r["n"], src, f"sampled responses, {by} = {level}")


audit("audit-agree", "all", "all", "all", "judges_agree")
for k, m in (("misread", "misread"), ("change", "grade_change"), ("ff", "false_fail"), ("fp", "false_pass")):
    audit(f"audit-{k}", "all", "all", "consensus", m)
for j, t in (("judge_a", "a"), ("judge_b", "b")):
    audit(f"audit-change-{t}", "all", "all", j, "grade_change")
    audit(f"audit-none-{t}", "all", "all", j, "no_final_answer")
    num(f"audit-kappa-{t}", f"{AUDIT.loc[('all', 'all', f'program+{j}', 'grade_kappa'), 'estimate']:.2f}", src, f"weighted Cohen's kappa of the grades of the program and of {j}")
num("audit-kappa-judges", f"{AUDIT.loc[('all', 'all', 'judge_a+judge_b', 'grade_kappa'), 'estimate']:.2f}", src, "weighted Cohen's kappa of the grades of the two judges")
audit("audit-grade-agree", "all", "all", "judge_a+judge_b", "grade_agreement")
for by, levels in (("layer", LAYER), ("language", {l: l for l in LANGS}), ("family", {"qwen3": "qwen", "gemma3": "gemma", "llama3": "llama"}),
                   ("dataset", {d: d.replace("_", "") for d in DATASETS}), ("answer_type", {"choice": "choice", "int": "int", "id": "id", "span": "span"})):
    for level, k in levels.items():
        audit(f"audit-change-{k}", by, level, "consensus", "grade_change")
x = [AUDIT.loc[("language", l, "consensus", "grade_change"), "estimate"] for l in LANGS]
num("audit-change-lang-lo", pct(min(x)), src, "smallest confirmed changed-grade rate of a language")
num("audit-change-lang-hi", pct(max(x)), src, "largest confirmed changed-grade rate of a language")
x = [AUDIT.loc[("language", l, "all", "judges_agree"), "estimate"] for l in LANGS]
num("audit-agree-lang-lo", pct(min(x)), src, "smallest agreement of the judges in a language")
CATS = {"unmarked": "unmarked", "span_in_sentence": "span", "marker_not_final": "marker", "declined": "declined", "parser_defect": "defect"}
for c, k in CATS.items():
    audit(f"audit-cat-{k}", "posthoc_category", c, "consensus", "grade_change")
count("audit-cat-format-k", sum(AUDIT.loc[("posthoc_category", c, "consensus", "grade_change"), "events"] for c in ("unmarked", "span_in_sentence", "marker_not_final")), src,
      "confirmed changed grades of the sample in which the response breaks the answer format (post hoc kinds unmarked, span_in_sentence, marker_not_final)")
count("audit-cat-program-k", sum(AUDIT.loc[("posthoc_category", c, "consensus", "grade_change"), "events"] for c in ("declined", "parser_defect")), src,
      "confirmed changed grades of the sample that are defects of the program (post hoc kinds declined, parser_defect)")
num("audit-cat-program", pct(sum(AUDIT.loc[("posthoc_category", c, "consensus", "grade_change"), "estimate"] for c in ("declined", "parser_defect"))), src,
    "weighted share of the bank with a confirmed changed grade that is a defect of the program")
strict_diff = strict_all = 0
for ds in DATA:
    with np.load(ROOT / f"data/banks/bank_{ds}.npz") as a, np.load(ROOT / f"data/banks/bank_{ds}_strict.npz") as b:
        for k in ("fails__t", "fails__t0"):
            strict_diff, strict_all = strict_diff + int((a[k] != b[k]).sum()), strict_all + a[k].size
assert strict_all == sum(n_resp.values()), "the strict banks do not cover the bank of the paper"
num("strict-differs", pct(strict_diff / strict_all), "data/banks/*_strict.npz", "share of the responses on which the strict grader and the primary grader differ")

# ---- the third audit: parser v3.0
src = "data/grading_audit/v3"
P3 = json.loads((AUDIT3 / "population.json").read_text())
assert P3["responses"] == sum(n_resp.values()), "the third audit does not cover the bank of the paper"
S3 = pd.read_csv(AUDIT3 / "summary.csv").set_index(["by", "level", "judge", "measure"])
for k, m in (("n", "sampled"), ("reread", "readings_changed"), ("regraded", "grades_changed"), ("up", "wrong_to_right"), ("down", "right_to_wrong")):
    count(f"audit3-{k}", P3[m], src + "/population.json", m.replace("_", " "))
num("audit3-regraded-share", pct(P3["grades_changed"] / P3["responses"]), src + "/population.json", "share of the grades that parser v3.0 changed")
for k, judge, m in (("agree", "all", "judges_agree"), ("change", "consensus", "grade_change"), ("ff", "consensus", "false_fail"), ("fp", "consensus", "false_pass"),
                    ("change-a", "judge_a", "grade_change"), ("change-b", "judge_b", "grade_change"), ("misread", "consensus", "misread")):
    r = S3.loc[("all", "all", judge, m)]
    num(f"audit3-{k}", pct(r["estimate"]), src + "/summary.csv", f"{m}, {judge}: weighted share of the bank")
    num(f"audit3-{k}-ci", f"[{pct(r['lo'])}, {pct(r['hi'])}]", src + "/summary.csv", "its 95% interval (Wilson, effective sample size)")
    count(f"audit3-{k}-k", r["events"], src + "/summary.csv", f"sampled responses with {m}, {judge}")
count("audit3-bank", S3.loc[("all", "all", "consensus", "grade_change"), "n"], src + "/summary.csv", "responses of the part that estimates the rates for the bank")
for r in pd.read_csv(AUDIT3 / "parsers.csv").itertuples():
    if r.layer in ("all", "revised"):
        k = f"parser-{'new' if r.parser == 'v3.0' else 'old'}-{r.layer}"
        num(k, pct(r.estimate), src + "/parsers.csv", f"changed grades on which both judges agree, parser {r.parser}, {r.layer} responses")
        count(f"{k}-k", r.events, src + "/parsers.csv", f"the same, sampled responses of {r.n}")
        count(f"{k}-n", r.n, src + "/parsers.csv", "sampled responses")
later = pd.read_csv(AUDIT3 / "later_judges.csv").set_index(["judge", "measure"])      # a judge of another provider, added after the results were known
for k, judge, m in (("change", "judge_c", "grade_change"), ("ff", "judge_c", "false_fail"), ("fp", "judge_c", "false_pass"),
                    ("grade-a", "judge_a+judge_c", "grade_agreement"), ("grade-b", "judge_b+judge_c", "grade_agreement"),
                    ("agree", "judge_a+judge_b+judge_c", "judges_agree"), ("all", "judge_a+judge_b+judge_c", "confirmed_grade_change")):
    r = later.loc[(judge, m)]
    num(f"later-judge-{k}", pct(r["estimate"]), src + "/later_judges.csv", f"{m}, {judge}: weighted share of the bank")
    num(f"later-judge-{k}-ci", f"[{pct(r['lo'])}, {pct(r['hi'])}]", src + "/later_judges.csv", "its 95% interval (Wilson, effective sample size)")
x = pd.read_csv(AUDIT3 / "later_judges_harm.csv")
count("later-judge-inside", ((x["judged_from_v3_wilson_lo"] <= x["harm_v3"]) & (x["harm_v3"] <= x["judged_from_v3_wilson_hi"])).sum(), src + "/later_judges_harm.csv",
      "comparisons (of 4) in which the harm under parser v3.0 lies in the interval of the later judge")
HARM3 = pd.read_csv(AUDIT3 / "harm.csv")
CASE = {("mgsm", "zh"): "mz", ("mgsm", "sw"): "ms", ("ours", "zh"): "oz", ("ours", "sw"): "os"}
for r in HARM3.to_dict("records"):
    k = CASE[(r["dataset"], r["language"])]
    for name, text in (("v3", "parser v3.0"), ("v22", "parser v2.2")):
        num(f"harm-{k}-{name}", pct(r[f"harm_{name}"]), src + "/harm.csv", f"harm of 4-bit weights, {r['model']}, {r['language']}, {r['dataset']}, {text}, points")
        num(f"harm-{k}-{name}-0", pct(r[f"harm_{name}"], 0), src + "/harm.csv", "the same, rounded")
        num(f"harm-{k}-{name}-judged", sgn(r[f"judged_from_{name}"]), src + "/harm.csv", "the same as corrected by the judges")
        num(f"harm-{k}-{name}-judged-ci", ci(r[f"judged_from_{name}_wilson_lo"], r[f"judged_from_{name}_wilson_hi"]), src + "/harm.csv", "its 95% interval (Wilson, Newcombe)")
num("harm-diff-max", pct((HARM3["harm_v22"] - HARM3["harm_v3"]).max()), src + "/harm.csv", "largest fall of the measured harm of 4-bit weights from parser v2.2 to v3.0, points")
count("dev-n", len(pd.read_csv(AUDIT3 / "development/sample.csv")), src + "/development/sample.csv", "further responses used to develop parser v3.0")
inside = [r["judged_from_v3_wilson_lo"] <= r["harm_v3"] <= r["judged_from_v3_wilson_hi"] for r in HARM3.to_dict("records")]
count("harm-inside", sum(inside), src + "/harm.csv", "comparisons (of 4) in which the harm under parser v3.0 lies in the interval of the judges")

src = "data/benchmark/answer_first.csv"
F2 = FIRST.assign(k=FIRST["answer_first"] * FIRST["responses"], a=FIRST["wrong_first"] * FIRST["responses"], b=FIRST["wrong_final"] * FIRST["responses"])
F2 = F2.groupby(["dataset", "language", "configuration"])[["k", "a", "b", "responses"]].sum()
F2 = F2[["k", "a", "b"]].div(F2["responses"], axis=0).rename(columns={"k": "answer_first", "a": "wrong_first", "b": "wrong_final"})
for (ds, l), k in CASE.items():
    model = "llama31-8b" if l == "zh" else "qwen3-8b"
    x, y = (F2.loc[(ds, l, f"{model}-{v}")] for v in ("bf16", "q4"))
    num(f"first-{k}-16", pct(x["answer_first"], 0), src, f"responses that give the answer before the working, {model}-bf16, {l}, {ds}")
    num(f"first-{k}-4", pct(y["answer_first"], 0), src, f"the same with 4-bit weights")
    num(f"first-{k}-harm-first", pct(y["wrong_first"] - x["wrong_first"]), src, "harm of 4-bit weights if the first marked answer is graded, points")
    num(f"first-{k}-harm-final", pct(y["wrong_final"] - x["wrong_final"]), src, "harm of 4-bit weights under the grader, points")
for v, name in (("bf16", "16"), ("q4", "4")):
    x = [F2.loc[(ds, l, f"{'llama31-8b' if l == 'zh' else 'qwen3-8b'}-{v}"), "answer_first"] for ds, l in CASE]
    num(f"first-{name}-lo", pct(min(x), 0), src, f"smallest share of answers before the working in the four comparisons, {name} bits")
    num(f"first-{name}-hi", pct(max(x), 0), src, f"largest share of answers before the working in the four comparisons, {name} bits")
    num(f"first-gs-{name}", pct(F2.loc[("global_mmlu", "sw", f"qwen3-8b-{v}"), "answer_first"], 0), src, f"answers before the working, Qwen3-8B, Swahili, Global-MMLU, {name} bits")

src = "results/benchmark/label_noise.csv"
for ds, r in NOISE.iterrows():
    num(f"noise-{ds.replace('_', '')}", pct(r["harmful"], 0), src, f"unchanged pairs that the rule for harm calls harmful, {ds}")
num("noise-max", pct(NOISE.drop(index="all")["highest"].max(), 0), src, "the same, highest rate of one configuration")
src = "results/benchmark/repeated_responses.csv"
for g, k in (("stratified", "str"), ("per-language", "lang"), ("replay + check", "check")):
    for b in (1000, 4000, 8000):
        x = REPEAT.loc[(g, b)]["repeated"]
        num(f"repeat-{k}-{b}-ours", pct(x["ours"], 0), src, f"calls that return a response that the decision has seen before, {g}, {b} calls, our dataset")
        num(f"repeat-{k}-{b}-lo", pct(x.drop("ours").min(), 0), src, "the same, smallest rate of a public dataset")
        num(f"repeat-{k}-{b}-hi", pct(x.drop("ours").max(), 0), src, "the same, largest rate of a public dataset")
st = REPEAT.loc[("stratified", 4000)]["stored"]
count("stored-lo", st.drop("ours").min(), src, "stored gate responses of a pair of versions, public dataset with the fewest")
count("stored-hi", st.drop("ours").max(), src, "the same, public dataset with the most")
count("stored-ours", st["ours"], src, "the same, our dataset")

UGATES = [*[g for g in VALID if g != "replay x3"], MINE, FIXED]
UKEY = KEY | {MINE: "check", FIXED: "fixed"}
src = "results/benchmark/unseen_questions.csv"
for g in UGATES:
    for b in SHOWN:
        for q in ("same", "unseen", "all"):
            r = UNSEEN.loc[(g, b, q)]
            num(f"un-{UKEY[g]}-{b}-{q}", pct(r["decision_error"]), src, f"decision_error, {g}, {b} calls, questions: {q}")
        num(f"un-{UKEY[g]}-{b}-loss", pct(UNSEEN.loc[(g, b, "unseen"), "decision_error"] - UNSEEN.loc[(g, b, "same"), "decision_error"]), src, "unseen minus same, points")
        num(f"un-{UKEY[g]}-{b}-fb", pct(UNSEEN.loc[(g, b, "same"), "false_block"]), src, f"false_block, {g}, {b} calls, half of the questions")
src = "results/benchmark/unseen_questions_differences.csv"
for r in UDIFF.to_dict("records"):
    for f, s, d, lo, hi in ((r["first"], r["second"], r["diff"], r["lo"], r["hi"]), (r["second"], r["first"], -r["diff"], -r["hi"], -r["lo"])):
        k = f"un-d-{UKEY[f]}-{UKEY[s]}-{r['budget']}-{r['questions']}"
        num(k, sgn(d), src, f"decision_error, {f} minus {s}, {r['budget']} calls, questions: {r['questions']}, points")
        num(f"{k}-ci", ci(lo, hi), src, "95% interval of the difference above")
src = "results/benchmark/unseen_questions_splits.csv"
x = SPLITS[SPLITS["budget"] == 4000].pivot(index="split", columns="gate", values="unseen")
count("un-splits", len(x), src, "random splits of the questions")
count("un-check-ahead", (x[MINE] < x["stratified"]).sum(), src, "splits in which replay + check has a lower decision error than stratified on unseen questions, 4,000 calls")
same = SPLITS.groupby("split")["same_label"].first()
num("un-same-lo", pct(same.min(), 0), src, "transitions with the same label in both halves of the questions, lowest split")
num("un-same-hi", pct(same.max(), 0), src, "the same, highest split")

# the two gates of the case study at the settings of the reference gates
KEY2 = {**KEY, MINE: "check", FIXED: "fixed"}
NEW, SCORE2 = [MINE, FIXED], {MINE: OFF, FIXED: FIX_S}
for b in SHOWN:
    r = FIX_S.loc[b]
    for k, c in (("err", "decision_error"), ("errc", "decision_error_certified"), ("ship", "shipped_harm"), ("block", "blocked_harmless"), ("fb", "false_block"),
                 ("hid", "shipped_hidden")):
        num(f"fix-{k}-{b}", pct(r[c]), "results/gates/fixed_questions/scores.csv", f"{c}, fixed questions, {b} calls")
DS_MAX = {}                                                                         # highest rate of blocked unchanged pairs on one dataset
for g, folder in ((MINE, "replay_check"), (FIXED, "fixed_questions")):
    x = pd.read_csv(ROOT / "results/gates" / folder / "decisions.csv")
    x = x[(x["traffic"] == MAIN) & (x["kind"] == "unchanged")].groupby(["budget", "dataset"])[["blocks", "n"]].sum()
    DS_MAX[g] = float((x["blocks"] / x["n"]).max())
    num(f"{KEY2[g]}-ds-max", pct(DS_MAX[g]), f"results/gates/{folder}/decisions.csv", f"highest rate of blocked unchanged pairs on a single dataset, {g}, any budget")
FD = pd.read_csv(FIX / "differences.csv").query("score == 'decision_error'")
for x in FD[FD["first_budget"].isin(SHOWN) & (FD["first_budget"] == FD["second_budget"]) & FD["second"].isin(VALID)].to_dict("records"):
    k = f"fix-d-{KEY[x['second']]}-{x['first_budget']:.0f}"
    num(k, sgn(x["diff"]), "results/gates/fixed_questions/differences.csv", f"decision_error, fixed questions minus {x['second']}, points")
    num(f"{k}-ci", ci(x["lo"], x["hi"]), "results/gates/fixed_questions/differences.csv", "95% interval of the difference above")
    if x["hi"] < 0:                                                                 # the size, for sentences such as "better by 6.0 points"
        num(f"{k}-abs", pct(-x["diff"]), "results/gates/fixed_questions/differences.csv", "size of the difference above")
        num(f"{k}-abs-ci", ci(-x["hi"], -x["lo"]), "results/gates/fixed_questions/differences.csv", "95% interval of that size")

src = "results/benchmark/certain_only.csv"
GROUPS = {"quantization": "quant", "another model": "swap", "hidden harm": "hidden"}
for (g, part), x in ONLY.groupby(level=[0, 1]):
    count(f"only-{GROUPS[g]}-{part.split()[0]}-n", x["transitions"].iloc[0], src, f"{g}, harmful, labels: {part}")
    for (_, _, gate, b), v in x.iterrows():
        if b in SHOWN:
            num(f"only-{GROUPS[g]}-{part.split()[0]}-{KEY2[gate]}-{b}", pct(v["shipped"]), src, f"share that ships, {g}, labels: {part}, {gate}, {b} calls")
tests = ["per-language", "language+recurrence", "stratified"]                    # the reference gates with a test per language
for g in GROUPS:
    for part in ("certain", "uncertain", "all"):
        v = ONLY.loc[(g, part)]["shipped"].unstack("budget")[4000]
        for name, gates in (("tests", tests), ("valid", VALID)):
            num(f"only-{GROUPS[g]}-{part}-{name}-lo", pct(v[gates].min(), 0), src, f"{g}, labels: {part}, 4,000 calls, lowest of {', '.join(gates)}")
            num(f"only-{GROUPS[g]}-{part}-{name}-hi", pct(v[gates].max(), 0), src, "the same, highest")

src = "results/benchmark/label_checks.csv"
x, y = LCHECK.loc["released"], LCHECK.loc["all runs"]
for k in ("to_harmful", "to_harmless"):
    count(f"more-{k.replace('_', '-')}", y[k].iloc[0], src, f"labels that change {k.replace('_', ' ')} if the 24 later runs are added to the reference runs")
count("more-flips", y["to_harmful"].iloc[0] + y["to_harmless"].iloc[0], src, "labels that change if the 24 later runs are added to the reference runs")
num("more-max-move", pct((x["decision_error"] - y["decision_error"]).abs().loc[VALID].max()), src, "largest change of a decision error through these labels, valid reference gates, points")
num("more-max-move-all", pct((x["decision_error"] - y["decision_error"]).abs().max()), src, "the same, with the two gates of the case study")
for name, lab in (("more", "all runs"), ("sim", "simultaneous")):
    v = LCHECK.loc[lab]
    count(f"{name}-cert-harm", v["certain_harmful"].iloc[0], src, f"harmful transitions with a certain label, {lab}")
    count(f"{name}-cert-harmless", v["certain_harmless"].iloc[0], src, f"harmless transitions with a certain label, {lab}")
    count(f"{name}-cert", v["certain_harmful"].iloc[0] + v["certain_harmless"].iloc[0], src, f"transitions with a certain label, {lab}")
    for g in (*VALID, *NEW):
        for b in SHOWN:
            num(f"{name}-err-{KEY2[g]}-{b}", pct(v.loc[(g, b), "decision_error"]), src, f"decision_error, labels: {lab}, {g}, {b} calls")
            num(f"{name}-errc-{KEY2[g]}-{b}", pct(v.loc[(g, b), "decision_error_certified"]), src, f"decision_error_certified, labels: {lab}, {g}, {b} calls")
over = (MORE["all_runs"] > np.where(MORE["quantity"] == "d_pop", 0.01, 0.02)).groupby([MORE["dataset"], MORE["pair"]]).any()
still = pd.MultiIndex.from_frame(LAB[["dataset", "pair"]]).map(over)
for ch, k in (("quantization", "quant"), ("model_swap", "swap")):
    count(f"more-{k}-stay", (harm & (LAB["change"] == ch) & still).sum(), "results/benchmark/labels_30_runs.csv", f"harmful transitions that stay harmful with the later runs, {ch}")
lang = MORE[MORE["quantity"] != "d_pop"]
count("more-changes", (lang["runs"] > 10).sum(), "results/benchmark/labels_30_runs.csv", "changes in a language that rest on the later runs as well")
count("more-changes-all", len(lang), "results/benchmark/labels_30_runs.csv", "changes in a language")

src = "results/benchmark/later_runs.csv"
x = LR.loc[("later", "stratified", 4000)]
for k in ("transitions", "harmful", "unchanged_pairs"):
    count(f"later-n-{k.replace('_', '-')}", x[k], src, f"{k} on public datasets with 24 later runs per item in every language")
count("later-n-public", (LAB["dataset"] != "ours").sum(), "data/tables/release_pairs.csv", "transitions on public datasets")
for (pool, g, b), v in LR.iterrows():
    num(f"later-{pool}-{KEY2[g]}-{b}", pct(v["decision_error"]), src, f"decision_error, runs: {pool}, {g}, {b} calls")
    num(f"later-{pool}-fb-{KEY2[g]}-{b}", pct(v["false_block"]), src, f"false_block, runs: {pool}, {g}, {b} calls")
src = "results/benchmark/later_runs_differences.csv"
for (g, b, what, sc_), v in LRD.iterrows():
    if sc_ == "decision_error" and b in SHOWN and not (g == "stratified" and "minus stratified" in what):
        k = f"later-d-{KEY2[g]}-{b}-{ {'later minus stored': 'pools', 'minus stratified, stored': 'str-stored', 'minus stratified, later': 'str-later'}[what]}"
        num(k, sgn(v["diff"]), src, f"decision_error, {g}, {b} calls, {what}, points")
        num(f"{k}-ci", ci(v["lo"], v["hi"]), src, "95% interval of the difference above")
        if v["hi"] < 0:
            num(f"{k}-abs", pct(-v["diff"]), src, "size of the difference above")
            num(f"{k}-abs-ci", ci(-v["hi"], -v["lo"]), src, "95% interval of that size")
src = "results/benchmark/repeated_responses.csv"
x = LATER.loc[("stratified", 4000)].drop("ours")
num("later-repeat-lo", pct(x["repeated"].min(), 0), src, "calls that repeat a response, stratified, 4,000 calls, 24 later runs per item, smallest rate of a public dataset")
num("later-repeat-hi", pct(x["repeated"].max(), 0), src, "the same, largest rate")

src = "results/benchmark/check_sample.csv"
for g, k in (("equal shares", "equal"), ("traffic shares", "traffic")):
    for b in SHOWN:
        v = SPLIT.loc[(g, b)]
        num(f"split-{k}-{b}", pct(v["decision_error"]), src, f"decision_error, replay + check with {g} in the sample, {b} calls")
        num(f"split-d-{k}-{b}", sgn(v["decision_error_diff"]), src, "the same minus the released split, points")
        num(f"split-d-{k}-{b}-ci", ci(v["decision_error_diff_lo"], v["decision_error_diff_hi"]), src, "95% interval of the difference above")
src = "results/benchmark/check_calls.csv"
for b in SHOWN:
    v = CALLS.xs(b, level="budget")
    num(f"split-sample-{b}-lo", pct((v["sample"] / b).min(), 0), src, f"share of {b} calls that replay + check spends on its sample, lowest dataset")
    num(f"split-sample-{b}-hi", pct((v["sample"] / b).max(), 0), src, "the same, highest dataset")
num("split-en", pct(CALLS.loc[("ours", 4000), "share_en"], 0), src, "share of English in the sample of replay + check, five languages")
num("split-other", pct(CALLS.loc[("ours", 4000), "share_sw"]), src, "share of every other language, five languages")

src = "results/benchmark/clusters.csv"
CLAIM = {("replay", "language+recurrence", "decision_error"): "rep-lr", ("replay", "stratified", "decision_error"): "rep-str",
         ("replay", "stratified", "blocked_harmless"): "rep-str-block", ("representative", "stratified", "shipped_hidden"): "pop-str-hidden",
         (MINE, "stratified", "decision_error"): "check-str", (FIXED, MINE, "decision_error"): "fixed-check"}
UNIT = {"candidate configuration": "conf", "candidate checkpoint": "ck", "pair of checkpoints": "pair"}
for v in CLUST.to_dict("records"):
    k = f"dep-{CLAIM[v['first'], v['second'], v['score']]}"
    if v["resampled"] == "candidate configuration":
        num(k, sgn(v["diff"]), src, f"{v['score']}, {v['first']} minus {v['second']}, {v['budget']} calls, points")
    num(f"{k}-{UNIT[v['resampled']]}-ci", ci(v["lo"], v["hi"]), src, f"95% interval, resampled: {v['resampled']}")
src = "results/benchmark/leave_out.csv"
for (f, g, sc_), x in LEAVE.groupby(["first", "second", "score"]):
    num(f"dep-{CLAIM[f, g, sc_]}-min", sgn(x["diff"].min()), src, f"{sc_}, {f} minus {g}, lowest value without one deployed model, family, checkpoint or dataset, points")
    num(f"dep-{CLAIM[f, g, sc_]}-max", sgn(x["diff"].max()), src, "the same, highest value")
count("dep-parts", LEAVE[["left_out", "part"]].drop_duplicates().shape[0], src, "parts that are left out one at a time")

# ---- which harmless transitions replay blocks, how large its suite has to be, how low the error can be, and what early stopping saves
src = "results/benchmark/harmless.csv"
for g in (*VALID, *NEW):
    for b in SHOWN:
        v = CALM.loc[(g, b)]
        num(f"calm-{KEY2[g]}-{b}", pct(v["mean"]), src, f"blocked_harmless, {g}, {b} calls: mean over the harmless transitions")
        num(f"calm-{KEY2[g]}-{b}-ci", ci(v["lo"], v["hi"]), src, "95% interval of the mean above")
        num(f"calm-{KEY2[g]}-{b}-median", pct(v["median"]), src, "the median over the harmless transitions")
        num(f"calm-{KEY2[g]}-{b}-certain", pct(v["mean_certain"]), src, f"the mean over the {int(v['certain'])} harmless transitions with a certain label")
        num(f"calm-{KEY2[g]}-{b}-top", pct(v["share_of_top_3"], 0), src, "share of these blocks on the three transitions that are blocked most")
assert set(CALM.loc[("replay", 4000), "top_5_deployed"].split(", ")) == {"qwen3-8b-bf16"}        # the text says so
src = "results/benchmark/harmless_without.csv"
v = WITHOUT.loc[("qwen3-8b-bf16", "replay", 4000)]
count("without-n", v["transitions"], src, "transitions whose deployed model is not Qwen3-8B")
count("without-harmless", v["harmless"], src, "the same, harmless")
for g in (*VALID, *NEW):
    for b in SHOWN:
        v = WITHOUT.loc[("qwen3-8b-bf16", g, b)]
        for k, c in (("err", "decision_error"), ("block", "blocked_harmless")):
            num(f"without-{k}-{KEY2[g]}-{b}", pct(v[c]), src, f"{c}, {g}, {b} calls, without the transitions from Qwen3-8B")
            num(f"without-{k}-{KEY2[g]}-{b}-ci", ci(v[f"{c}_lo"], v[f"{c}_hi"]), src, "95% interval of the value above")
            if g != "stratified":
                num(f"without-d-{k}-{KEY2[g]}-{b}", sgn(v[f"{c}_minus_stratified"]), src, "the value minus that of stratified, points")
                num(f"without-d-{k}-{KEY2[g]}-{b}-abs", pct(abs(v[f"{c}_minus_stratified"])), src, "size of the difference above")
                num(f"without-d-{k}-{KEY2[g]}-{b}-ci", ci(v[f"{c}_minus_stratified_lo"], v[f"{c}_minus_stratified_hi"]), src, "95% interval of the difference above")
src = "results/benchmark/production_volume.csv"
VKEY = {"replay": "rep", "replay x3": "repx", "language+recurrence": "lr", "stratified": "str", MINE: "check"}
for (b, n, size, g), v in VOLUME.iterrows():
    if size == 300:
        num(f"vol-{VKEY[g]}-{b}-{n}", pct(v["decision_error"]), src, f"decision_error, {g}, {b} calls, suite from {n} graded production answers")
        num(f"vol-d-{VKEY[g]}-{b}-{n}", sgn(v["difference"]), src, f"the same minus {v['best_without_suite']}, the best reference gate without a suite, points")
        num(f"vol-d-{VKEY[g]}-{b}-{n}-ci", ci(v["difference_lo"], v["difference_hi"]), src, "95% interval of the difference above")
        num(f"vol-lead-{VKEY[g]}-{b}-{n}", sgn(-v["difference"]), src, "the difference above with the opposite sign")
        num(f"vol-lead-{VKEY[g]}-{b}-{n}-ci", ci(-v["difference_hi"], -v["difference_lo"]), src, "95% interval of that value")
for n in (250, 500, 1000, 4000, 40000):
    v = VOLUME.loc[(250, n, 300, "replay")]
    count(f"vol-tests-{n}", round(v["tests"]), src, f"tests in a suite from {n} graded production answers, mean")
for b in SHOWN:
    v = VOLUME.loc[(b, 4000, 300, "replay")]
    num(f"vol-none-{b}", pct(v["best_without_suite_error"]), src, f"lowest decision error of a reference gate without a suite, {b} calls ({v['best_without_suite']})")
num("vol-cap-move", pct(max(abs(VOLUME.loc[(b, 40000, 5000, g), "decision_error"] - VOLUME.loc[(b, 40000, 300, g), "decision_error"]) for b in SHOWN for g in VKEY)), src,
    "largest change of a decision error if the suite may have 5,000 instead of 300 tests, 40,000 production answers, points")
src = "results/benchmark/noise_floor.csv"
for k, name in (("separate", "separate runs"), ("gate", "all gate runs"), ("true", "true classes")):
    v = FLOOR.loc[name]
    num(f"floor-{k}", pct(v["decision_error"]), src, f"decision error against the labels: {name}")
    num(f"floor-{k}-ci", ci(v["decision_error_lo"], v["decision_error_hi"]), src, "95% interval of the value above")
src = "results/benchmark/early_stopping.csv"
for g, k in ((EARLY, "early"), ("one look", "one"), ("peeking", "peek")):
    for b in SHOWN:
        v = LOOKS.loc[(g, b)]
        for c, name in (("err", "decision_error"), ("fb", "false_block"), ("ship", "shipped_harm"), ("block", "blocked_harmless")):
            num(f"look-{k}-{c}-{b}", pct(v[name]), src, f"{name}, {g}, {b} calls")
        for c in ("harmful", "harmless"):
            count(f"look-{k}-calls-{c}-{b}", round(v[f"calls_{c}"]), src, f"mean calls on {c} transitions, {g}, budget of {b} calls")
for b in SHOWN:
    v, one = LOOKS.loc[(EARLY, b)], LOOKS.loc[("one look", b)]
    num(f"look-saved-{b}", pct(1 - v["calls_harmful"] / one["calls_harmful"], 0), src, f"calls saved on harmful transitions by stopping early, budget of {b} calls")
    num(f"look-d-{b}", sgn(v["minus_one_look"]), src, "decision error of early stopping minus that of the same tests with one look, points")
    num(f"look-d-{b}-ci", ci(v["minus_one_look_lo"], v["minus_one_look_hi"]), src, "95% interval of the difference above")
src = "results/gates/early_stopping/scores.csv"
for b in SHOWN:
    for k, c in (("err", "decision_error"), ("ship", "shipped_harm"), ("block", "blocked_harmless"), ("fb", "false_block"), ("hid", "shipped_hidden")):
        num(f"early-{k}-{b}", pct(ES_S.loc[b, c]), src, f"{c}, early stopping, {b} calls")
src = "results/benchmark/alarm.csv"
AKEY = {"past failures": "past", "sample, traffic weights": "sample", "sample, equal weights": "plain", "none": "none"}
for (split, alarm, b), v in ALARM.iterrows():
    if b in SHOWN:
        k = f"alarm-{AKEY[alarm]}-{b}" + ("-equal" if split == "equal shares" else "")
        num(k, pct(v["decision_error"]), src, f"decision_error, replay + check, alarm: {alarm}, {split}, {b} calls")
        if alarm != "past failures":
            num(f"{k}-d", sgn(v["minus_past_failures"]), src, "the same minus the gate with past failures, points")
            num(f"{k}-d-ci", ci(v["minus_past_failures_lo"], v["minus_past_failures_hi"]), src, "95% interval of the difference above")

# ---- the prompt track: transitions that played no part in the design of a gate, with predictions that were fixed before
src, KEY3 = "results/prompt_changes/labels.csv", {**KEY2, EARLY: "early", **{g: KEY[g] for g in INVALID}, "always-ship": "ship"}
PTL = PT["labels"].assign(dataset=PT["labels"]["dataset"].str.removeprefix("prompts_"))
PTE, PTC = (PTL.pivot(index=["dataset", "pair"], columns="quantity", values=v) for v in ("estimate", "class"))
over = pd.DataFrame({q: PTE[q] > (0.01 if q == "d_pop" else 0.02) for q in PTE})
PT_HARM = over.any(axis=1)
PT_HIDDEN = PT_HARM & ~over["d_pop"] & ~over["d_en"]
PT_CERT = pd.Series(np.where(PT_HARM, (PTC == "regression").any(axis=1), ((PTC == "absence") | PTC.isna()).all(axis=1)), index=PTC.index)
for key, x, how in (("n", PT_HARM.notna(), "transitions of the prompt track"), ("harm", PT_HARM, "harmful ones"), ("harmless", ~PT_HARM, "harmless ones"),
                    ("hidden", PT_HIDDEN, "harmful ones with neither the average nor English above its threshold"), ("harm-cert", PT_HARM & PT_CERT, "harmful ones with a certain label"),
                    ("harmless-cert", ~PT_HARM & PT_CERT, "harmless ones with a certain label"), ("better", PTE["d_pop"] < -0.01, "transitions that improve the average by more than one point")):
    count(f"pt-{key}", x.sum(), src, how)
PT_BANKS = [Bank.load(ROOT / f"data/banks/prompts_{d}.npz") for d in DATASETS]
count("pt-responses", sum(b.fails["t"][0].size * len(b.manifest["collected_for_this_track"]) for b in PT_BANKS), "data/banks/prompts_*.npz", "responses collected for the prompt track")
num("pt-largest", pct(PTE["d_pop"].abs().max()), src, "largest overall change in either direction, points")
num("pt-median", pct(PTE["d_pop"].abs().median()), src, "median absolute value of the overall change, points")
num("pt-median-signed", sgn(PTE["d_pop"].median()), src, "median overall change with its sign, points")
count("pt-uncertain", (~PT_CERT).sum(), src, "transitions with an uncertain label")
count("pt-cert", PT_CERT.sum(), src, "transitions with a certain label")
src = "results/prompt_changes/scores.csv"
for (g, b), v in PT_S.iterrows():
    for k, c in (("err", "decision_error"), ("ship", "shipped_harm"), ("block", "blocked_harmless"), ("fb", "false_block"), ("hid", "shipped_hidden")):
        num(f"pt-{k}-{KEY3[g]}-{b}", pct(v[c]), src, f"{c}, {g}, {b} calls, prompt track")
num("pt-valid-fb-max", pct(max(PT_S.loc[(g, b), "false_block"] for g in (*VALID, *NEW, EARLY) for b in SHOWN)), src, "highest rate of blocked unchanged pairs of a valid gate, prompt track")
src = "results/prompt_changes/predictions.csv"
for v in PT["predictions"].to_dict("records"):
    k = f"pt-p{v['prediction']}-{KEY3[v['second']]}"
    num(k, sgn(v["difference"]), src, f"prediction {v['prediction']}: {v['score']}, {v['first']} minus {v['second']}, {v['budget']} calls, points")
    num(f"{k}-ci", ci(v["lo"], v["hi"]), src, "95% interval of the difference above")
    num(f"{k}-abs", pct(abs(v["difference"])), src, "size of the difference above")
    num(f"{k}-abs-ci", ci(*sorted((v["lo"], v["hi"]))) if v["difference"] >= 0 else ci(-v["hi"], -v["lo"]), src, "its 95% interval, with the sign of that size")
    num(f"{k}-verdict", v["verdict"], src, "verdict by the rule of the protocol")
for k in ("clear", "holds", "does not hold", "not tested"):
    count(f"pt-verdict-{k.replace(' ', '-')}", (PT["predictions"]["verdict"] == k).sum(), src, f"comparisons with the verdict: {k}")
count("pt-comparisons", len(PT["predictions"]), src, "comparisons of the five predictions")
src = "results/prompt_changes/after.csv"                                       # chosen after the outcomes were known
PTA = PT["after"]
for v in PTA[PTA["part"] == "comparison"].to_dict("records"):
    k = f"pt-d-err-{KEY3[v['first']]}-{KEY3[v['second']]}-{v['budget']}"
    num(k, sgn(v["difference"]), src, f"decision error, {v['first']} minus {v['second']}, {v['budget']} calls, prompt track, points")
    num(f"{k}-ci", ci(v["lo"], v["hi"]), src, "95% interval of the difference above")
    num(f"{k}-abs", pct(abs(v["difference"])), src, "size of the difference above")
cut = PTA[PTA["part"] == "leave out"]
count("pt-cuts", cut["without"].nunique(), src, "datasets and deployed models that are left out in turn")
count("pt-cuts-comparisons", len(cut), src, "comparisons of the predictions, over all of them")
count("pt-cuts-sign", cut["verdict"].isin(["clear", "holds"]).sum(), src, "of these, comparisons with the predicted sign")
for p in sorted(cut["prediction"].unique()):
    count(f"pt-cuts-p{int(float(p))}-clear", cut[cut["prediction"] == p].groupby("without")["verdict"].agg(lambda x: (x == "clear").all()).sum(), src, f"of the parts, those in which every comparison of prediction {int(float(p))} is clear")
src, X = "results/prompt_changes/answer_length.csv", PT["answer_length"].set_index("configuration")["more_than_twice"]
for k, what in (("english", "the English instruction"), ("last", "the instruction last"), ("short", "the short instruction")):
    x = X[X.index.str.endswith(f"-{k}")]
    num(f"pt-long-{k}-lo", pct(x.min(), 0), src, f"XQuAD answers more than twice as long as the reference answer with {what}, lowest of three models")
    num(f"pt-long-{k}-hi", pct(x.max(), 0), src, "the same, highest of three models")
src, w = "results/prompt_changes/decisions.csv", PT["decisions"]
w = w[(w["kind"] == "release") & (w["budget"] == 4000) & (w["gate"] == "replay")].set_index(["dataset", "pair"])
rate = (w["blocks"] / w["n"]).rename(index=lambda d: d.removeprefix("prompts_"), level=0)[~PT_HARM].sort_values(ascending=False)
num("pt-calm-rep-4000-median", pct(rate.median()), src, "median rate at which replay blocks a harmless transition, 4000 calls, prompt track")
num("pt-calm-rep-4000-top", pct(rate.iloc[:4].sum() / rate.sum(), 0), src, "share of the four most blocked harmless transitions in all these blocks")
count("pt-calm-rep-4000-uncertain", (~PT_CERT[rate.index[:4]]).sum(), src, "of these four, those with an uncertain label")
count("pt-calm-rep-4000-qwen", rate.index[:4].get_level_values("pair").str.startswith("qwen3-8b").sum(), src, "of these four, those that start from Qwen3-8B")
src = "results/prompt_changes/label_changes.csv"                               # chosen after the outcomes were known
for (part, n), x in PT["label_changes"].groupby(["part", "changed"]):            # the same for every pair of gates
    assert x["sets"].nunique() == 1
    if part == "worst case":
        count(f"pt-flip-sets-{n:.0f}", x["sets"].iloc[0], src, f"choices of {n:.0f} of the uncertain labels")
    else:
        num("pt-flip-redrawn-changed", f"{n:.1f}", src, "mean number of labels of the track that differ in a label set that is drawn anew")
        count("pt-flip-draws", x["sets"].iloc[0], src, "label sets drawn anew")
for (g, h), x in PT["label_changes"].groupby(["first", "second"], sort=False):
    k, worst, new = f"pt-flip-{KEY3[g]}-{KEY3[h]}", x[x["part"] == "worst case"].set_index("changed"), x[x["part"] == "redrawn"].iloc[0]
    num(k, sgn(new["lead"]), src, f"lead of {g} over {h}: decision error of the second minus the first, 4,000 calls, points")
    for n, v in worst.iterrows():
        num(f"{k}-{n:.0f}", sgn(v["value"]), src, f"the same with {n:.0f} of the uncertain labels wrong, for the choice that hurts most")
        count(f"{k}-{n:.0f}-lost", v["not_positive"], src, f"choices of {n:.0f} of the uncertain labels that turn the lead around")
    count(f"{k}-lasts", max(n for n, v in worst.iterrows() if v["value"] > 0), src, "largest number of wrong uncertain labels at which the lead stays positive for every choice")
    num(f"{k}-redrawn", sgn(new["value"]), src, "mean lead over label sets drawn anew from the failure rates of all stored runs")
    num(f"{k}-redrawn-ci", ci(new["lo"], new["hi"]), src, "95% range of the lead over these label sets")
    num(f"{k}-redrawn-share", pct(1 - new["not_positive"] / new["sets"], 0), src, "share of these label sets in which the lead is positive")
src = "results/prompt_changes/server_check.csv"
for c, x in PT["server_check"].groupby("configuration"):
    d = (x["difference"] * x["items"]).sum() / x["items"].sum()
    se = ((x["standard_error"] * x["items"]) ** 2).sum() ** 0.5 / x["items"].sum()
    k = f"pt-server-{c.split('-')[0]}"
    count(f"{k}-n", x["items"].sum(), src, f"items that {c} answered again with the old prompt and seed")
    num(k, sgn(d), src, "failure rate of the repeated runs minus that of the stored runs, points")
    num(f"{k}-ci", ci(d - 1.96 * se, d + 1.96 * se), src, "95% interval of the difference above")
    num(f"{k}-changed", pct((x["different_outcomes"] * x["items"]).sum() / x["items"].sum()), src, "outcomes that differ from the stored run")
    num(f"{k}-between", pct((x["different_between_stored_runs"] * x["items"]).sum() / x["items"].sum()), src, "outcomes that differ between two stored runs of an item")

(OUT / "numbers.tex").write_text("% generated by reproduction/generate_tables.py; do not edit\n" + "".join(
    f"\\expandafter\\def\\csname num@{k}\\endcsname{{{n['value']}}}\n" for k, n in NUM.items()))
pd.DataFrame(NUM.values()).to_csv(OUT / "numbers.csv", index=False)


# ------------------------------------------------------------------------------------------------ tables
def table(name: str, lines: list[str]) -> None:
    (OUT / f"tab_{name}.tex").write_text("% generated by reproduction/generate_tables.py; do not edit\n" + "\n".join(lines) + "\n")


def row(*cells) -> str:
    return " & ".join(map(str, cells)) + " \\\\"


def best(values: list[float], among: list[bool] | None = None, d: int = 1) -> list[str]:
    """Percentages, with the lowest one (or every one that rounds to it) in bold."""
    low = min(v for v, a in zip(values, among or [True] * len(values)) if a)
    return [bold(pct(v, d), (among or [True] * len(values))[i] and round(100 * v, d) == round(100 * low, d)) for i, v in enumerate(values)]


def columns(gates: list[str], spec: list, mark: bool = True) -> dict[str, list[str]]:
    """Cells of a table with one row per gate. spec: list of (values by gate, bold the lowest?)."""
    cells = {g: [] for g in gates}
    for values, m in spec:
        v = [values[g] for g in gates]
        for g, c in zip(gates, best(v) if m and mark else [pct(x) for x in v]):
            cells[g].append(c)
    return cells


col = lambda sc, b, T=S0: T.xs(b, level="budget")[sc]  # noqa: E731

rows = []
for ds in DATASETS:
    w, lab = load_world(ds), LAB[LAB["dataset"] == ds]
    pools = "/".join(str(len(p)) for p in (w.pools.select, w.pools.gate, w.pools.truth))
    rows.append(row(DATA[ds], len(w.langs), f"{w.n:,}", len(banks[ds].configs), pools, f"{n_resp[ds]:,}", len(lab), int(lab["harmful"].sum())))
table("bank", [*rows, "\\midrule", row("All", 5, f"{int(ITEMS['used'].sum()):,}", NUM["n-config"]["value"], "", f"{sum(n_resp.values()):,}", len(LAB), int(harm.sum()))])

def both(sc: str, b: int) -> pd.Series:
    """A score of the reference gates and of the submitted gates."""
    if sc.startswith("mixup"):
        return pd.concat([col(sc, b, SEP), pd.Series({MINE: OFF_SEP.loc[b, sc], FIXED: FIX_SEP.loc[b, sc], EARLY: ES_SEP.loc[b, sc]})])
    return pd.concat([col(sc, b), pd.Series({g: SCORE2[g].loc[b, sc] for g in SUBMITTED})])


NAME |= {MINE: "\\emph{replay + check}", FIXED: "\\emph{fixed questions}", EARLY: "\\emph{early stopping}"}
SUBMITTED = [*NEW, EARLY]
SCORE2[EARLY] = ES_S
for g in SUBMITTED:
    assert all(SCORE2[g].loc[b, "false_block_lo"] <= 0.05 for b in SHOWN), g        # all are empirically valid
out = []
for gates, mark in (([*VALID, *SUBMITTED], True), (INVALID, False)):
    spec = [(both(sc, b), sc != "false_block") for b in SHOWN for sc in ("false_block", "shipped_harm", "blocked_harmless", "decision_error", "decision_error_certified")]
    c = columns(gates, spec, mark)
    mix = columns(gates, [(both("mixup_harmless", b), True) for b in (250, 4000)], mark)
    lines = [row(nm(g), *c[g], *mix[g], f"{both('calls', 4000)[g]:,.0f}") for g in gates]
    out += [*lines[:-3], "\\midrule", *lines[-3:], "\\midrule"] if mark else lines
table("main", out)

# suites from less or more production data: decision error, and the best reference gate that needs no suite
VOL = (250, 500, 1000, 4000, 40000)
rows = []
for b in (250, 4000):
    for g in ("replay", "replay x3", MINE):
        rows.append(row(f"{b:,}" if g == "replay" else "", nm(g), *(
            bold(pct(v), v < VOLUME.loc[(b, 4000, 300, "replay"), "best_without_suite_error"]) for v in (VOLUME.loc[(b, n, 300, g), "decision_error"] for n in VOL)),
            pct(VOLUME.loc[(b, 4000, 300, "replay"), "best_without_suite_error"]) if g == "replay" else ""))
    rows += ["\\midrule"] if b == 250 else []
table("volume", rows)
rows = []                                                          # the same tests with one look and with a look after every batch
for g, name in (("one look", "one look at the end"), (EARLY, nm(EARLY)), ("peeking", "repeated ordinary test")):
    cells = []
    for b in SHOWN:
        v = LOOKS.loc[(g, b)]
        cells += [pct(v["false_block"]), pct(v["decision_error"]), f"{v['calls_harmful']:,.0f}"]
    rows.append(row(name, *cells))
table("early", rows)
rows = []
for split in ("released split", "equal shares"):
    for alarm, name in (("past failures", "past failures"), ("sample, traffic weights", "the sample, traffic weights"), ("sample, equal weights", "the sample, equal weights"), ("none", "no alarm")):
        cells = []
        for b in SHOWN:
            v = ALARM.loc[(split, alarm, b)]
            cells += [pct(v["decision_error"]), "" if alarm == "past failures" else f"{sgn(v['minus_past_failures'])} {ci(v['minus_past_failures_lo'], v['minus_past_failures_hi'])}"]
        rows.append(row(split.replace(" split", "") if alarm == "past failures" else "", name, *cells))
    rows += ["\\midrule"] if split == "released split" else []
table("alarm", rows)
rows = []                                                          # blocked harmless transitions: mean, interval, median, and without one model
for g in (*VALID, *NEW):
    cells = []
    for b in (250, 4000):
        v, w = CALM.loc[(g, b)], WITHOUT.loc[("qwen3-8b-bf16", g, b)]
        d = "" if g == "stratified" else f"{sgn(w['decision_error_minus_stratified'])} {ci(w['decision_error_minus_stratified_lo'], w['decision_error_minus_stratified_hi'])}"
        cells += [f"{pct(v['mean'])} {ci(v['lo'], v['hi'])}", pct(v["median"]), pct(w["blocked_harmless"]), pct(w["decision_error"]), d]
    rows.append(row(nm(g), *cells))
table("harmless", [*rows[:-2], "\\midrule", *rows[-2:]])

def grouped(c: dict) -> list[str]:
    """The rows of the valid reference gates, a line, and the rows of the two gates of the case study."""
    return [*(row(nm(g), *c[g]) for g in VALID), "\\midrule", *(row(nm(g), *c[g]) for g in NEW)]


c = columns([*VALID, *NEW], [(both("miss_nonen", b), True) for b in SHOWN] + [(both("miss_certified", 4000), True)]
            + [(both("shipped_hidden", b), True) for b in SHOWN] + [(both("shipped_hidden_certified", 4000), True)])
table("languages", grouped(c))


def under(share: int, b: int):
    return S[(S["traffic"] == f"english-{share}") & (S["budget"] == b)].set_index("gate")["decision_error"]


for b in (250, 4000):
    c = columns(VALID, [(x, True) for x in (col("decision_error", b), under(20, b), under(95, b), THR.xs((0.01, b), level=("eps_lang", "budget"))["decision_error"],
                                            THR.xs((0.10, b), level=("eps_lang", "budget"))["decision_error"], col("decision_error_certified", b),
                                            col("decision_error", b, STRICT), col("decision_error", b, FRESH))])
    table(f"robust_{b}", [row(nm(g), *c[g]) for g in VALID])

rows = []                                                          # one row per budget; the last column is a paired difference
for b in (250, 500, 1000, 2000, 4000):
    e = {g: HELD.loc[("dataset", b, g), "decision_error"] for g in ROWS}
    r = HELD.loc[("dataset", b, "best reference gate")]
    rows.append(row(f"{b:,}", *(bold(pct(e[g]), e[g] == min(e.values())) for g in ("best reference gate", "without the check", "replay + check", "tuned")),
                    f"{sgn(r['tuned_minus'])} {ci(r['tuned_minus_lo'], r['tuned_minus_hi'])}"))
table("case", rows)

LETTER = {"representative": "R", "balanced": "B", "per-language": "L", "language+recurrence": "LR", "stratified": "S"}
error = lambda T: T["decision_error"]  # noqa: E731
CHECKS = [("Default setting", error(S0)), ("20\\% English traffic", error(S[S["traffic"] == "english-20"].set_index(["gate", "budget"]))),
          ("60\\% English traffic", error(S[S["traffic"] == "english-60"].set_index(["gate", "budget"]))),
          ("95\\% English traffic", error(S[S["traffic"] == "english-95"].set_index(["gate", "budget"]))),
          ("Harm: 0.5 / 1 point", error(THR.xs(0.01, level="eps_lang"))), ("Harm: 5 / 10 points", error(THR.xs(0.10, level="eps_lang"))),
          ("Certain transitions only", S0["decision_error_certified"]), ("Public datasets only", error(PUBLIC)), ("Strict grading", error(STRICT)),
          ("Later runs (our items)", error(FRESH))]
rows = []
for text, T in CHECKS:
    cells = []
    for b in SHOWN:
        r, o = min(T[(g, b)] for g in ("replay", "replay x3")), {g: T[(g, b)] for g in LETTER}
        g = min(o, key=o.get)
        cells += [bold(pct(r), round(r, 3) <= round(o[g], 3)), f"{bold(pct(o[g]), round(o[g], 3) <= round(r, 3))} & {LETTER[g]}"]
    rows.append(row(text, *cells))
table("checkbest", rows)

def by_change(ch: str, b: int, labels: str = "all") -> pd.Series:
    """Harmful transitions of a kind of change that ship; labels "none": harmless ones that are blocked."""
    if labels != "none":
        return ONLY.loc[({"quantization": "quantization", "model_swap": "another model"}[ch], labels)]["shipped"].xs(b, level="budget")
    dec = pd.concat([D[D["traffic"] == MAIN], OFF_DEC[OFF_DEC["traffic"] == MAIN], FIX_DEC[FIX_DEC["traffic"] == MAIN]])
    pairs = LAB[(LAB["change"] == ch) & ~harm][["dataset", "pair"]]
    x = dec[(dec["budget"] == b) & (dec["kind"] == "release")].merge(pairs, on=["dataset", "pair"])
    return (x["blocks"] / x["n"]).groupby(x["gate"]).mean()


c = columns([*VALID, *NEW], [(x, True) for ch in KINDS for x in (by_change(ch, 250), by_change(ch, 4000), by_change(ch, 4000, "certain"), by_change(ch, 4000, "none"))])
assert all(c[g][0].strip("\\textbf{}") == pct(KIND.loc[("quantization", g, 250), "shipped_harm"]) for g in VALID)      # the same numbers as by_change.csv
table("bychange", grouped(c))

# appendix
rows = []
for ds in DATASETS:
    r = TRANSFER.loc[ds]
    rows.append(row(DATA[ds], f"{r['pearson']:.2f}".replace("-", "$-$"), f"{r['spearman']:.2f}".replace("-", "$-$"), pct(r["same_direction"], 0), pct(r["mean_abs_change"]),
                    *(f"{r[f'kendall_tau_gates_{b}']:.2f}".replace("-", "$-$") for b in SHOWN)))
table("transfer", rows)
for sc, name in (("decision_error", "err"), ("shipped_harm", "ship"), ("blocked_harmless", "block"), ("miss_nonen", "miss"), ("miss_certified", "cert"),
                 ("shipped_hidden", "hidden"), ("decision_error_certified", "errcert")):
    c = columns(VALID, [(col(sc, b), True) for b in BUDGETS])
    table(f"budgets_{name}", [row(nm(g), *c[g]) for g in VALID])
c = columns(VALID + INVALID, [(col("false_block", b), False) for b in BUDGETS])
table("budgets_fb", [row(nm(g), *c[g]) for g in VALID] + ["\\midrule"] + [row(nm(g), *c[g]) for g in INVALID])
table("budgets_calls", [row(nm(g), *(f"{S0.loc[(g, b), 'calls']:,.0f}" for b in BUDGETS)) for g in VALID])
c = columns(VALID, [(under(e, b) if e != 80 else col("decision_error", b), True) for b in SHOWN for e in (20, 60, 80, 95)])
table("traffic", [row(nm(g), *c[g]) for g in VALID])
c = columns(VALID, [(THR.xs((e, b), level=("eps_lang", "budget"))["decision_error"], True) for b in SHOWN for _, e in LEVELS])
table("thresholds", [row(nm(g), *c[g]) for g in VALID])
c = columns(VALID, [(T.xs(b, level="budget")[k], True) for T, k in ((SEP, "mixup_harmless"), (SEP, "mixup_unchanged")) for b in SHOWN])
table("mixups", [row(nm(g), *c[g]) for g in VALID])
c = columns(VALID, [(col(f"miss_{l}", b), True) for b in SHOWN for l in ("es", "zh", "hi", "sw")])
table("perlanguage", [row(nm(g), *c[g]) for g in VALID])
rows = []
for b in SHOWN:
    x = STAB[(STAB["budget"] == b) & (STAB["score"] == "decision_error")]
    for i, r in enumerate(x.to_dict("records")):
        rows.append(row(f"{b:,}" if i == 0 else "", DATA.get(r["part"], GROUP.get(r["part"], r["part"])), f"{r['releases'] - r['harmless']}/{r['harmless']}",
                        *best([r[g] for g in VALID]), f"{r['kendall_tau_with_pooled']:.2f}".replace("-", "$-$")))
    if b != SHOWN[-1]:
        rows.append("\\addlinespace")
table("stability", rows)
c = columns(VALID, [(col(sc, b, T), sc != "false_block") for T in (STRICT, FRESH) for b in SHOWN for sc in ("false_block", "decision_error")])
table("checks", [row(nm(g), *c[g]) for g in VALID])
c = columns(VALID, [(SEQ.xs(s, level="schedule")["any_false_block"], False) for s in ("constant", "spent")])
table("sequences", [row(nm(g), *c[g], f"{HIST.loc[('llama31', 'all', g), 'shipped_harm']:.1f}", f"{HIST.loc[('llama31', 'all', g), 'blocked_harmless']:.1f}",
                        *(pct(RETURNS.loc[(g, b), "shipped"]) for b in SHOWN)) for g in VALID])
rows = []
for b in (250, 500, 1000, 2000, 4000):
    for g, t in (("best reference gate", "best reference gate"), ("without the check", "without the check"), ("replay + check", "replay + check"), ("tuned", "tuned")):
        cells = []
        for by in ("dataset", "family"):
            r = HELD.loc[(by, b, g)]
            cells += [pct(r["false_block"]), pct(r["shipped_harm"]), pct(r["blocked_harmless"]), pct(r["decision_error"]),
                      "" if g == "tuned" else f"{sgn(r['tuned_minus'])} {ci(r['tuned_minus_lo'], r['tuned_minus_hi'])}"]
        rows.append(row(f"{b:,}" if g == "best reference gate" else "", t, *cells))
    if b != 4000:
        rows.append("\\addlinespace")
table("caselong", rows)
rows = []
for k, t in CHANGE.items():
    x = LAB[LAB["change"] == k]
    rows.append(row(t, len(x), int(x["harmful"].sum()), int((x["d_pop"] > 0.01).sum()), int(hidden[x.index].sum()), int((x["d_pop"] < -0.01).sum())))
table("changes", rows)
src_rows = []
for b in SHOWN:
    w = WEIGHTS[WEIGHTS["budget"] == b].pivot(index="gate", columns="harmful_share", values="wrong")
    own = {g: ALL_COSTS[(ALL_COSTS["budget"] == b) & (ALL_COSTS["gate"] == g)].set_index("weight_harmful_shipped") for g in NEW}
    assert all(list(x.index) == list(w.columns) for x in own.values())
    low = np.minimum(w.min(), np.minimum(*(x["cost"] for x in own.values())))
    for i, g in enumerate(VALID):
        src_rows.append(row(f"{b:,}" if i == 0 else "", nm(g), *(bold(pct(w.loc[g, p]), round(w.loc[g, p], 3) == round(low[p], 3)) for p in w.columns)))
    for g, x in own.items():
        src_rows.append(row("", nm(g), *(bold(pct(x.loc[p, "cost"]), round(x.loc[p, "cost"], 3) == round(low[p], 3)) for p in w.columns)))
        src_rows.append(row("", "\\quad minus best reference", *(sgn(x.loc[p, "difference"]) + ("$^*$" if x.loc[p, "lo"] * x.loc[p, "hi"] > 0 else "") for p in w.columns)))
    if b != SHOWN[-1]:
        src_rows.append("\\addlinespace")
table("weights", src_rows)
table("labelchanges", [row(f"{nm(g)} over {nm(h)}", *(NUM[f"pt-flip-{KEY3[g]}-{KEY3[h]}{x}"]["value"] for x in ("", "-1", "-2", "-3", "-redrawn", "-redrawn-ci", "-redrawn-share")))
                       for g, h in PT["label_changes"][["first", "second"]].drop_duplicates().itertuples(index=False)])

# the rate of blocked unchanged pairs under both criteria: upper ends of the intervals, and the highest rate on one dataset
rows = []
for g in [*VALID, MINE, FIXED]:
    if g in NEW:
        hi, worst = {b: SCORE2[g].loc[b, "false_block_hi"] for b in BUDGETS}, DS_MAX[g]
        if g == MINE:
            rows.append("\\midrule")
    else:
        x = VAL[VAL["gate"] == g].set_index("budget")
        hi, worst = {b: x.loc[b, "false_block_hi"] for b in BUDGETS}, float(x["highest_dataset_rate"].max())
    rows.append(row(nm(g), *(bold(pct(hi[b]), hi[b] > 0.05) for b in BUDGETS), pct(worst)))
table("validity", rows)

# the grading audit by language
NAMES_L = {"en": "English", "es": "Spanish", "zh": "Chinese", "hi": "Hindi", "sw": "Swahili"}
est = lambda by, level, judge, m: AUDIT.loc[(by, level, judge, m)]  # noqa: E731
rows = []
for by, level, text in [*(("language", l, NAMES_L[l]) for l in LANGS), ("all", "all", "All")]:
    if by == "all":
        rows.append("\\midrule")
    c, a = est(by, level, "consensus", "grade_change"), est(by, level, "all", "judges_agree")
    rows.append(row(text, f"{int(a['n']):,}", pct(a["estimate"]), *(pct(1 - est(by, level, j, "grade_change")["estimate"]) for j in ("judge_a", "judge_b")),
                    f"{pct(c['estimate'])} [{pct(c['lo'])}, {pct(c['hi'])}]", pct(est(by, level, "consensus", "false_fail")["estimate"]),
                    pct(est(by, level, "consensus", "false_pass")["estimate"])))
table("audit", rows)

rows, est3 = [], lambda level, judge, m: S3.loc[("all" if level == "all" else "layer", level, judge, m)]  # noqa: E731
OLD3 = pd.read_csv(AUDIT3 / "parsers.csv").query("parser == 'v2.2'").set_index("layer")["estimate"]
for level in (*P3["responses_by_layer"], "all"):                   # the audit of the present parser by layer
    if level == "all":
        rows.append("\\midrule")
    c, a, k = est3(level, "consensus", "grade_change"), est3(level, "all", "judges_agree"), P3["responses_by_layer"].get(level, P3["responses"])
    rows.append(row(level.replace("-", " ").capitalize(), pct(k / P3["responses"]), int(a["n"]), pct(a["estimate"]), f"{pct(c['estimate'])} [{pct(c['lo'])}, {pct(c['hi'])}]",
                    pct(est3(level, "consensus", "false_fail")["estimate"]), pct(est3(level, "consensus", "false_pass")["estimate"]), pct(OLD3[level])))
table("audit3", rows)

rows = []                                                          # harm of 4-bit weights where the parser matters most
for ds, l in CASE:
    r, k = HARM3.set_index(["dataset", "language"]).loc[(ds, l)], CASE[(ds, l)]
    judged = lambda v: f"{sgn(r[f'judged_from_{v}'])} {ci(r[f'judged_from_{v}_wilson_lo'], r[f'judged_from_{v}_wilson_hi'])}"  # noqa: E731
    rows.append(row(f"{GROUP[r['model']]}, {NAMES_L[l]}", DATA[ds], *(NUM[f"first-{k}-{b}"]["value"] for b in (16, 4)), pct(r["harm_v22"]), pct(r["harm_v3"]), judged("v3")))
table("answerfirst", rows)
cells = columns(UGATES, [({g: UNSEEN.loc[(g, b, q), "decision_error"] for g in UGATES}, True) for b in SHOWN for q in ("same", "unseen")])
table("unseen", [row(nm(g), *cells[g]) for g in UGATES])
ALL2 = [*VALID, *NEW]
table("laterruns", grouped(columns(ALL2, [({g: LR.loc[(p, g, b), "decision_error"] for g in ALL2}, True) for b in SHOWN for p in ("stored", "later")]
                                   + [({g: LR.loc[(p, g, 4000), "false_block"] for g in ALL2}, False) for p in ("stored", "later")])))
table("labelchecks", grouped(columns(ALL2, [({g: LCHECK.loc[(k, g, b), "decision_error"] for g in ALL2}, True) for b in SHOWN for k in ("released", "all runs")]
                                     + [({g: LCHECK.loc[(k, g, 4000), "decision_error_certified"] for g in ALL2}, True) for k in ("released", "all runs", "simultaneous")])))
rows = []
for g, label in ((MINE, "as released"), ("equal shares", "equal shares"), ("traffic shares", "traffic shares")):
    cells = []
    for b in SHOWN:
        v = SPLIT.loc[(g, b)]
        cells += [pct(v["decision_error"]), "" if g == MINE else f"{sgn(v['decision_error_diff'])} {ci(v['decision_error_diff_lo'], v['decision_error_diff_hi'])}"]
    rows.append(row(label, *cells, pct(SPLIT.loc[(g, 4000), "shipped_hidden"])))
table("split", rows)
rows, short = [], {"decision_error": "error", "blocked_harmless": "harmless blocked", "shipped_hidden": "hidden harm shipped"}
for (f, g, sc_), k in CLAIM.items():
    b = CLUST[(CLUST["first"] == f) & (CLUST["second"] == g) & (CLUST["score"] == sc_)]["budget"].iloc[0]
    x = LEAVE[(LEAVE["first"] == f) & (LEAVE["second"] == g) & (LEAVE["score"] == sc_)].groupby("left_out")["diff"].agg(["min", "max"])
    rows.append(row(f"{nm(f)} $-$ {nm(g)}", short[sc_], f"{b:,}", NUM[f"dep-{k}"]["value"], *(NUM[f"dep-{k}-{u}-ci"]["value"] for u in ("conf", "ck")),
                    *(f"{sgn(x.loc[u, 'min'])} to {sgn(x.loc[u, 'max'])}" for u in ("deployed model", "model family", "dataset"))))
table("dependence", rows)

PROMPTS = {"english": "English instruction", "last": "Instruction last", "short": "Short instruction"}
rows = []                                                          # overall change per transition; star: harmful, dagger: hidden harm
for m, name in (("qwen3-8b-bf16", "Qwen3-8B"), ("gemma3-12b-qat", "Gemma-3-12B QAT"), ("llama31-8b-q8d", "Llama-3.1-8B, 8 bits")):
    for k, prompt in PROMPTS.items():
        keys = [(ds, f"{m}->{m}-{k}") for ds in DATASETS]
        rows.append(row(name if k == "english" else "", prompt, *(
            f"{sgn(PTE.loc[x, 'd_pop'])}" + ("$^\\dagger$" if PT_HIDDEN[x] else "$^*$" if PT_HARM[x] else "") for x in keys)))
    rows += ["\\midrule"] if m != "llama31-8b-q8d" else []
table("prompts", rows)
out = []
for gates, mark in (([*VALID, *SUBMITTED], True), (INVALID, False)):
    c = columns(gates, [(PT_S.xs(b, level="budget")[sc], sc != "false_block") for b in SHOWN for sc in ("false_block", "shipped_harm", "blocked_harmless", "decision_error")], mark)
    lines = [row(nm(g), *c[g]) for g in gates]
    out += [*lines[:-3], "\\midrule", *lines[-3:], "\\midrule"] if mark else lines
table("promptscores", out)
SCORE_NAME = {"decision_error": "decision error", "shipped_harm": "harmful shipped", "blocked_harmless": "harmless blocked", "shipped_hidden": "hidden harm shipped"}
rows, last = [], None
for v in PT["predictions"].to_dict("records"):
    new, last = v["prediction"] != last, v["prediction"]
    head = (v["prediction"], f"{nm(v['first'])} {'above' if v['prediction'] in (4, 5) else 'below'}") if new else ("", "")
    rows.append(row(*head, nm(v["second"]), SCORE_NAME[v["score"]] if new else "", f"{v['budget']:,}" if new else "", pct(v["first_value"]), pct(v["second_value"]),
                    f"{sgn(v['difference'])} {ci(v['lo'], v['hi'])}", v["verdict"]))
table("predictions", rows)

# The summary table of the README: the 13 reference gates and the submitted gates. Ranked gates come first,
# each group in the order of its decision error at 4,000 calls. Bold: the lowest decision error of a ranked gate at that budget.
score = lambda g, b: SCORE2[g].loc[b] if g in SUBMITTED else S0.loc[(g, b)]  # noqa: E731
RANKED = [*SUBMITTED, *VALID, "always-ship"]
for g in [*RANKED, *INVALID]:                 # "valid" as on the leaderboard: not shown to block unchanged pairs above the error level
    assert all((score(g, b)["false_block_lo"] > cfg["alpha"]) == (g in INVALID) for b in SHOWN), g
low = [min(score(h, b)["decision_error"] for h in RANKED) for b in SHOWN]
lines = ["| Gate | Decision error, 250 calls | 1,000 calls | 4,000 calls | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked |",
         "|---|---|---|---|---|---|---|---|"]
for gates in (RANKED, INVALID):
    for g in sorted(gates, key=lambda h: score(h, 4000)["decision_error"]):
        r, err = score(g, 4000), [score(g, b)["decision_error"] for b in SHOWN]
        cells = [f"**{pct(e)}**" if g in RANKED and e == m else pct(e) for e, m in zip(err, low)]
        mark = " (submitted)" if g in SUBMITTED else "" if g in RANKED else " (not valid)"
        lines.append(f"| {g}{mark} | " + " | ".join(cells) + f" | {pct(r['decision_error_certified'])} | {pct(r['shipped_harm'])} | {pct(r['blocked_harmless'])} | {pct(r['false_block'])} |")
(OUT / "readme_table.md").write_text("\n".join(lines) + "\n")

# ------------------------------------------------------------------------------------------------ figures
made = figures.draw(OUT, scores=S0, budgets=BUDGETS, curve=CURVE, info=INFO, labels=LAB, decisions=D[D["traffic"] == MAIN], example=EXAMPLES["ex1"],
                    bank={"responses": sum(n_resp.values()), "configurations": int(NUM["n-config"]["value"]), "datasets": len(n_resp),
                          "languages": len(LANGS)})
print(f"{len(NUM)} numbers, {len(list(OUT.glob('tab_*.tex')))} tables, figures: {', '.join(made)} -> {OUT}")
