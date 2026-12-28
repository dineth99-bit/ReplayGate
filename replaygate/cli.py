"""replaygate command line. Typical order:

  make-items         structured cases -> multilingual items (frozen, hashed)
  add-external       public benchmarks for external validation: mgsm (Rev2), xquad, belebele, global_mmlu
  export-validation  CSVs for native-speaker review;  import-validation  to apply verdicts
  ping               a few calls per config to check servers, prompts and the oracle
  build-bank         every (config, item, run): resumable, crash-safe   [the expensive step]
  regrade            recompute grading fields from stored responses (after a parser change)
  export-bank        sqlite -> bank.npz  (--grading lenient = last stated answer, primary | strict = requested format only)
  sim-bank           simulated bank with the same format (dry runs, planning, tests)
  analyze            all experiments, tables, figures, summary.md      [cheap, offline]
  analyze-suite      the same analysis on several banks + a cross-dataset comparison
  benchmark          compare release gates, including your own, on the stored outcomes [cheap, offline]
"""
from __future__ import annotations

import argparse
import json
import sys

from .tasks import generate_items, read_items, sha256_file, write_items
from .tasks.languages import LANGUAGES


def _csv(s):
    return [x.strip() for x in s.split(",") if x.strip()] if s else None


def cmd_make_items(a):
    params = {"tasks": _csv(a.tasks), "languages": _csv(a.languages), "cases_per_task": a.cases,
              "paraphrases": a.paraphrases, "difficulty": a.difficulty, "seed": a.seed}
    items = generate_items(tasks=params["tasks"], languages=params["languages"], cases_per_task=a.cases,
                           paraphrases=a.paraphrases, difficulty=a.difficulty, seed=a.seed)
    m = write_items(items, a.out, params)
    print(f"wrote {m['n_items']} items to {a.out}  sha256={m['sha256'][:16]}...")


def cmd_export_validation(a):
    from .tasks.validation import export_validation
    for p in export_validation(read_items(a.items), a.out, a.per_language, a.seed):
        print("wrote", p)


def cmd_import_validation(a):
    from .tasks.validation import import_validation
    items, stats = import_validation(read_items(a.items), a.dir, a.propagate)
    m = write_items(items, a.out, {"validated_from": a.dir, "source_sha256": sha256_file(a.items),
                                   "propagate": a.propagate})
    print(json.dumps(stats, indent=2))
    print(f"wrote {a.out}  sha256={m['sha256'][:16]}...")


def cmd_llm_render(a):
    from .tasks.llm_render import render_with_llm
    items = read_items(a.items)
    translator = json.loads(open(a.translator).read())
    new, dropped = render_with_llm(items, translator, a.target, a.target_name, a.source)
    m = write_items(items + new, a.out, {"llm_render": a.target, "translator": translator.get("model")})
    print(f"added {len(new)} {a.target} items, dropped {dropped} (failed number/ID preservation); {a.out} {m['sha256'][:16]}...")


def cmd_add_external(a):
    from .tasks.external import load_external
    base = read_items(a.items) if a.items else []
    langs = _csv(a.languages)
    kw = {"revision": a.revision, "subset": a.subset}
    report = {}
    new = load_external(a.dataset, langs, a.source, a.n, a.seed, **kw, drop_misaligned=a.drop_misaligned,
                        report=report)
    extra = {"drop_misaligned": a.drop_misaligned, "misaligned_report": report} if a.drop_misaligned else {}
    m = write_items(base + new, a.out, {"dataset": a.dataset, "languages": langs, "source": a.source, "n": a.n,
                                         "seed": a.seed, **kw, **extra, "base_items": a.items,
                                         "base_sha256": sha256_file(a.items) if a.items else None})
    if report:
        print(f"dropped as misaligned: subjects {report['dropped_subjects']}, questions {report['dropped_questions']}")
    print(f"{a.dataset}: {len(new)} items ({len(new) // max(1, len(langs))} parallel questions x {len(langs)} "
          f"languages); {a.out} sha256={m['sha256'][:16]}...")


