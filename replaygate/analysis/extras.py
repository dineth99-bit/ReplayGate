"""Additional offline analyses (Phase 6). No model calls; they read a bank (and, where noted,
the per-replicate `raw/main.csv` written by `analyze`) and write suffixed files next to the
standard tables, never replacing them.

fixed_transfer      `skew` and `language` with G2 on replay_fixed suites (cfg.transfer_suite)
language_specific   pairs where a non-English language regresses (> eps_lang) while English is
                    not worse (d_en <= 0) or the population is not worse (d_pop <= eps): true
                    deltas and the block rate of every gate x policy (Wilson CI over replicates)
truth_uncertainty   bootstrap over items (within language) and truth-pool runs: 95% CIs for
                    d_pop and every d_lang per pair, label (worse / gray / not_worse) stability
stable_label_tables disagreement and language-blind tables on pairs with stable labels only
all_pairs           every ordered pair of configs within a group (single-change mechanism label
                    or "composite"), CIs from a bootstrap over CONFIGS (resample configs within a
                    group, rebuild the pairs), next to the baseline-only tables
"""
from __future__ import annotations

import copy
from itertools import permutations
from pathlib import Path

import numpy as np
import pandas as pd

from ..stats import wilson_interval
from . import report
from .experiments import AnalysisConfig, _pairs, predecessor, run_all, run_main, truth_table
from .world import World, clean

FIXED_SUFFIX = "__replay_fixed"


def _log(*_):
    pass


# ----------------------------------------------------------------------------- item 1
def fixed_transfer(bank, cfg: AnalysisConfig, out_dir, item_mask=None, log=_log) -> dict:
    """Language transfer on fixed suites (native replay_fixed; cross-rendered = cross_rendered_fixed,
    i.e. only verified renderings) and skew with G2 on replay_fixed and on cross_rendered_fixed."""
    c = copy.deepcopy(cfg)
    c.transfer_suite = "replay_fixed"
    res = run_all(bank, c, ["skew", "language"], item_mask=item_mask, log=log)
    c2 = copy.deepcopy(cfg)
    c2.transfer_suite = "cross_rendered_fixed"
    res_xr = run_all(bank, c2, ["skew"], item_mask=item_mask, log=log)
    out = Path(out_dir)
    (out / "raw").mkdir(parents=True, exist_ok=True)
    for k in ("skew", "language"):
        res[k].to_csv(out / "raw" / f"{k}{FIXED_SUFFIX}.csv", index=False)
    res_xr["skew"].to_csv(out / "raw" / "skew__cross_rendered_fixed.csv", index=False)
    report.skew(res["skew"]).to_csv(out / f"skew{FIXED_SUFFIX}.csv", index=False)
    report.skew(res_xr["skew"]).to_csv(out / "skew__cross_rendered_fixed.csv", index=False)
    for name, kw in (("language_transfer", {}), ("language_transfer_target_only", {"target_only": True,
                                                                                  "eps_lang": c.eps_lang})):
        for k, m in report.language_matrices(res["language"], **kw).items():
            m.to_csv(out / f"{name}__{k}{FIXED_SUFFIX}.csv")
    return res


# ----------------------------------------------------------------------------- item 2
def language_specific(main: pd.DataFrame, truth: pd.DataFrame, eps: float, eps_lang: float,
                      always=()) -> pd.DataFrame:
    langs = [c[2:] for c in truth.columns if c.startswith("d_") and c != "d_pop"]
    non_en = [l for l in langs if l != "en"]
    t = truth.copy()
    t["regressed_languages"] = t.apply(lambda r: ",".join(l for l in non_en if r[f"d_{l}"] > eps_lang), axis=1)
    t["lang_regression"] = t["regressed_languages"] != ""
    t["en_not_worse"] = (t["d_en"] <= 0) if "d_en" in t else False
    t["pop_not_worse"] = t["d_pop"] <= eps
    t["requested"] = t["pair"].isin(list(always))
    sel = t[(t["lang_regression"] & (t["en_not_worse"] | t["pop_not_worse"])) | t["requested"]]
    real = main[main["kind"] == "real"]
    rows = []
    for (mode, group, pair, gate, policy), g in real.groupby(["mode", "group", "pair", "gate", "policy"]):
        n, x = len(g), int(g["block"].astype(bool).sum())
        lo, hi = wilson_interval(x, n)
        rows.append({"mode": mode, "group": group, "pair": pair, "gate": gate, "policy": policy,
                     "block_rate": x / n if n else np.nan, "ci_low": lo, "ci_high": hi, "n": n})
    rates = pd.DataFrame(rows)
    return sel.merge(rates, on=["mode", "group", "pair"], how="left")


