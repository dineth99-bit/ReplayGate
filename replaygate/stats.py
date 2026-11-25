"""Statistical building blocks.

Conventions: D = fail(candidate) - fail(baseline) per item, in {-1, 0, 1}.
All tests are one-sided: H0 "candidate is not worse" vs H1 "candidate is worse".
"""
from __future__ import annotations

import numpy as np
from scipy.special import betainc, betaln
from scipy.stats import binom


def alpha_spend(alpha: float, k: int) -> float:
    """Per-release level for release k = 1, 2, ...; sums to alpha over an infinite sequence.

    Union bound => P(any false block over the whole release sequence) <= alpha.
    Online FDR methods (e.g. e-LOND) are a more powerful alternative if you want FDR, not FWER.
    """
    return alpha / (k * (k + 1))


def mcnemar_pvalue_worse(n10: int, n01: int) -> float:
    """Exact one-sided McNemar. n10 = candidate fails & baseline passes, n01 = the reverse."""
    n = n10 + n01
    if n == 0:
        return 1.0
    return float(binom.sf(n10 - 1, n, 0.5))


def log_mixture_bf_worse(n10: int, n01: int) -> float:
    """log e-value for H0: P(discordant pair is a regression) <= 1/2.

    Mixture likelihood ratio with p ~ Uniform[1/2, 1] against p = 1/2. Restricting the
    prior to p >= 1/2 makes it a supermartingale under the whole composite null, so
    rejecting when it exceeds 1/alpha is valid at any stopping time (Ville's inequality).
    """
    n = n10 + n01
    a, b = n10 + 1, n01 + 1
    tail = max(float(betainc(b, a, 0.5)), 1e-300)  # = 1 - I_{1/2}(a, b)
    return (n + 1) * np.log(2.0) + float(betaln(a, b)) + np.log(tail)


def bootstrap_lower_quantile(d: np.ndarray, alpha: float, n_boot: int, rng: np.random.Generator) -> float:
    """alpha-quantile of the paired-bootstrap distribution of mean(D).

    D only takes values -1, 0, 1, so resampling reduces to a multinomial on the three
    counts: exact equivalent of the item-level bootstrap at O(n_boot) cost.
    """
    n = len(d)
    if n == 0:
        return 0.0
    counts = np.array([(d == -1).sum(), (d == 0).sum(), (d == 1).sum()], dtype=float)
    draws = rng.multinomial(n, counts / n, size=n_boot)
    return float(np.quantile((draws[:, 2] - draws[:, 0]) / n, alpha))


class BettingEProcess:
    """Test-by-betting e-process for H0: E[Y] <= 0, Y i.i.d. in [-1, 1].

    Capital K_t = prod (1 + lambda_t Y_t) with lambda_t in [0, lam_max] chosen from past
    data only (aGRAPA plug-in, Waudby-Smith & Ramdas). Under H0 each factor has mean <= 1,
    so K is a nonnegative supermartingale and P(sup_t K_t >= 1/alpha) <= alpha.
    lambda is held fixed within a batch, which keeps it predictable.
    """

    def __init__(self, lam_max: float = 0.5, prior_var: float = 0.25, prior_n: float = 1.0):
        self.lam_max, self.prior_var, self.prior_n = lam_max, prior_var, prior_n
        self.log_k = 0.0
        self.n = 0
        self._sum = 0.0
        self._sumsq = 0.0

    def _lambda(self) -> float:
        n = self.n + self.prior_n
        m = self._sum / n
        v = max((self._sumsq + self.prior_var * self.prior_n) / n - m * m, 1e-6)
        return float(np.clip(m / (v + m * m), 0.0, self.lam_max))

    def update(self, y: np.ndarray) -> float:
        """Add a batch; return the highest log-capital reached inside it."""
        y = np.asarray(y, dtype=float)
        if len(y) == 0:
            return self.log_k
        path = self.log_k + np.cumsum(np.log1p(self._lambda() * y))
        peak = float(path.max())
        self.log_k = float(path[-1])
        self.n += len(y)
        self._sum += float(y.sum())
        self._sumsq += float((y * y).sum())
        return peak


def predicted_replay_fail_rate(fail_counts: np.ndarray, k: int) -> float:
    """Regression-to-the-mean prediction from k repeated baseline runs per item.

    An item lands in a failure-replay suite with probability proportional to its failure
    probability p, so an independent rerun of the SAME system fails E[p^2] / E[p] of the
    suite, not 100%. Uses the unbiased estimate c(c-1)/(k(k-1)) for p^2.
    """
    if k < 2:
        raise ValueError("need k >= 2 runs per item")
    c = np.asarray(fail_counts, dtype=float)
    den = (c / k).sum()
    return float((c * (c - 1) / (k * (k - 1))).sum() / den) if den > 0 else float("nan")


def wilson_interval(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson score interval for a binomial rate (used for Type-I and miss rates)."""
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    den = 1 + z * z / n
    center = (p + z * z / (2 * n)) / den
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return (float(max(0.0, center - half)), float(min(1.0, center + half)))


def cluster_bootstrap_mean(values_by_cluster: list[np.ndarray], n_boot: int = 2000,
                           rng: np.random.Generator | None = None) -> tuple[float, float, float]:
    """Mean of per-cluster means with a percentile CI from resampling clusters.

    Clusters are release pairs: replicates within one pair are not independent evidence
    about other releases, so uncertainty across releases must come from resampling pairs.
    """
    rng = rng or np.random.default_rng(0)
    means = np.array([np.mean(v) for v in values_by_cluster if len(v)])
    if len(means) == 0:
        return (float("nan"), float("nan"), float("nan"))
    if len(means) == 1:
        return (float(means[0]), float("nan"), float("nan"))
    boots = rng.choice(means, size=(n_boot, len(means)), replace=True).mean(axis=1)
    return (float(means.mean()), float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975)))
