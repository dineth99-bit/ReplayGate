"""python -m replaygate benchmark: run gates on the benchmark and write the leaderboard.

    python -m replaygate benchmark                                   every reference gate on every track
    python -m replaygate benchmark --gate my_gate.py:MyGate          your gate next to the stored reference results
    python -m replaygate benchmark --gate my_gate.py:MyGate --quick  the same with few replicates, for a first look
    python -m replaygate benchmark --bank my_bank.npz                every reference gate on outcomes of your own models
"""
from __future__ import annotations

import itertools
import json
import platform
import time
from pathlib import Path

import numpy as np
import pandas as pd

from .. import __version__
from .api import make_gate
from .metrics import differences, harmful, history_table, level_tables, load_labels, score_table, sequence_table
from .runner import Settings, run_decisions, run_histories, run_sequences
from .world import EPS, EPS_LANG, ROOT, dataset_name, load_world, traffic_mix, with_mix

TRACKS = ("releases", "traffic", "levels", "sequences")
LEADERBOARD_BUDGETS = (250, 1000, 4000)
SEQUENCE_GATES_SKIP = ("always-ship",)
DEFAULT_CONFIG = ROOT / "configs" / "benchmark" / "default.json"
FILES = ("releases.csv", "decisions.csv", "scores.csv", "differences.csv", "tradeoff.csv", "separation.csv", "sequences.csv",
         "histories.csv", "histories_by_proposal.csv", "leaderboard.md", "run.json")
FEW = 5                                                  # fewer harmful or harmless transitions than this: a warning


def add_arguments(p) -> None:
    p.add_argument("--config", default=str(DEFAULT_CONFIG), help="settings; copy the default file to change them")
    p.add_argument("--gate", action="append", default=[], metavar="FILE.py:CLASS",
                   help="your gate (repeatable). Only these gates are run; reference results are read from --reference")
    p.add_argument("--bank", action="append", default=[], metavar="FILE.npz",
                   help="your outcome bank (repeatable), used instead of the released banks; reference gates are run on it too")
    p.add_argument("--tracks", default=",".join(TRACKS), help="comma list of: releases, traffic, levels, sequences")
    p.add_argument("--out", help="output folder (default: results/benchmark_custom; results/benchmark for the command without options)")
    p.add_argument("--reference", default=str(ROOT / "results" / "benchmark"), help="folder with the reference results")
    p.add_argument("--quick", action="store_true", help="20 replicates per transition instead of the configured number")
    p.add_argument("--jobs", type=int, default=0, help="processes (default: all cores but two)")
    p.add_argument("--strict-grading", action="store_true", help="use the outcomes of the strict grader")


def settings_from(cfg: dict, a) -> Settings:
    r, harm = cfg["replicates"], cfg.get("harm", {})
    gates = [*cfg["gates"], *a.gate] if a.bank else list(a.gate) or list(cfg["gates"])
    s = Settings(gates=gates, datasets=tuple(a.bank or cfg["datasets"]), alpha=cfg["alpha"], seed=cfg["seed"],
                 n_unchanged=r["unchanged"], n_release=r["release"], n_sequences=r["sequences"], n_levels=r.get("levels", 60),
                 sequence_length=cfg["sequences"]["length"], sequence_budget=cfg["sequences"]["budget"], jobs=a.jobs,
                 grading="strict" if a.strict_grading else "primary",
                 eps=harm.get("overall", EPS), eps_lang=harm.get("language", EPS_LANG))
    if a.quick:
        s.n_unchanged = s.n_release = s.n_sequences = s.n_levels = 20
    s.traffic = {mix_name(x): x for x in [mix_of(cfg["releases"]), *mixes_of(cfg["traffic"])]}
    return s


def mix_of(part: dict):
    """The traffic mix of the main track: "english_share": 0.8, or "traffic": {"en": 0.9, "te": 0.1}."""
    return part.get("traffic", part.get("english_share"))


def mixes_of(part: dict) -> list:
    return [*part.get("english_shares", []), *part.get("mixes", [])]


def mix_name(x) -> str:
    return "-".join(f"{l}{round(100 * v)}" for l, v in x.items()) if isinstance(x, dict) else f"english-{round(100 * x)}"


def output_folder(a) -> Path:
    """Only the command without options (other than --jobs) writes to the reference results."""
    plain = not (a.gate or a.bank or a.quick or a.strict_grading) and Path(a.config).resolve() == DEFAULT_CONFIG.resolve() \
        and a.tracks == ",".join(TRACKS)
    return Path(a.out or ROOT / "results" / ("benchmark" if plain else "benchmark_custom"))