def cmd_ping(a):
    from .answers import is_correct
    from .models.client import chat
    from .models.configs import load_configs, used_configs
    from .tasks.prompts import build_messages
    items = read_items(a.items)
    doc = load_configs(a.configs)
    picks = []
    for lang in sorted({it["language"] for it in items}):
        picks += [it for it in items if it["language"] == lang][: a.n]
    for cfg in used_configs(doc) if not a.only else [doc["by_name"][n] for n in _csv(a.only)]:
        ok = 0
        print(f"== {cfg['name']} ({cfg.get('model')}) ==")
        for it in picks:
            resp = chat(cfg, build_messages(it, cfg), a.temperature, 0)
            good, parsed, mode = is_correct(it, resp)
            ok += good
            print(f"  [{'PASS' if good else 'FAIL'}] {it['language']} gold={it['answer']} parsed={parsed} ({mode}) "
                  f"| {resp.strip()[-80:]!r}")
        print(f"  {ok}/{len(picks)} correct")


def cmd_build_bank(a):
    from .bank.builder import build
    from .models.configs import load_configs, used_configs
    doc = load_configs(a.configs)
    configs = used_configs(doc) if not a.only else [doc["by_name"][n] for n in _csv(a.only)]
    items = read_items(a.items)
    if a.limit_items:
        keep = {it["case_id"] for it in items[: a.limit_items]}
        items = [it for it in items if it["case_id"] in keep]
    build(a.db, items, doc, configs, a.temperature, a.runs, a.t0_runs, a.workers, a.dry_run, a.items)


def cmd_regrade(a):
    from .bank.builder import regrade
    regrade(a.db, read_items(a.items))


def cmd_export_bank(a):
    from .bank.builder import export
    from .models.configs import load_configs
    bank = export(a.db, read_items(a.items), load_configs(a.configs), a.out, a.items, grading=a.grading,
                  truth_only_from={"t": a.truth_only_from} if a.truth_only_from is not None else None)
    print(bank.summary().pivot_table(index=["mode", "config"], columns="language", values="fail_rate").round(3))
    think = bank.manifest.get("think_nonempty", {})
    print(f"grading={a.grading}; non-empty <think> blocks per config: {think}")
    if any(think.values()):
        print("WARNING: non-empty <think> blocks found (thinking must be off)")
    print(f"wrote {a.out}")


def cmd_sim_bank(a):
    from .bank.sim import simulate_bank
    items = read_items(a.items) if a.items else generate_items(cases_per_task=a.cases)
    bank = simulate_bank(items, runs=a.runs, t0_runs=a.t0_runs, seed=a.seed)
    bank.save(a.out)
    print(bank.summary().pivot_table(index=["mode", "config"], columns="language", values="fail_rate").round(3))
    print(f"wrote {a.out}")


def _analysis_cfg(a):
    from .analysis.experiments import AnalysisConfig
    cfg = AnalysisConfig(seed=a.seed)
    if a.quick:
        cfg.quick()
    for k in ("alpha", "eps", "eps_lang", "suite_size", "rep_n", "n_aa", "n_real", "seq_n", "seq_len", "min_share"):
        v = getattr(a, k)
        if v is not None:
            setattr(cfg, k, v)
    if a.traffic:
        cfg.traffic = {k: float(v) for k, v in (x.split("=") for x in _csv(a.traffic))}
    if a.policies:
        cfg.policies = tuple(_csv(a.policies))
    if a.pool_fractions:
        fr = tuple(float(x) for x in _csv(a.pool_fractions))
        if len(fr) != 3 or min(fr) <= 0 or abs(sum(fr) - 1) > 1e-6:
            raise ValueError(f"--pool-fractions needs three positive shares (select,gate,truth) summing to 1, got {fr}")
        cfg.pool_fractions = fr
    return cfg


def cmd_analyze(a):
    from .analysis.experiments import EXPERIMENTS
    from .analysis.pipeline import analyze
    exps = _csv(a.experiments) or list(EXPERIMENTS)
    analyze(a.bank, a.out, _analysis_cfg(a), exps, a.exclude_invalid, _csv(a.languages), _csv(a.tasks))
    print(f"\nwrote tables, figures and summary.md to {a.out}")


