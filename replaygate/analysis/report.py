"""Turn raw experiment rows into the paper's tables.

Uncertainty conventions
  * Rates over replicates of a fixed null (A/A Type-I, sequence FWER): Wilson intervals.
  * Rates over real release pairs (power, disagreement, language-blind misses): mean of
    per-pair rates with a cluster bootstrap over PAIRS, and n_pairs reported. Replicates
    inside a pair only measure gate noise on that pair, not variation across releases.
Sign convention everywhere: d = change in FAILURE rate, positive = candidate is worse.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..stats import cluster_bootstrap_mean, wilson_interval


def _wilson_rows(df: pd.DataFrame, keys: list[str], col: str) -> pd.DataFrame:
    rows = []
    for k, g in df.groupby(keys, dropna=False):
        k = k if isinstance(k, tuple) else (k,)
        n, x = len(g), int(g[col].sum())
        lo, hi = wilson_interval(x, n)
        rows.append({**dict(zip(keys, k)), "rate": x / n if n else np.nan, "ci_low": lo, "ci_high": hi, "n": n})
    return pd.DataFrame(rows)


def _cluster_rows(df: pd.DataFrame, keys: list[str], col: str, cluster: str = "pair") -> pd.DataFrame:
    rows = []
    for k, g in df.groupby(keys, dropna=False):
        k = k if isinstance(k, tuple) else (k,)
        vals = [v[col].to_numpy(dtype=float) for _, v in g.groupby(cluster)]
        m, lo, hi = cluster_bootstrap_mean(vals)
        rows.append({**dict(zip(keys, k)), "rate": m, "ci_low": lo, "ci_high": hi,
                     "n_pairs": len(vals), "n_replicates": len(g)})
    return pd.DataFrame(rows)


def type1(main: pd.DataFrame) -> pd.DataFrame:
    return _wilson_rows(main[main["kind"] == "aa"], ["mode", "gate", "policy"], "block")


def power(main: pd.DataFrame, eps: float) -> pd.DataFrame:
    real = main[(main["kind"] == "real") & (main["d_pop"] > eps)]
    return _cluster_rows(real, ["mode", "gate", "policy"], "block")


def disagreement(main: pd.DataFrame, truth: pd.DataFrame, eps: float, eps_lang: float) -> pd.DataFrame:
    """How often the gate's decision contradicts the deployment-wide truth.
    'population': should block iff d_pop > eps (pairs with 0 < d_pop <= eps excluded).
    'any_language': should block iff d_pop > eps or some language d > eps_lang."""
    real = main[main["kind"] == "real"].merge(truth, on=["mode", "group", "pair", "mechanism"],
                                               how="left", suffixes=("", "_t"))
    lang_cols = [c for c in truth.columns if c.startswith("d_") and c != "d_pop"]
    real["max_lang"] = real[lang_cols].max(axis=1)
    out = []
    for label, should, clear in (
        ("population", real["d_pop"] > eps, (real["d_pop"] > eps) | (real["d_pop"] <= 0)),
        ("any_language", (real["d_pop"] > eps) | (real["max_lang"] > eps_lang),
         (real["d_pop"] > eps) | (real["max_lang"] > eps_lang) | ((real["d_pop"] <= 0) & (real["max_lang"] <= 0))),
    ):
        sub = real[clear].copy()
        sub["wrong"] = sub["block"] != should[clear]
        r = _cluster_rows(sub, ["mode", "gate", "policy"], "wrong")
        r.insert(0, "truth_label", label)
        out.append(r)
    return pd.concat(out, ignore_index=True)


def language_blind(main: pd.DataFrame, truth: pd.DataFrame, eps_lang: float) -> pd.DataFrame:
    """Per language l: among release pairs that regress l by more than eps_lang, how often
    does the gate PASS the release? (miss rate; 1 - this is per-language power)."""
    real = main[main["kind"] == "real"].merge(truth, on=["mode", "group", "pair", "mechanism"], how="left",
                                               suffixes=("", "_t"))
    out = []
    for col in [c for c in truth.columns if c.startswith("d_") and c != "d_pop"]:
        lang = col[2:]
        sub = real[real[col] > eps_lang].copy()
        if sub.empty:
            continue
        sub["miss"] = ~sub["block"]
        r = _cluster_rows(sub, ["mode", "gate", "policy"], "miss")
        r.insert(0, "language", lang)
        out.append(r)
    return pd.concat(out, ignore_index=True) if out else pd.DataFrame()


def sequences(seq: pd.DataFrame, eps: float) -> pd.DataFrame:
    aa = seq[seq["kind"] == "aa"]
    keys = ["mode", "gate", "policy"]
    fwer = aa.groupby(["mode", "group", "gate", "policy", "seq"])["block"].any().reset_index()
    a = _wilson_rows(fwer, keys, "block").rename(columns={"rate": "fwer", "ci_low": "fwer_low",
                                                                      "ci_high": "fwer_high", "n": "n_sequences"})
    b = _wilson_rows(aa, keys, "block").rename(columns={"rate": "aa_block_rate", "ci_low": "aa_low",
                                                        "ci_high": "aa_high", "n": "n_aa_steps"})
    worse = seq[(seq["kind"] == "real") & (seq["d_pop"] > eps)]
    c = worse.groupby(keys)["block"].mean().rename("power_on_worse_steps").reset_index()
    cost = seq.groupby(keys)["cost"].mean().rename("mean_cost").reset_index()
    return a.merge(b, on=keys).merge(c, on=keys, how="left").merge(cost, on=keys)


def language_matrices(lt: pd.DataFrame, target_only: bool = False, eps_lang: float = 0.02) -> dict[str, pd.DataFrame]:
    """native[ls, lt]: suite of language-ls incidents, detection of lt regressions.
    cross_rendered[ls, lt]: same incident cases rendered into lt.
    target_only: off-diagonal cells use only pairs that do NOT also regress the source language."""
    if lt.empty:
        return {}
    df = lt.copy()
    if target_only:
        df = df[(df["source_lang"] == df["target_lang"]) | (df["d_source"] <= eps_lang)]
    out = {}
    for mode, g in df.groupby("mode"):
        out[f"{mode}_native"] = g.pivot_table(index="source_lang", columns="target_lang", values="native_block", aggfunc="mean")
        out[f"{mode}_cross_rendered"] = g.pivot_table(index="source_lang", columns="target_lang", values="xr_block", aggfunc="mean")
    return out


def mechanism_matrices(mt: pd.DataFrame) -> dict[str, pd.DataFrame]:
    if mt.empty:
        return {}
    return {f"{mode}_{pol}": g.pivot_table(index="source_mech", columns="target_mech", values="detected", aggfunc="mean")
            for (mode, pol), g in mt.groupby(["mode", "policy"])}


def skew(sk: pd.DataFrame) -> pd.DataFrame:
    if sk.empty:
        return sk
    sk = sk.copy()
    sk["miss"] = ~sk["block"]
    r = _cluster_rows(sk, ["mode", "en_share", "gate", "language"], "miss")
    en = sk.groupby(["mode", "en_share"])["replay_en_fraction"].mean().rename("replay_en_fraction").reset_index()
    return r.merge(en, on=["mode", "en_share"], how="left")


def suite_size(ss: pd.DataFrame, eps: float) -> pd.DataFrame:
    rows = []
    for (mode, policy, size), g in ss.groupby(["mode", "policy", "size"]):
        sd = g.groupby("pair")["est"].std().mean()
        wrong_q = g[(g["d_pop"] > eps) & (g["d_suite"] <= 0)]
        clear = g[(g["d_pop"] > eps) | (g["d_pop"] <= 0)]
        rows.append({"mode": mode, "policy": policy, "size": size, "mean_actual_size": g["actual_size"].mean(),
                     "est_sd_within_pair": sd,
                     "mean_abs_gap_est_vs_pop": float((g["est"] - g["d_pop"]).abs().mean()),
                     "disagreement_population": float((clear["block"] != (clear["d_pop"] > eps)).mean()) if len(clear) else np.nan,
                     "pass_rate_when_worse_overall_but_better_on_suite": float((~wrong_q["block"]).mean()) if len(wrong_q) else np.nan,
                     "n_pairs": g["pair"].nunique()})
    return pd.DataFrame(rows)


def rtm(rtm_df: pd.DataFrame, main: pd.DataFrame) -> pd.DataFrame:
    out = rtm_df
    for pol, col in (("replay", "observed_rerun_fail_rate_on_replay"), ("replay_fixed", "observed_rerun_fail_rate_on_fixed")):
        aa = main[(main["kind"] == "aa") & (main["policy"] == pol) & (main["gate"] == "G1_stale_mcnemar")].copy()
        aa["config"] = aa["pair"].str.split("->").str[0]
        obs = aa.groupby(["mode", "group", "config"])["cand_rate"].mean().rename(col).reset_index()
        out = out.merge(obs, on=["mode", "group", "config"], how="left")
    return out


def to_markdown(df: pd.DataFrame, floatfmt: str = "{:.3f}") -> str:
    if df.empty:
        return "_(no rows)_\n"
    cols = list(df.columns)
    def fmt(v):
        if isinstance(v, float):
            return "" if np.isnan(v) else floatfmt.format(v)
        return str(v)
    lines = ["| " + " | ".join(cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    lines += ["| " + " | ".join(fmt(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join(lines) + "\n"


def budget(bd: pd.DataFrame) -> pd.DataFrame:
    if bd.empty:
        return bd
    real = bd[bd["kind"] == "real"].copy()
    real["miss"] = ~real["block"]
    r = _cluster_rows(real, ["mode", "gate", "budget", "floor", "language"], "miss")
    aa = _wilson_rows(bd[bd["kind"] == "aa"], ["mode", "gate", "budget", "floor"], "block").rename(
        columns={"rate": "aa_block_rate", "ci_low": "aa_low", "ci_high": "aa_high", "n": "n_aa"})
    return r.merge(aa, on=["mode", "gate", "budget", "floor"], how="left")


# ----------------------------------------------------------------------------- cross-dataset comparison
HEADLINES = [
    # (metric label, table, filter, column holding the rate)
    ("A/A false blocks: G1 stale, fixed suite", "type1_aa", {"gate": "G1_stale_mcnemar", "policy": "replay_fixed"}),
    ("A/A false blocks: G2 fresh replay", "type1_aa", {"gate": "G2_fresh_replay", "policy": "replay"}),
    ("A/A false blocks: G3L per language (no correction)", "type1_aa", {"gate": "G3L_per_language", "policy": "-"}),
    ("A/A false blocks: G4 stratified", "type1_aa", {"gate": "G4_stratified", "policy": "-"}),
    ("Power: G2 replay (unfixed)", "power", {"gate": "G2_fresh_replay", "policy": "replay"}),
    ("Power: G2 replay (fixed)", "power", {"gate": "G2_fresh_replay", "policy": "replay_fixed"}),
    ("Power: G3 representative", "power", {"gate": "G3_representative", "policy": "-"}),
    ("Power: G4 stratified", "power", {"gate": "G4_stratified", "policy": "-"}),
    ("Disagreement with population truth: G2 replay", "disagreement",
     {"gate": "G2_fresh_replay", "policy": "replay", "truth_label": "population"}),
    ("Disagreement with population truth: G3", "disagreement",
     {"gate": "G3_representative", "policy": "-", "truth_label": "population"}),
    ("Disagreement with population truth: G4", "disagreement",
     {"gate": "G4_stratified", "policy": "-", "truth_label": "population"}),
]
BLIND = [("Language-blind miss (non-English mean): G2 replay", {"gate": "G2_fresh_replay", "policy": "replay"}),
         ("Language-blind miss (non-English mean): G3", {"gate": "G3_representative", "policy": "-"}),
         ("Language-blind miss (non-English mean): G4", {"gate": "G4_stratified", "policy": "-"})]


def _pick(df: pd.DataFrame, flt: dict) -> pd.DataFrame:
    for k, v in flt.items():
        if k not in df.columns:
            return df.iloc[0:0]
        df = df[df[k] == v]
    return df


def cross_dataset(tables: dict[str, dict[str, pd.DataFrame]]) -> pd.DataFrame:
    """One long table: dataset x mode x headline metric, with the interval and the n behind it.
    The question it answers: does each effect replicate beyond the controlled benchmark?"""
    rows = []
    for name, t in tables.items():
        for label, table, flt in HEADLINES:
            if table not in t:
                continue
            for _, r in _pick(t[table], flt).iterrows():
                rows.append({"dataset": name, "mode": r["mode"], "metric": label, "value": r["rate"],
                             "ci_low": r.get("ci_low"), "ci_high": r.get("ci_high"),
                             "n": r.get("n", r.get("n_pairs"))})
        lb = t.get("language_blind_miss")
        if lb is not None and not lb.empty:
            for label, flt in BLIND:
                sub = _pick(lb[lb["language"] != "en"], flt)
                for mode, g in sub.groupby("mode"):
                    rows.append({"dataset": name, "mode": mode, "metric": label, "value": g["rate"].mean(),
                                 "ci_low": np.nan, "ci_high": np.nan, "n": int(g["n_pairs"].sum())})
        rt = t.get("rtm")
        if rt is not None and not rt.empty:
            for mode, g in rt.groupby("mode"):
                for col, label in (("predicted_rerun_fail_rate_on_replay", "RTM predicted rerun fail rate (replay)"),
                                   ("observed_rerun_fail_rate_on_replay", "RTM observed rerun fail rate (replay)")):
                    if col in g:
                        rows.append({"dataset": name, "mode": mode, "metric": label, "value": g[col].mean(),
                                     "ci_low": np.nan, "ci_high": np.nan, "n": len(g)})
    return pd.DataFrame(rows)
