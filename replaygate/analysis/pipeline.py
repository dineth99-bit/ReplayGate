"""Run every analysis on a bank and write tables, figures, summary.md and a manifest."""
from __future__ import annotations

import datetime as dt
import json
from dataclasses import asdict
from pathlib import Path

import numpy as np

from ..bank.store import Bank
from ..tasks import sha256_file
from . import plots, report
from .experiments import EXPERIMENTS, AnalysisConfig, run_all


def analyze(bank_path: str, out_dir: str, cfg: AnalysisConfig, experiments=tuple(EXPERIMENTS),
            exclude_invalid: bool = False, languages: list[str] | None = None, tasks: list[str] | None = None,
            log=print) -> dict:
    out = Path(out_dir)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    bank = Bank.load(bank_path)
    filled = bank.fill_missing(np.random.default_rng(cfg.seed))
    if any(filled.values()):
        log(f"warning: imputed missing runs {filled}")
    mask = np.ones(len(bank.items), dtype=bool)
    if exclude_invalid:
        mask &= bank.items["validated"].astype(object).ne(False).to_numpy()
    if languages:
        mask &= bank.items["language"].isin(languages).to_numpy()
    if tasks:
        mask &= bank.items["task"].isin(tasks).to_numpy()
    log(f"bank: {len(bank.configs)} configs, {int(mask.sum())} items, modes {bank.modes}, groups "
        f"{[g['name'] for g in bank.groups]}")
    sel = bank.items[mask]
    if "amplified" in cfg.policies and sel.groupby("task")["invariant"].nunique().max() <= 1:
        cfg.policies = tuple(p for p in cfg.policies if p != "amplified")
        log("note: these items have no question families (one invariant per task); 'amplified' skipped")
    bank.summary().to_csv(out / "bank_fail_rates.csv", index=False)

    res = run_all(bank, cfg, experiments, item_mask=mask, log=log)
    for k, v in res.items():
        v.to_csv(out / "raw" / f"{k}.csv", index=False)

    t = {}
    main, truth = res.get("main"), res["truth"]
    t["pair_language_deltas"] = truth
    if main is not None and not main.empty:
        t["type1_aa"] = report.type1(main)
        t["power"] = report.power(main, cfg.eps)
        t["disagreement"] = report.disagreement(main, truth, cfg.eps, cfg.eps_lang)
        t["language_blind_miss"] = report.language_blind(main, truth, cfg.eps_lang)
        t["rtm"] = report.rtm(res["rtm"], main)
        t["cost"] = main.groupby(["mode", "gate", "policy"])["cost"].mean().rename("mean_calls").reset_index()
    if "sequences" in res and not res["sequences"].empty:
        t["sequences"] = report.sequences(res["sequences"], cfg.eps)
    if "skew" in res and not res["skew"].empty:
        t["skew"] = report.skew(res["skew"])
    if "suite_size" in res and not res["suite_size"].empty:
        t["suite_size"] = report.suite_size(res["suite_size"], cfg.eps)
    if "budget" in res and not res["budget"].empty:
        t["budget"] = report.budget(res["budget"])
    if not res["paraphrase"].empty:
        t["paraphrase_sensitivity"] = res["paraphrase"]
    for k, v in t.items():
        v.to_csv(out / f"{k}.csv", index=False)
    lmats = report.language_matrices(res.get("language", None)) if "language" in res else {}
    lmats_only = report.language_matrices(res["language"], target_only=True, eps_lang=cfg.eps_lang) if "language" in res else {}
    mmats = report.mechanism_matrices(res["mechanism"]) if "mechanism" in res else {}
    for name, mats in (("language_transfer", lmats), ("language_transfer_target_only", lmats_only),
                       ("mechanism_transfer", mmats)):
        for k, m in mats.items():
            m.to_csv(out / f"{name}__{k}.csv")

    if "type1_aa" in t:
        plots.rate_bars(t["type1_aa"], out / "fig_type1_aa.png", "A/A false-block rate", ref=cfg.alpha)
        plots.rate_bars(t["power"], out / "fig_power.png", f"Power on releases worse overall (d_pop > {cfg.eps})")
        d = t["disagreement"]
        plots.rate_bars(d[d["truth_label"] == "population"], out / "fig_disagreement.png",
                        "Decision contradicts population truth")
        plots.language_blind_heatmap(t["language_blind_miss"], out / "fig_language_blind.png")
    plots.heatmaps(lmats, out / "fig_language_transfer.png",
                   "G2 detection of target-language regressions: native vs cross-rendered suites",
                   "regressed language (target)", "incident language (source)")
    plots.heatmaps(mmats, out / "fig_mechanism_transfer.png", "G2 detection: incident mechanism -> regression mechanism",
                   "regression mechanism", "incident mechanism")
    if "skew" in t:
        plots.skew_plot(t["skew"], out / "fig_skew.png")
    if "suite_size" in t:
        plots.suite_size_plot(t["suite_size"], out / "fig_suite_size.png")
    if "budget" in t:
        plots.budget_plot(t["budget"], out / "fig_budget.png")
    plots.pair_deltas(truth, out / "fig_pair_language_deltas.png")

    _summary_md(out, cfg, bank, t, lmats, mmats)
    manifest = {"bank": str(bank_path), "bank_sha256": sha256_file(bank_path), "bank_manifest": bank.manifest,
                "analysis_config": asdict(cfg), "experiments": list(experiments), "exclude_invalid": exclude_invalid,
                "languages": languages, "tasks": tasks, "imputed_missing": filled, "finished": dt.datetime.now().isoformat()}
    (out / "analysis_manifest.json").write_text(json.dumps(manifest, indent=2, default=str, ensure_ascii=False))
    return t


