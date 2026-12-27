"""Statistical tools for gates. All tests are one-sided: a small p-value says the candidate is worse."""
from __future__ import annotations

import numpy as np

from ..analysis.clustered import cluster_mean_pvalue
from ..stats import mcnemar_pvalue_worse


def mcnemar(base: np.ndarray, cand: np.ndarray) -> float:
    """Exact McNemar test on paired outcomes. Valid when no item is used twice (a replay suite)."""
    base, cand = np.asarray(base, dtype=bool), np.asarray(cand, dtype=bool)
    return mcnemar_pvalue_worse(int((cand & ~base).sum()), int((~cand & base).sum()))


def clustered_test(diff: np.ndarray, items: np.ndarray) -> float:
    """One-sided t-test of mean(diff) <= 0 with an item-clustered variance. Use it whenever items can repeat. It needs enough
    distinct items for a variance estimate (as a rule of thumb, ten or more in which a version fails): with two items that
    are both newly wrong the variance is zero and p = 0. Use mcnemar on distinct items if there are fewer."""
    return cluster_mean_pvalue(diff, items)


def floor_allocation(traffic: dict, languages, floor: float) -> np.ndarray:
    """Share of the paired units each language gets: its traffic share, but at least `floor`, renormalised."""
    q = np.array([max(traffic[l], floor) for l in languages], dtype=float)
    return q / q.sum()


def stratified_units(ctx, n: int, floor: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """n units with a language floor. Returns (items, language index, importance weight): the mean of
    weight * (cand - base) is an unbiased estimate of the traffic-weighted change."""
    q = floor_allocation(ctx.traffic, ctx.languages, floor)
    lang = ctx.rng.choice(len(q), size=int(n), p=q)
    items = np.empty(int(n), dtype=np.int64)
    for j, l in enumerate(ctx.languages):
        m = lang == j
        if m.any():
            items[m] = ctx.sample(int(m.sum()), l)
    w = np.array([ctx.traffic[l] for l in ctx.languages]) / q
    return items, lang, w[lang]
