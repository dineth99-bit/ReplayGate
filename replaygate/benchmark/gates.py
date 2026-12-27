"""The reference gates.

Four families, from common practice to the designs studied in the paper:

  rules        a measured change is compared with a fixed tolerance, with no test
  recorded     the candidate is compared with outcomes recorded when the suite was built
  replay       both versions are rerun on the replay suite
  sampling     both versions are run on other test items: drawn by traffic, by traffic with a language floor, or as a
               fixed test set with the same number of items per language
  hybrid       per-language tests and a recurrence test on the replay suite under one error budget

Without a budget, sampling gates use n = 2,000 paired units and suite gates the whole suite (at most 300 tests). The
balanced test set uses every item at most once, so it cannot spend more than two calls per item of the dataset. With
a budget of B calls, sampling gates use B/2 units, suite gates at most B/2 randomly chosen tests (B if only the
candidate is run), and hybrid gates spend at most `suite_share` of the calls on the suite and the rest on units.

`repeats` reruns every test of the suite several times, as far as the budget allows. The runs of one test are one
cluster, so the test then is the item-clustered one instead of the exact McNemar test. The bank stores two or three
gate runs per item, so more than three repeats cannot bring new outcomes in a replayed decision.
"""
from __future__ import annotations

import numpy as np

from ..analysis.revision import ablation_levels
from .api import Decision, Gate, GateContext, Suite, register
from .tools import clustered_test, mcnemar, stratified_units

N_UNITS, FLOOR = 2000, 0.15


def pick_tests(ctx: GateContext, suite: Suite, limit: float) -> Suite:
    """The suite, or a random subset of `limit` tests if the budget does not pay for all of it."""
    if len(suite) <= limit:
        return suite
    keep = ctx.rng.choice(len(suite), size=int(limit), replace=False)
    return Suite(suite.items[keep], suite.recorded[keep])


