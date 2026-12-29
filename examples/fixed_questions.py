"""Run every question of a balanced test set several times, and count only the variation between runs as noise.

Most gates treat the questions of a test set as a random sample of what users ask. This gate treats them as fixed: it asks
whether the new version is worse on these questions. If the budget covers all of them, differences between questions are not
noise, so the test is sharper. It was written to show how much a gate can gain in this benchmark from the fact that its
test questions also define the labels. Part of its lead comes from this: on questions that it never saw, its decision error
with 4,000 calls is 4.3 points higher (experiments/benchmark/unseen_questions.py). It has the lowest error there too.

    python -m replaygate benchmark --gate examples/fixed_questions.py:FixedQuestions
"""
import numpy as np
from scipy.stats import t as student

from replaygate.benchmark import Decision, Gate


class FixedQuestions(Gate):
    """One test per language with equal shares of the calls. Every version answers a question r >= 2 times. If the budget covers
    all questions of a language, only the runs vary, so differences between questions do not count as noise. If it does not, a
    random part of the questions is tested, and the finite-population formula applies. Blocks if a language is worse at the
    corrected level and the measured change exceeds the limit for harm.

    stored: how many different runs of a question the bank can return. Repeated calls return the same stored runs again, so
    they look less variable than new ones; the variance is corrected for this. Use a large number for calls to a real model."""
    name = "fixed questions"

    def __init__(self, stored: int = 2, harm: float = 0.01, harm_language: float = 0.02):
        self.stored, self.harm, self.harm_language = stored, harm, harm_language

    def decide(self, ctx):
        changes, L = [], len(ctx.languages)
        for l in ctx.languages:
            items, share = ctx.items(l), ctx.pairs_left(2000 * L) if ctx.budget is None else ctx.budget // (2 * L)
            n = min(len(items), share // 2)
            r = share // n
            use = ctx.rng.choice(items, size=n, replace=False)
            w = ctx.weight(use) / ctx.weight(use).sum()
            base, cand = (x.reshape(r, n).astype(float) for x in ctx.run_pair(np.tile(use, r)))
            d = cand.mean(axis=0) - base.mean(axis=0)
            # runs are drawn from the stored ones, so the variance within the drawn runs is too small by 1 - 1/stored
            sigma2 = (base.var(axis=0, ddof=1) + cand.var(axis=0, ddof=1)) / (1 - 1 / self.stored)
            noise = sigma2 * (1 / self.stored + (1 - 1 / self.stored) / r)
            left_out = 1 - n / len(items)
            parts = w ** 2 * (noise + left_out * max(0.0, d.var(ddof=1) - noise.mean()))
            var = parts.sum()
            # t test with the degrees of freedom of Welch and Satterthwaite: every question brings 2 (r - 1)
            p = student.sf(w @ d / np.sqrt(var), 2 * (r - 1) * var ** 2 / (parts ** 2).sum()) if var > 0 else 1.0
            changes.append((l, float(w @ d), p <= ctx.alpha / L))
        bad = [l for l, change, clear in changes if clear and change > self.harm_language]
        overall = sum(ctx.traffic[l] * change for l, change, _ in changes)
        return Decision(bool(bad) or (overall > self.harm and any(clear for *_, clear in changes)), ",".join(bad))
