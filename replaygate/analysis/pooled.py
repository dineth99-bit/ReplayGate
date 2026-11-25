"""Pooled estimates across datasets (post hoc).

Release-level metrics (power, disagreement, language-blind misses) rest on few release pairs per
dataset. Pooling puts the pairs of all datasets together: the estimate is the mean of per-pair
rates over all pairs (each pair weighs as in the per-dataset tables), and the 95% interval comes
from a bootstrap over CANDIDATE CONFIGS. The same configs appear in every dataset, so a config's
pairs are resampled together; this keeps the dependence between datasets in the interval.
Definitions follow analysis/report.py exactly (power: d_pop > eps; disagreement 'population' and
'any_language'; language-blind miss per language and its mean over non-English languages)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd


def config_bootstrap(rates, clusters, n_boot: int = 2000, seed: int = 0, return_draws: bool = False):
    """Mean of per-pair rates; percentile CI from resampling clusters (configs) with all their pairs.
    With a single cluster the interval is undefined (NaN)."""
    rates = np.asarray(rates, dtype=float)
    clusters = np.asarray(clusters)
    est = float(rates.mean()) if len(rates) else float("nan")
    ids = np.unique(clusters)
    if len(ids) < 2:
        out = (est, float("nan"), float("nan"))
        return (*out, np.array([])) if return_draws else out
    by = [rates[clusters == c] for c in ids]
    sums, counts = np.array([b.sum() for b in by]), np.array([len(b) for b in by])
    rng = np.random.default_rng(seed)
    pick = rng.integers(0, len(ids), size=(n_boot, len(ids)))
    draws = sums[pick].sum(axis=1) / counts[pick].sum(axis=1)
    out = (est, float(np.quantile(draws, 0.025)), float(np.quantile(draws, 0.975)))
    return (*out, draws) if return_draws else out


def _units(main: pd.DataFrame, truth: pd.DataFrame, eps: float, eps_lang: float) -> pd.DataFrame:
    """One row per (metric, gate, policy, language, pair): the pair's rate over its replicates."""
    real = main[main["kind"] == "real"].merge(truth, on=["mode", "group", "pair", "mechanism"], how="left",
                                               suffixes=("", "_t"))
    lang_cols = [c for c in truth.columns if c.startswith("d_") and c != "d_pop"]
    real["max_lang"] = real[lang_cols].max(axis=1)
    real["block"] = real["block"].astype(bool)
    keys = ["mode", "gate", "policy", "pair"]
    parts = []
    w = real[real["d_pop"] > eps]
    parts.append(w.groupby(keys)["block"].mean().rename("value").reset_index().assign(metric="power", language="-"))
    for label, should, clear in (
        ("population", real["d_pop"] > eps, (real["d_pop"] > eps) | (real["d_pop"] <= 0)),
        ("any_language", (real["d_pop"] > eps) | (real["max_lang"] > eps_lang),
         (real["d_pop"] > eps) | (real["max_lang"] > eps_lang) | ((real["d_pop"] <= 0) & (real["max_lang"] <= 0))),
    ):
        sub = real[clear].assign(wrong=lambda d: d["block"] != should[clear])
        parts.append(sub.groupby(keys)["wrong"].mean().rename("value").reset_index()
                     .assign(metric=f"disagreement_{label}", language="-"))
    for col in lang_cols:
        sub = real[real[col] > eps_lang].assign(miss=lambda d: ~d["block"])
        if len(sub):
            parts.append(sub.groupby(keys)["miss"].mean().rename("value").reset_index()
                         .assign(metric="language_blind_miss", language=col[2:]))
    return pd.concat(parts, ignore_index=True)


def pooled_release_metrics(tables: dict, eps: float, eps_lang: float, n_boot: int = 2000, seed: int = 0) -> pd.DataFrame:
    """tables: {dataset: (main, truth)} with the raw per-replicate `main` rows and the truth table.
    Returns pooled rows per (mode, metric, gate, policy, language), plus the non-English mean of the
    language-blind miss rate (language 'non-English mean'), bootstrapped over candidate configs."""
    u = pd.concat([_units(m, t, eps, eps_lang).assign(dataset=ds) for ds, (m, t) in tables.items()],
                  ignore_index=True)
    u["cluster"] = u["pair"].str.split("->").str[-1]
    rows = []
    for (mode, metric, gate, pol, lang), g in u.groupby(["mode", "metric", "gate", "policy", "language"]):
        est, lo, hi = config_bootstrap(g["value"].to_numpy(), g["cluster"].to_numpy(), n_boot, seed)
        rows.append({"mode": mode, "metric": metric, "gate": gate, "policy": pol, "language": lang, "rate": est,
                     "ci_low": lo, "ci_high": hi, "n_pairs": len(g), "n_configs": g["cluster"].nunique(),
                     "n_datasets": g["dataset"].nunique()})
    # non-English mean of per-language pooled miss rates, configs resampled jointly for all languages
    lb = u[(u["metric"] == "language_blind_miss") & (u["language"] != "en")]
    for (mode, gate, pol), g in lb.groupby(["mode", "gate", "policy"]):
        langs = sorted(g["language"].unique())
        ids = np.unique(g["cluster"])
        est = float(np.mean([g.loc[g["language"] == l, "value"].mean() for l in langs]))
        rng = np.random.default_rng(seed)
        draws = []
        for _ in range(n_boot):
            pick = rng.choice(ids, size=len(ids), replace=True)
            cnt = pd.Series(pick).value_counts()
            per = []
            for l in langs:
                gl = g[(g["language"] == l) & g["cluster"].isin(cnt.index)]
                if len(gl):
                    w = gl["cluster"].map(cnt).to_numpy()
                    per.append(float((gl["value"].to_numpy() * w).sum() / w.sum()))
            draws.append(np.mean(per) if per else np.nan)
        draws = np.asarray(draws, dtype=float)
        rows.append({"mode": mode, "metric": "language_blind_miss", "gate": gate, "policy": pol,
                     "language": "non-English mean", "rate": est,
                     "ci_low": float(np.nanquantile(draws, 0.025)) if len(ids) > 1 else np.nan,
                     "ci_high": float(np.nanquantile(draws, 0.975)) if len(ids) > 1 else np.nan,
                     "n_pairs": int(g[["dataset", "pair"]].drop_duplicates().shape[0]),
                     "n_configs": len(ids), "n_datasets": g["dataset"].nunique()})
    return pd.DataFrame(rows)


def pool_results(results: str | Path, datasets: list[str], eps: float, eps_lang: float, n_boot: int = 2000,
                 seed: int = 0) -> pd.DataFrame:
    """Read results/<ds>/raw/main.csv and raw/truth.csv for every dataset and pool them."""
    r = Path(results)
    tables = {ds: (pd.read_csv(r / ds / "raw" / "main.csv"), pd.read_csv(r / ds / "raw" / "truth.csv"))
              for ds in datasets}
    return pooled_release_metrics(tables, eps, eps_lang, n_boot, seed)