# ----------------------------------------------------------------------------- item 5
def _label(d: np.ndarray | float, thr: float):
    d = np.asarray(d, dtype=float)
    return np.where(d > thr, "worse", np.where(d <= 0, "not_worse", "gray"))


def truth_uncertainty(bank, cfg: AnalysisConfig, n_boot: int = 1000, seed: int = 0, item_mask=None,
                      resample: str = "runs") -> pd.DataFrame:
    """Per release pair (baseline -> candidate) and quantity (d_pop, d_<lang>): point estimate
    (the analysis truth), 95% percentile CI from resampling truth-pool runs independently per config
    and item (resample="runs": the items are the population of this design; used for label
    stability) or, in addition, items within each language with their traffic weights
    (resample="items_runs": a generalization CI to other items of the same kind); the label
    (worse: d > eps for d_pop, > eps_lang for d_lang; not_worse: d <= 0; gray between) and the
    share of draws whose label differs from the point label (flip_share; stable if <= 0.10)."""
    if resample not in ("runs", "items_runs"):
        raise ValueError(f"resample must be 'runs' or 'items_runs', got {resample!r}")
    rows = []
    for m_i, mode in enumerate(bank.modes):
        world = World(bank, mode, cfg.traffic, item_mask=item_mask, pool_fractions=cfg.pool_fractions)
        runs = np.asarray(world.pools.truth)
        for g_i, group in enumerate(bank.groups):
            base, pairs = _pairs(world, group)
            for p_i, (_, cand, mech) in enumerate(pairs):
                rng = np.random.default_rng([seed, m_i, g_i, p_i])
                draws = {l: np.empty(n_boot) for l in world.langs}
                for l in world.langs:
                    idx, lw = world.lang_items[l], world.lang_w[l]
                    for b in range(n_boot):
                        s = rng.integers(0, len(idx), len(idx)) if resample == "items_runs" else np.arange(len(idx))
                        it, w = idx[s], lw[s] / lw[s].sum()
                        rc = runs[rng.integers(0, len(runs), (len(it), len(runs)))]
                        rb = runs[rng.integers(0, len(runs), (len(it), len(runs)))]
                        pc = world.f[cand][it[:, None], rc].mean(axis=1)
                        pb = world.f[base][it[:, None], rb].mean(axis=1)
                        draws[l][b] = float(w @ (pc - pb))
                draws = {l: clean(v) for l, v in draws.items()}
                draws_pop = clean(sum(world.traffic[l] * draws[l] for l in world.langs))
                point = {"d_pop": world.d_pop(cand, base), **{f"d_{l}": v for l, v in world.d_lang(cand, base).items()}}
                for q, dr in (("d_pop", draws_pop), *((f"d_{l}", draws[l]) for l in world.langs)):
                    thr = cfg.eps if q == "d_pop" else cfg.eps_lang
                    lab = str(_label(point[q], thr))
                    flip = float((_label(dr, thr) != lab).mean())
                    rows.append({"mode": mode, "group": group["name"],
                                 "pair": f"{bank.configs[base]['name']}->{bank.configs[cand]['name']}",
                                 "mechanism": mech, "quantity": q, "estimate": point[q],
                                 "ci_low": float(np.quantile(dr, 0.025)), "ci_high": float(np.quantile(dr, 0.975)),
                                 "label": lab, "flip_share": flip, "stable": flip <= 0.10,
                                 "n_boot": n_boot, "truth_runs": len(runs), "resample": resample})
    return pd.DataFrame(rows)