def _summary_md(out: Path, cfg, bank, t, lmats, mmats) -> None:
    md = report.to_markdown
    src = bank.manifest.get("source", "models")
    parts = [f"# Results summary\n\nBank source: **{src}**"
             + (" (simulated: for testing and planning only, not evidence)" if src == "simulator" else "")
             + f". alpha = {cfg.alpha}, eps = {cfg.eps}, eps_lang = {cfg.eps_lang}. "
             "All deltas are changes in failure rate (positive = worse).\n"]
    if "pair_language_deltas" in t:
        parts.append("## True per-language change for each release pair\n\n" + md(t["pair_language_deltas"]))
    if "type1_aa" in t:
        parts.append("## A/A false-block rate (Wilson 95% CI)\n\n" + md(t["type1_aa"]))
        parts.append("## Power on releases worse overall (cluster bootstrap over pairs)\n\n" + md(t["power"]))
        parts.append("## Estimand disagreement\n\n" + md(t["disagreement"]))
        parts.append("## Language-blind miss rate\n\n" + md(t["language_blind_miss"]))
        parts.append("## Regression to the mean: predicted vs observed rerun fail rate on replay suites\n\n" + md(t["rtm"]))
    if "sequences" in t:
        parts.append("## Release sequences: probability of any false block on A/A releases\n\n" + md(t["sequences"]))
    if "suite_size" in t:
        parts.append("## Replay suite size\n\n" + md(t["suite_size"]))
    if "skew" in t:
        parts.append("## English traffic share vs language-blind misses\n\n" + md(t["skew"]))
    if "budget" in t:
        parts.append("## Cost of language coverage (G4 budget x per-language floor)\n\n" + md(t["budget"]))
    if "paraphrase_sensitivity" in t:
        parts.append("## Paraphrase sensitivity\n\n" + md(t["paraphrase_sensitivity"]))
    for k, m in lmats.items():
        parts.append(f"## Language transfer: {k}\n\n" + md(m.reset_index()))
    for k, m in mmats.items():
        parts.append(f"## Mechanism transfer: {k}\n\n" + md(m.reset_index()))
    (out / "summary.md").write_text("\n".join(parts), encoding="utf-8")


def analyze_suite(banks: dict[str, str], out_dir: str, cfg: AnalysisConfig, experiments=tuple(EXPERIMENTS),
                  exclude_invalid: bool = False, log=print) -> "pd.DataFrame":
    """Analyze several banks (ours + external benchmarks) with identical settings, each into
    out_dir/<name>/, then compare the headline effects across datasets."""
    import copy
    import pandas as pd
    out = Path(out_dir)
    tables = {}
    for name, path in banks.items():
        log(f"== {name}: {path}")
        tables[name] = analyze(path, str(out / name), copy.deepcopy(cfg), experiments, exclude_invalid, log=log)
    cd = report.cross_dataset(tables)
    cd.to_csv(out / "cross_dataset.csv", index=False)
    plots.cross_dataset_plot(cd, out / "fig_cross_dataset.png")
    wide = cd.pivot_table(index=["mode", "metric"], columns="dataset", values="value", sort=False).reset_index()
    (out / "cross_dataset.md").write_text("# Headline effects across datasets\n\n" + report.to_markdown(wide),
                                          encoding="utf-8")
    return cd