def true_changes(s: Settings, traffic: str) -> pd.DataFrame:
    """The changes of all transitions, estimated from the reference runs. Their classes (certain or not) hold for the default
    thresholds of harm only."""
    lab = load_labels(s.datasets, s.traffic[traffic], s.grading)
    lab["harmful"] = harmful(lab, s.eps, s.eps_lang)
    return lab if (s.eps, s.eps_lang) == (EPS, EPS_LANG) else lab.drop(columns=[c for c in lab if c.startswith("c_")])


def reference_results(folder: Path, s: Settings, labs: dict, main: str, budgets) -> tuple:
    """(scores, mix-ups, decisions) of the reference gates under the settings of this run, or three times None. If the run
    uses other datasets or other thresholds of harm, the stored decisions are scored again (without the mix-ups, which need
    every error level)."""
    if not (folder / "scores.csv").exists():
        return None, None, None
    old = json.loads((folder / "run.json").read_text())
    cfg, harm = old["config"], old["config"].get("harm", {})
    if (cfg["alpha"], old["grading"], mix_name(mix_of(cfg["releases"]))) != (s.alpha, s.grading, main) or \
            not set(budgets) & set(cfg["releases"]["budgets"]):
        print("note: there are no stored reference results for this error level, grader, traffic mix or these budgets. To compare, "
              "list the reference gates and yours under \"gates\" in the configuration and run without --gate.")
        return None, None, None
    dec = pd.read_csv(folder / "decisions.csv")
    dec = dec[dec["dataset"].isin(s.datasets) & (dec["traffic"] == main)]
    if (list(cfg["datasets"]), harm.get("overall", EPS), harm.get("language", EPS_LANG)) == (list(s.datasets), s.eps, s.eps_lang):
        sep = folder / "separation.csv"
        return pd.read_csv(folder / "scores.csv"), pd.read_csv(sep) if sep.exists() else None, dec
    return score_table(dec, labs, s.eps, s.eps_lang), None, dec


def compare(dec: pd.DataFrame, ref: pd.DataFrame | None, lab: pd.DataFrame, s: Settings) -> pd.DataFrame:
    """Paired differences between two gates at the same call budget: each gate of this run against each reference gate, and
    the gates of this run among themselves. A gate that has the name of a reference gate is marked "(yours)"."""
    known = set() if ref is None else set(ref["gate"])
    dec = dec.assign(gate=[f"{g} (yours)" if g in known else g for g in dec["gate"]])
    mine = list(dict.fromkeys(dec["gate"]))
    order = {make_gate(g)[0]: i for i, g in enumerate(s.gates)}
    mine.sort(key=lambda g: order.get(g.removesuffix(" (yours)"), 0))
    have = lambda d: set(zip(d["gate"], d["budget"]))  # noqa: E731
    pairs = [((g, b), (h, b)) for b in sorted(dec["budget"].unique()) for g, h in itertools.combinations(mine, 2)]
    if ref is not None:
        pairs += [((g, b), (h, b)) for g, b in sorted(have(dec)) for h in dict.fromkeys(ref["gate"]) if (h, b) in have(ref)]
        dec = pd.concat([dec, ref], ignore_index=True)
    return differences(dec, lab, pairs, s.eps, s.eps_lang) if pairs else pd.DataFrame()