def cmd_analyze_extras(a):
    from pathlib import Path

    import numpy as np
    import pandas as pd

    from .analysis import extras
    from .analysis.experiments import truth_table
    from .analysis.world import World
    from .bank.store import Bank
    cfg = _analysis_cfg(a)
    bank = Bank.load(a.bank)
    bank.fill_missing(np.random.default_rng(cfg.seed))
    mask = bank.items["validated"].astype(object).ne(False).to_numpy() if a.exclude_invalid else None
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    what = _csv(a.what)
    if "fixed_transfer" in what:
        extras.fixed_transfer(bank, cfg, out, mask, log=print)
        print(f"wrote {out}/skew__replay_fixed.csv and language_transfer__*__replay_fixed.csv")
    if {"language_specific", "truth"} & set(what):
        main = pd.read_csv(out / "raw" / "main.csv")          # per-replicate rows written by `analyze`
        truth = []
        for mode in bank.modes:
            world = World(bank, mode, cfg.traffic, item_mask=mask, pool_fractions=cfg.pool_fractions)
            for g in bank.groups:
                t = truth_table(world, g)
                t.insert(0, "group", g["name"])
                t.insert(0, "mode", mode)
                truth.append(t)
        truth = pd.concat(truth, ignore_index=True)
        if "language_specific" in what:
            ls = extras.language_specific(main, truth, cfg.eps, cfg.eps_lang, always=_csv(a.always) or [])
            ls.to_csv(out / "language_specific_regressions.csv", index=False)
            print(f"wrote {out}/language_specific_regressions.csv ({ls['pair'].nunique()} pairs)")
        if "truth" in what:
            tu = extras.truth_uncertainty(bank, cfg, a.n_boot, cfg.seed, mask, resample="runs")
            tu.to_csv(out / "truth_uncertainty.csv", index=False)
            extras.truth_uncertainty(bank, cfg, a.n_boot, cfg.seed, mask, resample="items_runs").to_csv(
                out / "truth_uncertainty__items_runs.csv", index=False)
            dis, lb = extras.stable_label_tables(main, truth, tu, cfg.eps, cfg.eps_lang)
            dis.to_csv(out / "disagreement__stable_labels.csv", index=False)
            lb.to_csv(out / "language_blind_miss__stable_labels.csv", index=False)
            print(f"wrote {out}/truth_uncertainty.csv and *__stable_labels.csv")
    if "cross_lingual" in what:
        pairs, summ, draws = extras.cross_lingual_correlation(bank, cfg, a.n_boot, cfg.seed, mask)
        (out / "raw").mkdir(exist_ok=True)
        pairs.to_csv(out / "cross_lingual_correlation.csv", index=False)
        summ.to_csv(out / "cross_lingual_correlation__summary.csv", index=False)
        draws.to_csv(out / "raw" / "cross_lingual_correlation__draws.csv", index=False)
        print(f"wrote {out}/cross_lingual_correlation*.csv")
    if "all_pairs" in what:
        m, t = extras.all_pairs(bank, cfg, mask, log=print)
        (out / "raw").mkdir(exist_ok=True)
        m.to_csv(out / "raw" / "main__all_pairs.csv", index=False)
        t.to_csv(out / "all_pairs__truth.csv", index=False)
        comp = pd.concat([extras.baseline_only_summary(out),
                          extras.all_pairs_summary(m, t, bank, cfg, a.n_boot, cfg.seed)], ignore_index=True)
        comp.to_csv(out / "all_pairs__comparison.csv", index=False)
        print(f"wrote {out}/all_pairs__comparison.csv")


def cmd_pool(a):
    from pathlib import Path

    from .analysis.experiments import AnalysisConfig
    from .analysis.pooled import pool_results
    cfg = AnalysisConfig()
    out = pool_results(a.results, _csv(a.datasets), cfg.eps, cfg.eps_lang, a.n_boot, a.seed)
    path = Path(a.out) if a.out else Path(a.results) / "pooled.csv"
    out.to_csv(path, index=False)
    print(f"wrote {path} ({len(out)} rows)")


def cmd_analyze_suite(a):
    from .analysis.experiments import EXPERIMENTS
    from .analysis.pipeline import analyze_suite
    banks = dict(x.split("=", 1) for x in _csv(a.banks))
    exps = _csv(a.experiments) or list(EXPERIMENTS)
    cd = analyze_suite(banks, a.out, _analysis_cfg(a), exps, a.exclude_invalid)
    print(f"\n{len(cd)} headline rows; see {a.out}/cross_dataset.md and fig_cross_dataset.png")


