"""Item-clustered tests.

A gate decision draws paired units with replacement, and the bank stores only a few runs per item, so the units of
one item reuse the same stored outcomes: they are dependent, and unit-level tests (exact McNemar, the unit-level
z-test) understate the variance of the mean paired difference. The A/A comparison of two independently collected
pools of the same configuration then rejects far more often than alpha. The tests here treat all units of an item
as one cluster and use the cluster-robust variance of the mean,

    mean = sum_u x_u / n,   Var = C/(C-1) * sum_c (S_c - n_c * mean)^2 / n^2,

with S_c and n_c the sum and count of item c's units and C the number of items, and a one-sided t reference with
C - 1 degrees of freedom (H0: mean <= 0). With one unit per item this is the usual one-sample t-test.

clustered_component_pvalues mirrors revision.component_pvalues (same allocation, draws and importance weights) with
clustered population and per-language tests; the recurrence test on the suite uses each suite item once and stays
an exact McNemar test. clustered_g3_pvalue is G3 with the clustered test.
"""
from __future__ import annotations

import numpy as np
from scipy.stats import t as student_t

from ..stats import mcnemar_pvalue_worse
from .gates import allocation


def cluster_mean_pvalue(x: np.ndarray, clusters: np.ndarray) -> float:
    """One-sided p-value for H0: E[x] <= 0 with an item-clustered (cluster-robust) variance."""
    x = np.asarray(x, dtype=float)
    n = len(x)
    if n == 0:
        return 1.0
    _, inv, cnt = np.unique(clusters, return_inverse=True, return_counts=True)
    C = len(cnt)
    mean = x.mean()
    if C < 2:
        return 1.0
    S = np.bincount(inv, weights=x, minlength=C)
    var = C / (C - 1) * float(((S - cnt * mean) ** 2).sum()) / n ** 2
    if var <= 0:
        return 1.0 if mean <= 0 else 0.0
    return float(student_t.sf(mean / np.sqrt(var), df=C - 1))


def _draw_units(world, rng, n, min_share):
    q = allocation(world, min_share)
    langs = world.langs
    qa = np.array([q[l] for l in langs])
    li = rng.choice(len(langs), size=n, p=qa)
    items = np.empty(n, dtype=np.int64)
    for j, l in enumerate(langs):
        m = li == j
        if m.any():
            items[m] = world.sample_items(int(m.sum()), rng, l)
    wt = np.array([world.traffic[l] / q[l] for l in langs])
    return li, items, wt


def clustered_component_pvalues(world, rng, base: int, cand: int, suite, n: int, min_share: float) -> dict:
    li, items, wt = _draw_units(world, rng, n, min_share)
    b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
    d = c.astype(float) - b
    p_pop = cluster_mean_pvalue(wt[li] * d, items)
    p_lang = {l: (cluster_mean_pvalue(d[li == j], items[li == j]) if (li == j).any() else 1.0)
              for j, l in enumerate(world.langs)}
    p_rec = 1.0
    if suite is not None and len(suite):
        bb, cc = world.draw(base, suite.items, rng), world.draw(cand, suite.items, rng)
        p_rec = mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum()))
    return {"pop": p_pop, "lang": p_lang, "rec": p_rec}


def clustered_g3_pvalue(world, rng, base: int, cand: int, n: int) -> float:
    items = world.sample_items(n, rng)
    b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
    return cluster_mean_pvalue(c.astype(float) - b, items)