def run(a) -> dict[str, pd.DataFrame]:
    cfg = json.loads(Path(a.config).read_text())
    s, tracks = settings_from(cfg, a), [t.strip() for t in a.tracks.split(",") if t.strip()]
    unknown = set(tracks) - set(TRACKS)
    if unknown:
        raise SystemExit(f"unknown tracks: {', '.join(sorted(unknown))}; choose from {', '.join(TRACKS)}")
    try:                                                              # problems with a gate, bank or mix stop the run here
        labels_of = [make_gate(g)[0] for g in s.gates]
        for ds in s.datasets:
            for x in s.traffic.values():
                with_mix(load_world(ds, grading=s.grading), traffic_mix(x))
    except (KeyError, TypeError, ValueError, OSError) as e:
        raise SystemExit(f"error: {e.args[0] if isinstance(e, KeyError) else e}")
    if len(set(labels_of)) < len(labels_of):
        raise SystemExit("error: two gates have the same name; give one of them a \"label\" in the configuration")
    out, t0, res, main = output_folder(a), time.time(), {}, mix_name(mix_of(cfg["releases"]))
    out.mkdir(parents=True, exist_ok=True)
    res["releases"] = truth = true_changes(s, main)
    n_harm, n_ok = int(truth["harmful"].sum()), int((~truth["harmful"]).sum())
    size = f"{n_harm} harmful and {n_ok} harmless transitions"
    if min(n_harm, n_ok) < FEW:
        size += f". With fewer than {FEW} transitions of one kind, the decision error depends on very few of them"
    plan = ([{"traffic": main, "budgets": cfg["releases"]["budgets"]}] if "releases" in tracks else []) + \
           ([{"traffic": mix_name(x), "budgets": cfg["traffic"]["budgets"]} for x in mixes_of(cfg["traffic"])]
            if "traffic" in tracks else [])
    print(f"{size}\ngates: {', '.join(labels_of)}; {s.workers} processes")
    if plan:
        print("releases and traffic")
        dec = run_decisions(s, plan)
        labs = {t: true_changes(s, t) for t in dec["traffic"].unique()}
        res["decisions"], res["scores"] = dec, score_table(dec, labs, s.eps, s.eps_lang)
    if "levels" in tracks and "levels" in cfg:
        print("error levels")
        lv = run_decisions(s, [{"traffic": main, "budgets": cfg["levels"]["budgets"], "alphas": cfg["levels"]["alphas"]}])
        res["tradeoff"], res["separation"] = level_tables(lv, true_changes(s, main), s.eps, s.eps_lang)
    if "sequences" in tracks:
        gates = [g for g in s.gates if g not in SEQUENCE_GATES_SKIP]
        print("sequences")
        res["sequences"] = sequence_table(run_sequences(s, gates))
        if not a.bank:                                    # the development histories belong to the released models
            res["histories_log"] = run_histories(s, gates)
            res["histories"] = history_table(res["histories_log"])
    board, ref, ref_sep = res.get("scores"), None, None
    if board is not None:
        main_dec, ref_dec = res["decisions"][res["decisions"]["traffic"] == main], None
        if a.gate and not a.bank:
            ref, ref_sep, ref_dec = reference_results(Path(a.reference), s, labs, main, cfg["releases"]["budgets"])
        if len(main_dec):
            res["differences"] = compare(main_dec, ref_dec, truth, s)
    for name in FILES:                                                # nothing from an earlier run may stay in the folder
        (out / name).unlink(missing_ok=True)
    for k, d in res.items():
        if k != "histories_log" and len(d):
            d.to_csv(out / f"{k}.csv", index=False, float_format="%.6g")
    if "histories_log" in res:
        per = res["histories_log"].groupby(["model", "releases", "gate", "candidate"], sort=False)
        per.agg(block_rate=("block", "mean"), harmful=("harmful", "mean"), calls=("calls", "mean")).reset_index().to_csv(
            out / "histories_by_proposal.csv", index=False, float_format="%.6g")
    (out / "run.json").write_text(json.dumps({"config": cfg, "gates": s.gates, "tracks": tracks, "quick": a.quick, "grading": s.grading,
                                              "datasets": [dataset_name(d) for d in s.datasets],
                                              "replicates": {"unchanged": s.n_unchanged, "release": s.n_release,
                                                             "levels": s.n_levels, "sequences": s.n_sequences},
                                              "replaygate": __version__, "numpy": np.__version__, "pandas": pd.__version__,
                                              "python": platform.python_version()}, indent=1) + "\n")
    if board is not None:
        sep = res.get("separation")
        if ref is not None:
            board = pd.concat([board.assign(yours="*"), ref.assign(yours="")], ignore_index=True)
        if sep is not None:
            if ref is not None:
                sep = pd.concat([sep.assign(yours="*"), *([] if ref_sep is None else [ref_sep.assign(yours="")])], ignore_index=True)
            board = board.merge(sep, on=[c for c in ("yours", "gate", "budget") if c in sep and c in board], how="left")
        md = leaderboard(board, main, s, size, res.get("differences") if ref is not None else None)
        (out / "leaderboard.md").write_text(md)
        print("\n" + md)
    print(f"finished in {time.time() - t0:.0f} s; results in {out}")
    return res


