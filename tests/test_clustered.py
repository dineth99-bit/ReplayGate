"""Item-clustered tests. Gate units are drawn with replacement from a bank with few runs
per item, so units of one item reuse the same stored outcomes and are dependent. Clustered tests use a
cluster-robust (item) variance; they must be calibrated in an A/A comparison whose arms come from independently
drawn finite pools, where naive unit-level tests are not."""
import numpy as np
import pytest

from replaygate.analysis.clustered import cluster_mean_pvalue
from replaygate.stats import mcnemar_pvalue_worse


def test_singleton_clusters_match_unit_level_z():
    rng = np.random.default_rng(0)
    x = rng.normal(0.1, 1, 4000)
    p = cluster_mean_pvalue(x, np.arange(len(x)))
    from scipy.stats import norm
    z = x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))
    assert abs(p - norm.sf(z)) < 0.005


def test_degenerate_inputs():
    assert cluster_mean_pvalue(np.zeros(10), np.arange(10)) == 1.0
    assert cluster_mean_pvalue(np.array([1.0, 1.0]), np.array([0, 0])) == 1.0     # one cluster: no variance estimate


def test_duplicated_units_do_not_shrink_the_variance():
    rng = np.random.default_rng(1)
    x = rng.normal(0, 1, 300)
    rep = np.repeat(x, 7)
    cl = np.repeat(np.arange(300), 7)
    assert abs(cluster_mean_pvalue(rep, cl) - cluster_mean_pvalue(x, np.arange(300))) < 0.02


def _aa_rates(n_sims=1500, alpha=0.05, seed=2):
    """A/A with two independently drawn finite pools (3 runs per item) and heavily repeated items."""
    rng = np.random.default_rng(seed)
    N, R, n = 300, 3, 2000
    w = 1.0 / np.arange(1, N + 1)
    w /= w.sum()
    naive = clus = 0
    for _ in range(n_sims):
        p = rng.beta(0.6, 2.5, N)
        A, B = rng.random((N, R)) < p[:, None], rng.random((N, R)) < p[:, None]    # two independent collections
        it = rng.choice(N, size=n, p=w)
        a, b = A[it, rng.integers(0, R, n)], B[it, rng.integers(0, R, n)]
        naive += mcnemar_pvalue_worse(int((b & ~a).sum()), int((~b & a).sum())) <= alpha
        clus += cluster_mean_pvalue(b.astype(float) - a, it) <= alpha
    return naive / n_sims, clus / n_sims


def test_independent_pool_aa_naive_inflated_clustered_calibrated():
    naive, clus = _aa_rates()
    assert naive > 0.10           # the problem item clustering addresses
    assert clus < 0.075           # clustered test close to alpha = 0.05
