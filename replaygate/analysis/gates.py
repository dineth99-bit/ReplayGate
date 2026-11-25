"""Release gates. All tests are one-sided: H0 "candidate not worse" vs H1 "worse".

G0  raw_stale       suite fail rate rose by > tol vs the outcomes recorded at suite creation
G1  stale_mcnemar   McNemar against the recorded (stale) outcomes          -> stale-baseline bias
G2  fresh_replay    McNemar with baseline AND candidate rerun on the suite -> valid, but answers
                    "did previously-failed items get worse?" (conditional estimand)
G3  representative  McNemar on a fresh traffic-weighted random sample      -> population estimand
G3L per_language    one McNemar per language at alpha each, block if any   -> multiplicity ignored
G4  stratified      language-stratified hybrid: one stream of paired units allocated across
                    languages (traffic share with a per-language floor); importance weights give
                    an unbiased population estimate; the population, each language, and
                    recurrence on the replay suite are tested with alpha split across them and
                    spent across releases (alpha / (k(k+1))). Exact fixed-sample tests by default;
                    an anytime-valid betting variant is included for early stopping.
Cost = model calls a gate would make (two per paired unit).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from scipy.stats import norm

from ..stats import BettingEProcess, alpha_spend, mcnemar_pvalue_worse
from .suites import Suite
from .world import World


@dataclass
class GateResult:
    block: bool
    est: float
    cost: int
    extras: dict = field(default_factory=dict)


def _mcnemar(base: np.ndarray, cand: np.ndarray, alpha: float):
    n10, n01 = int((cand & ~base).sum()), int((~cand & base).sum())
    p = mcnemar_pvalue_worse(n10, n01)
    return p <= alpha, p


class Gate:
    name = "gate"
    uses_suite = True

    def decide(self, world: World, rng, base: int, cand: int, suite: Suite | None, k: int = 1) -> GateResult:
        raise NotImplementedError


class RawStale(Gate):
    name = "G0_raw_stale"

    def __init__(self, tol: float = 0.01):
        self.tol = tol

    def decide(self, world, rng, base, cand, suite, k=1):
        c = world.draw(cand, suite.items, rng)
        d = float(c.mean() - suite.stale.mean())
        return GateResult(d > self.tol, d, len(suite), {"cand_rate": float(c.mean()), "base_rate": float(suite.stale.mean())})


class StaleMcNemar(Gate):
    name = "G1_stale_mcnemar"

    def __init__(self, alpha: float = 0.05):
        self.alpha = alpha

    def decide(self, world, rng, base, cand, suite, k=1):
        c = world.draw(cand, suite.items, rng)
        block, p = _mcnemar(suite.stale, c, self.alpha)
        return GateResult(block, float(c.mean() - suite.stale.mean()), len(suite),
                          {"p": p, "cand_rate": float(c.mean()), "base_rate": float(suite.stale.mean())})


class FreshReplay(Gate):
    name = "G2_fresh_replay"

    def __init__(self, alpha: float = 0.05):
        self.alpha = alpha

    def decide(self, world, rng, base, cand, suite, k=1):
        b, c = world.draw(base, suite.items, rng), world.draw(cand, suite.items, rng)
        block, p = _mcnemar(b, c, self.alpha)
        return GateResult(block, float(c.mean() - b.mean()), 2 * len(suite),
                          {"p": p, "cand_rate": float(c.mean()), "base_rate": float(b.mean())})


class Representative(Gate):
    name = "G3_representative"
    uses_suite = False

    def __init__(self, alpha: float = 0.05, n: int = 1000):
        self.alpha, self.n = alpha, n

    def decide(self, world, rng, base, cand, suite=None, k=1):
        items = world.sample_items(self.n, rng)
        b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
        block, p = _mcnemar(b, c, self.alpha)
        return GateResult(block, float(c.mean() - b.mean()), 2 * self.n, {"p": p})


def allocation(world: World, min_share: float) -> dict[str, float]:
    q = {l: max(world.traffic[l], min_share) for l in world.langs}
    s = sum(q.values())
    return {l: v / s for l, v in q.items()}


class PerLanguageNaive(Gate):
    name = "G3L_per_language"
    uses_suite = False

    def __init__(self, alpha: float = 0.05, n: int = 1000, min_share: float = 0.1):
        self.alpha, self.n, self.min_share = alpha, n, min_share

    def decide(self, world, rng, base, cand, suite=None, k=1):
        q = allocation(world, self.min_share)
        blocked, ests = [], {}
        for l in world.langs:
            n_l = max(20, int(round(self.n * q[l])))
            items = world.sample_items(n_l, rng, l)
            b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
            blk, _ = _mcnemar(b, c, self.alpha)
            ests[l] = float(c.mean() - b.mean())
            if blk:
                blocked.append(l)
        est = sum(world.traffic[l] * ests[l] for l in world.langs)
        return GateResult(bool(blocked), est, 2 * self.n, {"languages": ",".join(blocked), "lang_est": ests})


class Stratified(Gate):
    """Language-stratified hybrid gate.

    One stream of n paired units is allocated across languages (traffic share with a floor of
    min_share per language). alpha_k (spent across releases unless spending=False) is split:
        over_share                      population test (importance-weighted estimate)
        (1 - over_share - rec_share)/L  each language
        rec_share                       recurrence on the replay suite (fresh paired McNemar)
    test="fixed":   exact McNemar per language and for recurrence; one-sided z-test on the
                    importance-weighted population mean. Most power for a fixed budget.
    test="betting": anytime-valid betting e-processes for all tests; can stop early, costs power.
    Union bound over the split and over releases: P(any false block in the sequence) <= alpha.
    """
    uses_suite = True

    def __init__(self, alpha: float = 0.05, spending: bool = True, n: int = 2000, min_share: float = 0.1,
                 rec_share: float = 0.2, over_share: float = 0.4, test: str = "fixed", batch: int = 100,
                 rec_n: int | None = None, name: str | None = None):
        self.alpha, self.spending, self.n, self.min_share = alpha, spending, n, min_share
        self.rec_share, self.over_share, self.test, self.batch, self.rec_n = rec_share, over_share, test, batch, rec_n
        default = "G4_stratified" + ("" if test == "fixed" else "_anytime") + ("" if spending else "_fixed_alpha")
        self.name = name or default

    def _levels(self, world, suite, k):
        a_k = alpha_spend(self.alpha, k) if self.spending else self.alpha
        rec_share = self.rec_share if (suite is not None and len(suite)) else 0.0
        return (a_k, a_k * self.over_share, a_k * (1 - self.over_share - rec_share) / len(world.langs),
                a_k * rec_share)

    def _draw_units(self, world, rng, base, cand, n, qa):
        langs = world.langs
        li = rng.choice(len(langs), size=n, p=qa)
        items = np.empty(n, dtype=np.int64)
        for j, l in enumerate(langs):
            m = li == j
            if m.any():
                items[m] = world.sample_items(int(m.sum()), rng, l)
        b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
        return li, b, c

    def decide(self, world, rng, base, cand, suite=None, k=1):
        a_k, a_over, a_lang, a_rec = self._levels(world, suite, k)
        q = allocation(world, self.min_share)
        langs = world.langs
        qa = np.array([q[l] for l in langs])
        wt = np.array([world.traffic[l] / q[l] for l in langs])  # importance weights pi_l / q_l
        if self.test == "fixed":
            li, b, c = self._draw_units(world, rng, base, cand, self.n, qa)
            d = c.astype(float) - b.astype(float)
            x = wt[li] * d
            reason = ""
            se = x.std(ddof=1) / np.sqrt(len(x)) if len(x) > 1 else np.inf
            if se > 0 and norm.sf(x.mean() / se) <= a_over:
                reason = "population"
            lang_est = {}
            for j, l in enumerate(langs):
                m = li == j
                lang_est[l] = float(d[m].mean()) if m.any() else float("nan")
                if m.any() and not reason and _mcnemar(b[m], c[m], a_lang)[0]:
                    reason = f"language:{l}"
            units, cost, est = self.n, 2 * self.n, float(x.mean())
        else:
            reason, units, xsum, lang_est = self._betting(world, rng, base, cand, qa, wt, a_over, a_lang)
            cost, est = 2 * units, xsum / max(units, 1)
        if not reason and a_rec > 0:
            items = suite.items
            if self.rec_n and self.rec_n < len(items):
                items = rng.choice(items, size=self.rec_n, replace=False)
            b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
            cost += 2 * len(items)
            if self.test == "fixed":
                if _mcnemar(b, c, a_rec)[0]:
                    reason = "recurrence"
            elif BettingEProcess().update(c.astype(float) - b.astype(float)) >= np.log(1 / a_rec):
                reason = "recurrence"
        return GateResult(bool(reason), est, cost, {"reason": reason, "alpha_k": a_k, "lang_est": lang_est})

    def _betting(self, world, rng, base, cand, qa, wt, a_over, a_lang):
        langs = world.langs
        c_max = wt.max()
        over, per = BettingEProcess(), {l: BettingEProcess() for l in langs}
        thr_over, thr_lang = np.log(1 / a_over), np.log(1 / a_lang)
        units, xsum, reason = 0, 0.0, ""
        lsum = {l: [0.0, 0] for l in langs}
        while units < self.n and not reason:
            nb = min(self.batch, self.n - units)
            li, b, c = self._draw_units(world, rng, base, cand, nb, qa)
            d = c.astype(float) - b.astype(float)
            x = wt[li] * d
            xsum += float(x.sum())
            units += nb
            if over.update(x / c_max) >= thr_over:
                reason = "population"
            for j, l in enumerate(langs):
                m = li == j
                if m.any():
                    lsum[l][0] += float(d[m].sum())
                    lsum[l][1] += int(m.sum())
                    if per[l].update(d[m]) >= thr_lang and not reason:
                        reason = f"language:{l}"
        return reason, units, xsum, {l: (s / n if n else float("nan")) for l, (s, n) in lsum.items()}


def suite_gates(alpha: float) -> list[Gate]:
    return [RawStale(), StaleMcNemar(alpha), FreshReplay(alpha)]


def global_gates(alpha: float, n: int, min_share: float, rec_share: float, over_share: float) -> list[Gate]:
    return [Representative(alpha, n), PerLanguageNaive(alpha, n, min_share),
            Stratified(alpha, True, n, min_share, rec_share, over_share, test="fixed"),
            Stratified(alpha, False, n, min_share, rec_share, over_share, test="fixed"),
            Stratified(alpha, True, n, min_share, rec_share, over_share, test="betting")]