def suite_pvalue(ctx: GateContext, suite: Suite, pairs: float, repeats: int = 1) -> float:
    """Rerun both versions on the suite, up to `repeats` times within `pairs` paired runs; one-sided p-value."""
    if not len(suite):
        return 1.0
    r = max(1, int(min(repeats, pairs // len(suite))))
    if r == 1:
        return mcnemar(*ctx.run_pair(suite.items))
    items = np.tile(suite.items, r)
    b, c = ctx.run_pair(items)
    return clustered_test(c.astype(float) - b, items)


@register
class AlwaysShip(Gate):
    """Reference point: never blocks."""
    name, family, uses_alpha = "always-ship", "reference", False

    def decide(self, ctx):
        return False


# ------------------------------------------------------------------------------------------ rules without a test
@register
class AllPass(Gate):
    """'All regression tests must pass': block if any test that passed when it was recorded now fails."""
    name, family, uses_alpha = "all-pass", "rules", False

    def decide(self, ctx):
        s = pick_tests(ctx, ctx.suite("fixed"), ctx.calls_left)
        broken = ctx.run("candidate", s.items) & ~s.recorded
        return Decision(bool(broken.any()), f"{int(broken.sum())} tests broke")


@register
class RecordedDrop(Gate):
    """Block if the candidate's failure rate on the suite is more than `tol` above the recorded rate."""
    name, family, uses_alpha = "recorded-drop", "rules", False

    def __init__(self, tol: float = 0.01, suite: str = "fixed"):
        self.tol, self.suite = tol, suite

    def decide(self, ctx):
        s = pick_tests(ctx, ctx.suite(self.suite), ctx.calls_left)
        return bool(len(s) and ctx.run("candidate", s.items).mean() - s.recorded.mean() > self.tol)


@register
class SampleDrop(Gate):
    """Block if the measured change on a traffic sample is more than `tol`, with no test."""
    name, family, uses_alpha = "sample-drop", "rules", False

    def __init__(self, tol: float = 0.01, n: int = N_UNITS):
        self.tol, self.n = tol, n

    def decide(self, ctx):
        b, c = ctx.run_pair(ctx.sample(ctx.pairs_left(self.n)))
        return bool(c.mean() - b.mean() > self.tol)


@register
class LanguageDrop(Gate):
    """Block if the measured change in any language is more than `tol`, with no test."""
    name, family, uses_alpha = "language-drop", "rules", False

    def __init__(self, tol: float = 0.02, n: int = N_UNITS, floor: float = FLOOR):
        self.tol, self.n, self.floor = tol, n, floor

    def decide(self, ctx):
        items, lang, _ = stratified_units(ctx, ctx.pairs_left(self.n), self.floor)
        b, c = ctx.run_pair(items)
        d = c.astype(float) - b
        bad = [l for j, l in enumerate(ctx.languages) if (lang == j).any() and d[lang == j].mean() > self.tol]
        return Decision(bool(bad), ",".join(bad))


# ------------------------------------------------------------------------------------------ recorded outcomes
@register
class RecordedTest(Gate):
    """McNemar test of the candidate against the outcomes recorded in the suite."""
    name, family = "recorded-test", "recorded"

    def __init__(self, suite: str = "fixed"):
        self.suite = suite

    def decide(self, ctx):
        s = pick_tests(ctx, ctx.suite(self.suite), ctx.calls_left)
        return mcnemar(s.recorded, ctx.run("candidate", s.items)) <= ctx.alpha


# ------------------------------------------------------------------------------------------ replay
@register
class Replay(Gate):
    """Rerun both versions on the replay suite, each test `repeats` times."""
    name, family = "replay", "replay"

    def __init__(self, suite: str = "fixed", repeats: int = 1):
        self.suite, self.repeats = suite, repeats

    def decide(self, ctx):
        pairs = ctx.calls_left / 2
        return suite_pvalue(ctx, pick_tests(ctx, ctx.suite(self.suite), pairs), pairs, self.repeats) <= ctx.alpha


# ------------------------------------------------------------------------------------------ sampling
@register
class Representative(Gate):
    """Test the average change on a traffic-weighted sample."""
    name, family = "representative", "sampling"

    def __init__(self, n: int = N_UNITS):
        self.n = n

    def decide(self, ctx):
        items = ctx.sample(ctx.pairs_left(self.n))
        b, c = ctx.run_pair(items)
        return clustered_test(c.astype(float) - b, items) <= ctx.alpha


@register
class Balanced(Gate):
    """A fixed multilingual test set: the same number of distinct items per language, each run once, and the exact
    McNemar test on all of them (Kuebler et al., ICLR 2026, propose this test for benchmark sets)."""
    name, family = "balanced", "sampling"

    def __init__(self, n: int = N_UNITS):
        self.n = n

    def decide(self, ctx):
        order = [ctx.rng.permutation(ctx.items(l)) for l in ctx.languages]
        turn = np.concatenate([np.arange(len(o)) for o in order])        # one item per language and turn
        first = np.lexsort((ctx.rng.random(len(turn)), turn))[: ctx.pairs_left(self.n)]
        return mcnemar(*ctx.run_pair(np.concatenate(order)[first])) <= ctx.alpha


@register
class PerLanguage(Gate):
    """One test per language on a sample with a language floor. correct=False tests each language at alpha."""
    name, family = "per-language", "sampling"

    def __init__(self, n: int = N_UNITS, floor: float = FLOOR, correct: bool = True):
        self.n, self.floor, self.correct = n, floor, correct

    def decide(self, ctx):
        items, lang, _ = stratified_units(ctx, ctx.pairs_left(self.n), self.floor)
        b, c = ctx.run_pair(items)
        level = ctx.alpha / len(ctx.languages) if self.correct else ctx.alpha
        bad = _worse_languages(ctx, items, lang, c.astype(float) - b, level)
        return Decision(bool(bad), ",".join(bad))


def _worse_languages(ctx, items, lang, d, level) -> list[str]:
    return [l for j, l in enumerate(ctx.languages)
            if (lang == j).any() and clustered_test(d[lang == j], items[lang == j]) <= level]


# ------------------------------------------------------------------------------------------ hybrid
class _Hybrid(Gate):
    """Per-language tests on a floored sample, plus the components in `parts`, under one error budget.

    alpha is split 0.3 / 0.6 / 0.1 between population, language (shared equally) and recurrence tests, renormalised to
    the parts used. The recurrence test runs, and costs calls, only if nothing else blocks."""
    family = "hybrid"
    parts: tuple = ()

    def __init__(self, n: int = N_UNITS, floor: float = FLOOR, suite_share: float = 0.5, suite: str = "fixed",
                 recurrence_alpha: float | None = None, repeats: int = 1):
        self.n, self.floor, self.suite_share, self.suite = n, floor, suite_share, suite
        self.recurrence_alpha, self.repeats = recurrence_alpha, repeats

    def _levels(self, ctx):
        lv = ablation_levels(ctx.alpha, self.parts, len(ctx.languages))
        if self.recurrence_alpha is not None:       # share of alpha for the recurrence test; the rest keeps its ratio
            rest = [p for p in self.parts if p != "rec"]
            other = ablation_levels(ctx.alpha * (1 - self.recurrence_alpha), rest, len(ctx.languages))
            lv = {**other, "rec": ctx.alpha * self.recurrence_alpha}
        return lv

    def decide(self, ctx):
        s, n, for_suite = ctx.suite(self.suite), self.n, float("inf")
        if ctx.budget is not None:
            pairs = ctx.pairs_left(0)
            for_suite = int(self.suite_share * pairs)
            s = pick_tests(ctx, s, for_suite)
            n = pairs - (len(s) * max(1, min(self.repeats, for_suite // len(s))) if len(s) else 0)
        lv = self._levels(ctx)
        if n > 0:
            items, lang, w = stratified_units(ctx, n, self.floor)
            b, c = ctx.run_pair(items)
            d = c.astype(float) - b
            if "pop" in lv and clustered_test(w * d, items) <= lv["pop"]:
                return Decision(True, "population")
            bad = _worse_languages(ctx, items, lang, d, lv["lang"])
            if bad:
                return Decision(True, ",".join(bad))
        if suite_pvalue(ctx, s, for_suite, self.repeats) <= lv["rec"]:
            return Decision(True, "recurrence")
        return False


@register
class LanguageRecurrence(_Hybrid):
    """Per-language tests plus a recurrence test on the replay suite."""
    name, parts = "language+recurrence", ("lang", "rec")


@register
class Stratified(_Hybrid):
    """Population, per-language and recurrence tests (G4 in the paper)."""
    name, parts = "stratified", ("pop", "lang", "rec")