def cmd_benchmark(a):
    from .benchmark.main import run
    run(a)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="replaygate")
    sub = ap.add_subparsers(dest="cmd", required=True)

    from .benchmark.main import add_arguments
    p = sub.add_parser("benchmark", help="compare release gates, including your own, on the stored outcomes")
    add_arguments(p)
    p.set_defaults(fn=cmd_benchmark)

    p = sub.add_parser("make-items")
    p.add_argument("--tasks", default="arithmetic,lookup")
    p.add_argument("--languages", default=",".join(LANGUAGES))
    p.add_argument("--cases", type=int, default=1000, help="cases per task (1000 x 2 tasks x 5 languages = 10,000)")
    p.add_argument("--paraphrases", type=int, default=1, help="2 enables the paraphrase-sensitivity table")
    p.add_argument("--difficulty", choices=["easy", "standard", "hard"], default="standard")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", default="data/items.jsonl")
    p.set_defaults(fn=cmd_make_items)

    p = sub.add_parser("export-validation")
    p.add_argument("--items", required=True)
    p.add_argument("--out", default="data/validation")
    p.add_argument("--per-language", type=int, default=40)
    p.add_argument("--seed", type=int, default=0)
    p.set_defaults(fn=cmd_export_validation)

    p = sub.add_parser("import-validation")
    p.add_argument("--items", required=True)
    p.add_argument("--dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--propagate", choices=["item", "template"], default="item",
                   help="template: a rejected item rejects every item of its (task, invariant, language, paraphrase)")
    p.set_defaults(fn=cmd_import_validation)

    p = sub.add_parser("llm-render", help="optional: add a language via an LLM translator (numbers checked by code)")
    p.add_argument("--items", required=True)
    p.add_argument("--translator", required=True, help="JSON config for the translator endpoint")
    p.add_argument("--source", default="en")
    p.add_argument("--target", required=True, help="language code, e.g. yo")
    p.add_argument("--target-name", required=True, help="language name for the prompt, e.g. Yoruba")
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_llm_render)

    p = sub.add_parser("add-external", help="add a public benchmark (external validation)")
    p.add_argument("--dataset", required=True, choices=["mgsm", "xquad", "belebele", "global_mmlu"])
    p.add_argument("--items", help="existing items.jsonl to append to (omit: separate file, recommended)")
    p.add_argument("--languages", required=True, help="mgsm: no hi; xquad: no sw")
    p.add_argument("--source", help="download/cache dir, a local dataset dir, or 'hf' (belebele/global_mmlu)")
    p.add_argument("--n", type=int, help="sample this many parallel questions (default: all; global_mmlu: 1000)")
    p.add_argument("--revision", default="rev2", choices=["rev2", "original"], help="mgsm only")
    p.add_argument("--subset", default="CA", choices=["CA", "CS", "all"], help="global_mmlu: culturally agnostic/sensitive")
    p.add_argument("--drop-misaligned", action="store_true",
                   help="global_mmlu: drop subjects/questions whose gold answer differs across languages")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", required=True)
    p.set_defaults(fn=cmd_add_external)

    p = sub.add_parser("ping")
    p.add_argument("--items", required=True)
    p.add_argument("--configs", required=True)
    p.add_argument("--only", help="comma-separated config names")
    p.add_argument("--n", type=int, default=2, help="items per language")
    p.add_argument("--temperature", type=float, default=0.7)
    p.set_defaults(fn=cmd_ping)

    p = sub.add_parser("build-bank")
    p.add_argument("--items", required=True)
    p.add_argument("--configs", required=True)
    p.add_argument("--db", default="bank.sqlite")
    p.add_argument("--temperature", type=float, default=0.7)
    p.add_argument("--runs", type=int, default=24, help="runs per item at --temperature")
    p.add_argument("--t0-runs", type=int, default=3, help="runs per item at T=0 (>=3 to measure nondeterminism)")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--only", help="comma-separated config names (build one config at a time)")
    p.add_argument("--limit-items", type=int, help="pilot: only the cases of the first N items")
    p.add_argument("--dry-run", action="store_true", help="print how many calls are needed and stop")
    p.set_defaults(fn=cmd_build_bank)

    p = sub.add_parser("regrade", help="recompute grading fields from stored responses with the current parser")
    p.add_argument("--db", required=True)
    p.add_argument("--items", required=True)
    p.set_defaults(fn=cmd_regrade)

    p = sub.add_parser("export-bank")
    p.add_argument("--db", required=True)
    p.add_argument("--items", required=True)
    p.add_argument("--configs", required=True)
    p.add_argument("--out", default="bank.npz")
    p.add_argument("--grading", choices=["lenient", "strict"], default="lenient",
                   help="lenient = parser v3, the last answer that a response states (primary); strict = only the requested format (sensitivity analysis)")
    p.add_argument("--truth-only-from", type=int,
                   help="T>0 runs with index >= this go to the truth pool only (select/gate = split of the first runs)")
    p.set_defaults(fn=cmd_export_bank)

    p = sub.add_parser("sim-bank")
    p.add_argument("--items", help="items.jsonl (default: generate)")
    p.add_argument("--cases", type=int, default=300)
    p.add_argument("--runs", type=int, default=24)
    p.add_argument("--t0-runs", type=int, default=3)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--out", default="bank_sim.npz")
    p.set_defaults(fn=cmd_sim_bank)

    def analysis_args(p):
        p.add_argument("--quick", action="store_true")
        p.add_argument("--experiments", help="comma list of: main,sequences,language,mechanism,skew,suite_size,budget")
        p.add_argument("--policies", help="suite policies, e.g. replay,replay_fixed,random,cross_rendered")
        p.add_argument("--traffic", help="e.g. en=0.8,es=0.08,zh=0.06,hi=0.04,sw=0.02")
        p.add_argument("--exclude-invalid", action="store_true", help="drop items native speakers rejected")
        p.add_argument("--pool-fractions", help="share of runs in the select,gate,truth pools (default 0.25,0.5,0.25)")
        p.add_argument("--seed", type=int, default=0)
        for k, typ in (("alpha", float), ("eps", float), ("eps-lang", float), ("suite-size", int), ("rep-n", int),
                       ("n-aa", int), ("n-real", int), ("seq-n", int), ("seq-len", int), ("min-share", float)):
            p.add_argument(f"--{k}", type=typ)

    p = sub.add_parser("analyze")
    p.add_argument("--bank", required=True)
    p.add_argument("--out", default="results")
    p.add_argument("--languages", help="restrict to these languages")
    p.add_argument("--tasks", help="restrict to these tasks, e.g. arithmetic,lookup")
    analysis_args(p)
    p.set_defaults(fn=cmd_analyze)

    p = sub.add_parser("pool", help="pooled release-level estimates across datasets (bootstrap over configs)")
    p.add_argument("--results", required=True, help="folder with one analyze output per dataset")
    p.add_argument("--datasets", default="ours,belebele,mgsm,global_mmlu,xquad")
    p.add_argument("--out", help="default <results>/pooled.csv")
    p.add_argument("--n-boot", type=int, default=2000)
    p.add_argument("--seed", type=int, default=0)
    p.set_defaults(fn=cmd_pool)

    p = sub.add_parser("analyze-extras", help="Phase 6 analyses on one bank (needs <out>/raw/main.csv from analyze)")
    p.add_argument("--bank", required=True)
    p.add_argument("--out", required=True, help="the dataset's analyze output dir, e.g. results/ours")
    p.add_argument("--what", default="fixed_transfer,language_specific,truth,all_pairs,cross_lingual")
    p.add_argument("--n-boot", type=int, default=1000)
    p.add_argument("--always", default="qwen3-8b-bf16->qwen3-8b-q4", help="pairs always listed by language_specific")
    analysis_args(p)
    p.set_defaults(fn=cmd_analyze_extras)

    p = sub.add_parser("analyze-suite", help="analyze several banks identically and compare across datasets")
    p.add_argument("--banks", required=True, help="name=path pairs, e.g. ours=bank.npz,belebele=bank_belebele.npz")
    p.add_argument("--out", default="results_suite")
    analysis_args(p)
    p.set_defaults(fn=cmd_analyze_suite)

    a = ap.parse_args(argv)
    a.fn(a)


if __name__ == "__main__":
    main(sys.argv[1:])