def stable_label_tables(main: pd.DataFrame, truth: pd.DataFrame, tu: pd.DataFrame, eps: float,
                        eps_lang: float) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Disagreement ('population': pairs whose d_pop label is stable; 'any_language': pairs whose
    d_pop and all d_lang labels are stable) and language-blind misses (language l: pairs whose
    d_l label is stable), using the standard report functions."""
    key = ["mode", "group", "pair"]
    st = tu.pivot_table(index=key, columns="quantity", values="stable", aggfunc="first").reset_index()
    tr = truth.merge(st, on=key, how="left", suffixes=("", "_stable"))
    lang_cols = [c for c in truth.columns if c.startswith("d_") and c != "d_pop"]
    pop_ok = tr[key][tr["d_pop_stable"].astype(bool)]
    all_ok = tr[key][tr[[f"{c}_stable" for c in ["d_pop", *lang_cols]]].astype(bool).all(axis=1)]
    dis = []
    for label, ok in (("population", pop_ok), ("any_language", all_ok)):
        m = main.merge(ok, on=key)
        d = report.disagreement(m, truth.merge(ok, on=key), eps, eps_lang) if len(m) else pd.DataFrame()
        if len(d):
            d = d[d["truth_label"] == label]
        dis.append(d)
    t_lang = truth.copy()
    for c in lang_cols:
        bad = ~tr[f"{c}_stable"].astype(bool).to_numpy()
        t_lang.loc[bad, c] = np.nan            # unstable label: excluded for that language
    lb = report.language_blind(main, t_lang, eps_lang)
    return pd.concat(dis, ignore_index=True), lb


# ----------------------------------------------------------------------------- item 4
def single_change_label(a: dict, b: dict) -> str:
    """Mechanism of the change a -> b when exactly one thing differs, "composite" when several do,
    "no_difference" when no recorded attribute differs.
    Things: base model (family; a family change is a model_swap and may also change size),
    size within a family (model_size), quantization, prompt (incl. the B2 lookup rule and instruction patches), retriever (retrieval_k)."""
    def g(c, k, default=None):
        v = c.get(k, default)
        return default if v is None else v
    fam = g(a, "family") != g(b, "family")
    size = g(a, "size") != g(b, "size")
    others = {"quantization": g(a, "quant") != g(b, "quant"),
              "prompt": g(a, "prompt", "v1") != g(b, "prompt", "v1") or g(a, "lookup_rule", False) != g(b, "lookup_rule", False)
                        or g(a, "instruction_patches", []) != g(b, "instruction_patches", []),
              "retriever": g(a, "retrieval_k") != g(b, "retrieval_k")}
    if fam:
        return "model_swap" if not any(others.values()) else "composite"
    changed = [k for k, v in others.items() if v] + (["model_size"] if size else [])
    if not changed:
        return "no_difference"          # no recorded attribute differs (e.g. configs without metadata)
    return changed[0] if len(changed) == 1 else "composite"


def ordered_pairs(bank) -> list[dict]:
    """Every ordered pair of distinct configs within each group, each kept once: a pair that
    occurs in several groups is kept in the group whose baseline has the base config's family
    (else the first group)."""
    by_name = {c["name"]: c for c in bank.configs}
    chosen: dict[tuple, dict] = {}
    for g in bank.groups:
        names = [g["baseline"], *g["candidates"]]
        fam = by_name[g["baseline"]].get("family")
        for a, b in permutations(names, 2):
            prefer = by_name[a].get("family") == fam
            if (a, b) not in chosen or (prefer and not chosen[(a, b)]["preferred"]):
                chosen[(a, b)] = {"group": g["name"], "base": a, "cand": b, "preferred": prefer,
                                  "label": single_change_label(by_name[a], by_name[b])}
    return list(chosen.values())


def config_bootstrap(per_pair: pd.DataFrame, configs_by_group: dict, n_boot: int = 1000,
                     rng: np.random.Generator | None = None) -> tuple[float, float, float]:
    """Mean of per-pair values; 95% percentile CI from resampling CONFIGS within each group
    (with replacement) and rebuilding the ordered pairs among the resampled configs: a pair
    (a, b) gets weight count(a) * count(b) in a draw (pairs of a config with itself do not exist)."""
    rng = rng or np.random.default_rng(0)
    vals = per_pair["value"].to_numpy(dtype=float)
    if len(vals) == 0:
        return (np.nan, np.nan, np.nan)
    point = float(vals.mean())
    pos = {}
    for g, names in configs_by_group.items():
        for k, n in enumerate(names):
            pos[(g, n)] = k
    gi = per_pair["group"].to_numpy()
    ia = np.array([pos[(g, a)] for g, a in zip(gi, per_pair["base"])])
    ib = np.array([pos[(g, b)] for g, b in zip(gi, per_pair["cand"])])
    boots = []
    for _ in range(n_boot):
        w = np.zeros(len(vals))
        for g, names in configs_by_group.items():
            counts = np.bincount(rng.integers(0, len(names), len(names)), minlength=len(names))
            m = gi == g
            w[m] = counts[ia[m]] * counts[ib[m]]
        if w.sum() > 0:
            boots.append(float(w @ vals / w.sum()))
    if not boots:
        return (point, np.nan, np.nan)
    return (point, float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975)))


def all_pairs(bank, cfg: AnalysisConfig, item_mask=None, log=_log) -> tuple[pd.DataFrame, pd.DataFrame]:
    """run_main for every ordered pair (no A/A replicates); returns (main rows, truth table)."""
    pairs = ordered_pairs(bank)
    c = copy.deepcopy(cfg)
    c.n_aa = 0
    mains, truths = [], []
    for m_i, mode in enumerate(bank.modes):
        world = World(bank, mode, cfg.traffic, item_mask=item_mask, pool_fractions=cfg.pool_fractions)
        for g_i, group in enumerate(bank.groups):
            orig_pred = bank.configs[predecessor(world, group)]["name"]
            names = [group["baseline"], *group["candidates"]]
            for a_i, a in enumerate(names):
                cands = [p for p in pairs if p["group"] == group["name"] and p["base"] == a]
                if not cands:
                    continue
                derived = {"name": group["name"], "baseline": a, "candidates": [p["cand"] for p in cands],
                           "mechanisms": {p["cand"]: p["label"] for p in cands},
                           "predecessor": orig_pred if orig_pred != a else group["baseline"]}
                log(f"  [{mode}] {group['name']}: all pairs from {a} ({len(cands)})")
                rng = np.random.default_rng([cfg.seed, g_i, m_i, 100 + a_i])
                mains.append(run_main(world, derived, c, rng))
                t = truth_table(world, derived)
                t.insert(0, "group", group["name"])
                t.insert(0, "mode", mode)
                truths.append(t)
    return pd.concat(mains, ignore_index=True), pd.concat(truths, ignore_index=True)


def _per_pair_metrics(main: pd.DataFrame, truth: pd.DataFrame, eps: float, eps_lang: float) -> pd.DataFrame:
    """One value per (pair, gate, policy, metric): power, disagreement (population / any_language)
    and language-blind miss per language, with the same eligibility rules as the report."""
    real = main[main["kind"] == "real"].merge(truth, on=["mode", "group", "pair", "mechanism"], how="left",
                                               suffixes=("", "_t"))
    lang_cols = [c for c in truth.columns if c.startswith("d_") and c != "d_pop"]
    real["max_lang"] = real[lang_cols].max(axis=1)
    real["block"] = real["block"].astype(bool)
    keys = ["mode", "group", "pair", "mechanism", "gate", "policy"]
    out = []

    def add(df, metric, col, language="-"):
        if df.empty:
            return
        v = df.groupby(keys)[col].mean().rename("value").reset_index()
        v["metric"], v["language"] = metric, language
        out.append(v)

    add(real[real["d_pop"] > eps].assign(x=lambda d: d["block"]), "power", "x")
    clear = (real["d_pop"] > eps) | (real["d_pop"] <= 0)
    add(real[clear].assign(x=lambda d: d["block"] != (d["d_pop"] > eps)), "disagreement_population", "x")
    should = (real["d_pop"] > eps) | (real["max_lang"] > eps_lang)
    clear = should | ((real["d_pop"] <= 0) & (real["max_lang"] <= 0))
    add(real[clear].assign(x=lambda d: d["block"] != ((d["d_pop"] > eps) | (d["max_lang"] > eps_lang))),
        "disagreement_any_language", "x")
    for c in lang_cols:
        add(real[real[c] > eps_lang].assign(x=lambda d: ~d["block"]), "language_blind_miss", "x", c[2:])
    return pd.concat(out, ignore_index=True)


def all_pairs_summary(main: pd.DataFrame, truth: pd.DataFrame, bank, cfg: AnalysisConfig,
                      n_boot: int = 1000, seed: int = 0) -> pd.DataFrame:
    per = _per_pair_metrics(main, truth, cfg.eps, cfg.eps_lang)
    split = per["pair"].str.split("->", n=1, expand=True)
    per["base"], per["cand"] = split[0], split[1]
    cbg = {g["name"]: [g["baseline"], *g["candidates"]] for g in bank.groups}
    rows = []
    for subset, mask in (("all", None), ("single_change", ~per["mechanism"].isin(["composite", "no_difference"])),
                         ("composite", per["mechanism"] == "composite")):
        sub = per if mask is None else per[mask]
        for k, g in sub.groupby(["mode", "metric", "language", "gate", "policy"]):
            m, lo, hi = config_bootstrap(g, cbg, n_boot, np.random.default_rng(seed))
            rows.append({"variant": "all_pairs", "subset": subset, **dict(zip(["mode", "metric", "language", "gate",
                                                                            "policy"], k)),
                         "rate": m, "ci_low": lo, "ci_high": hi, "ci": "bootstrap over configs",
                         "n_pairs": int(g["pair"].nunique()),
                         "n_configs": len({*g["base"], *g["cand"]})})
    return pd.DataFrame(rows)


def baseline_only_summary(out_dir) -> pd.DataFrame:
    """The baseline-only rows already written by `analyze` (cluster bootstrap over pairs), in the
    same long format as all_pairs_summary, for a side-by-side table."""
    out = Path(out_dir)
    rows = []
    p = pd.read_csv(out / "power.csv")
    rows.append(p.assign(metric="power", language="-"))
    d = pd.read_csv(out / "disagreement.csv")
    rows.append(d.assign(metric="disagreement_" + d["truth_label"], language="-").drop(columns=["truth_label"]))
    lb = pd.read_csv(out / "language_blind_miss.csv")
    rows.append(lb.assign(metric="language_blind_miss"))
    df = pd.concat(rows, ignore_index=True)
    df["variant"], df["subset"], df["ci"] = "baseline_only", "all", "cluster bootstrap over pairs"
    return df[["variant", "subset", "mode", "metric", "language", "gate", "policy", "rate", "ci_low", "ci_high",
               "ci", "n_pairs"]]


# ----------------------------------------------------------------------------- Phase 8: cross-lingual correlation
def cross_lingual_correlation(bank, cfg: AnalysisConfig, n_boot: int = 1000, seed: int = 0, item_mask=None):
    """Per mode and group baseline: Pearson r between languages of the per-case baseline failure
    probability (truth pool), for every language pair, cases aligned by (case_id, paraphrase); and the
    mean over language pairs with a 95% bootstrap CI over cases (cases resampled jointly for all pairs).
    A pair is undefined (NaN, left out of the mean) if either language's profile is constant. Both
    group baselines use the same case resamples (rng seeded by mode only), so their draws can be
    averaged per draw index. Returns (pairs, summary, draws)."""
    from itertools import combinations
    pair_rows, summ, draw_rows = [], [], []

    def corr(a, b):
        ok = np.isfinite(a) & np.isfinite(b)
        a, b = a[ok], b[ok]
        if len(a) < 3 or a.std() == 0 or b.std() == 0:
            return np.nan, int(len(a))
        return float(np.corrcoef(a, b)[0, 1]), int(len(a))

    for m_i, mode in enumerate(bank.modes):
        world = World(bank, mode, cfg.traffic, item_mask=item_mask, pool_fractions=cfg.pool_fractions)
        it = world.items.assign(case=world.items["case_id"].astype(str) + "#" + world.items["paraphrase"].astype(str))
        for g_i, group in enumerate(bank.groups):
            base = bank.cidx(group["baseline"])
            p = it.assign(p=world.p_truth(base)).pivot_table(index="case", columns="language", values="p", aggfunc="mean")
            langs = [l for l in world.langs if l in p.columns]
            lp = list(combinations(langs, 2))
            X = p[langs].to_numpy(dtype=float)
            rs = []
            for a, b in lp:
                r, n = corr(X[:, langs.index(a)], X[:, langs.index(b)])
                rs.append(r)
                pair_rows.append({"mode": mode, "group": group["name"], "baseline": group["baseline"],
                                  "lang_pair": f"{a}-{b}", "r": r, "n_cases": n})
            rng = np.random.default_rng([seed, m_i])
            draws = []
            for d_i in range(n_boot):
                Xb = X[rng.integers(0, len(X), len(X))]
                v = [corr(Xb[:, langs.index(a)], Xb[:, langs.index(b)])[0] for a, b in lp]
                v = [x for x, r0 in zip(v, rs) if np.isfinite(r0) and np.isfinite(x)]
                draws.append(float(np.mean(v)) if v else np.nan)
                draw_rows.append({"mode": mode, "group": group["name"], "draw": d_i, "mean_r": draws[-1]})
            draws = [d for d in draws if np.isfinite(d)]
            ok = [r for r in rs if np.isfinite(r)]
            summ.append({"mode": mode, "group": group["name"], "baseline": group["baseline"],
                         "mean_r": float(np.mean(ok)) if ok else np.nan,
                         "ci_low": float(np.quantile(draws, 0.025)) if draws else np.nan,
                         "ci_high": float(np.quantile(draws, 0.975)) if draws else np.nan,
                         "n_lang_pairs": len(ok), "n_lang_pairs_total": len(lp), "n_cases": len(X), "n_boot": n_boot})
    return pd.DataFrame(pair_rows), pd.DataFrame(summ), pd.DataFrame(draw_rows)