def leaderboard(scores: pd.DataFrame, traffic: str, s, size: str, diff: pd.DataFrame | None = None, mark: str = " (yours)") -> str:
    """Markdown tables at three call budgets (or at all budgets, if the run has none of the three). Gates whose false-block
    rate is clearly above alpha are not ranked. s: anything with alpha, eps and eps_lang. mark: put after the gates that
    are not reference gates."""
    alpha, points = s.alpha, lambda x: f"{100 * x:g} point{'' if x == 0.01 else 's'}"  # noqa: E731
    f = lambda x, lo, hi: f"{100 * x:.1f} [{100 * lo:.1f}, {100 * hi:.1f}]"  # noqa: E731
    g = lambda x: "not known" if np.isnan(x) else f"{100 * x:.1f}"  # noqa: E731
    level = f"{100 * alpha:.0f}%"
    parts = ["# ReplayGate leaderboard", "",
             f"Error level {level} per decision; rates in % with 95% intervals; lower is better. The decision error is the "
             "mean of two rates (the balanced error rate): harmful transitions that ship, which are missed regressions, and harmless "
             "transitions that are blocked, which are false blocks. A transition is a change from one stored model configuration "
             "to another; no configuration was deployed to users. Harmful: worse by more than "
             f"{points(s.eps)} overall or {points(s.eps_lang)} in a language, as estimated from the reference runs. "
             f"A gate is valid, and ranked, unless it is shown to block unchanged models more often than {level} of the time: "
             f"the whole interval of \"Unchanged blocked\" lies above {level}. Valid therefore means \"not shown to exceed "
             f"{level}\", which is weaker than \"shown to stay within {level}\". A star marks the valid gates for which the "
             f"stricter statement is open, because their interval reaches above {level}. "
             "Mix-ups: how often a gate finds more evidence against a harmless transition than against a harmful one, whatever the "
             "error level (50% = coin flip). On certain labels: the decision error over the transitions whose label is certain at the 95% "
             "level. The decision error on all transitions also counts the errors of uncertain labels, and the certain ones are the easier "
             "cases, so read the two numbers together.", "", f"This table: {size}.", ""]
    scores = scores[scores["traffic"] == traffic]
    have = set((scores[scores["yours"] == "*"] if "yours" in scores else scores)["budget"].dropna())
    for b in [x for x in LEADERBOARD_BUDGETS if x in have] or sorted(have):
        x = scores[scores["budget"] == b].copy()
        x["valid"] = x["false_block_lo"] <= alpha
        x = x.sort_values(["valid", "decision_error", "calls"], ascending=[False, True, True])
        parts += [f"## At most {b:,} model calls per decision", "",
                  "| Rank | Gate | Decision error | On certain labels | Harmful shipped | Harmless blocked | Unchanged blocked | Mix-ups "
                  "| Missed non-English regressions | Hidden harm shipped | Calls |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        rank = 0
        for _, r in x.iterrows():
            rank += r["valid"]
            who = mark if r.get("yours") == "*" else ""
            star = " *" if r["valid"] and r["false_block_hi"] > alpha else ""
            parts.append(f"| {rank if r['valid'] else 'not valid'} | {r['gate']}{who} | "
                         f"{f(r['decision_error'], r['decision_error_lo'], r['decision_error_hi'])} | "
                         f"{g(r.get('decision_error_certified', np.nan)).replace('not known', '')} | {g(r['shipped_harm'])} | "
                         f"{g(r['blocked_harmless'])} | {f(r['false_block'], r['false_block_lo'], r['false_block_hi'])}{star} | "
                         f"{g(r.get('mixup_harmless', np.nan)).replace('not known', '')} | {g(r['miss_nonen'])} | "
                         f"{g(r['shipped_hidden'])} | {r['calls']:,.0f} |")
        parts.append("")
        if diff is not None:
            parts += [*against_best(x, diff, b, mark), ""]
    return "\n".join(parts)


def against_best(x: pd.DataFrame, diff: pd.DataFrame, b: int, mark: str = " (yours)") -> list[str]:
    """One line per gate of the user: its decision error minus that of the best valid reference gate, with an interval."""
    ref = x[(x["yours"] != "*") & x["valid"]]
    if not len(ref):
        return []
    best, d = ref.iloc[0]["gate"], diff[(diff["score"] == "decision_error") & (diff["first_budget"] == b)].set_index(["first", "second"])
    lines = []
    for g in x[x["yours"] == "*"]["gate"]:
        name = g if (g, best) in d.index else f"{g} (yours)"
        if (name, best) in d.index:
            r = 100 * d.loc[(name, best), ["diff", "lo", "hi"]].astype(float)
            lines.append(f"{g}{mark} minus {best}, the best valid reference gate: {r['diff']:+.1f} points [{r['lo']:.1f}, {r['hi']:.1f}]"
                         + (", no clear difference." if r["lo"] <= 0 <= r["hi"] else "."))
    return lines
