"""Replay raises the alarm, a multilingual sample checks for harm: a gate that was developed with this benchmark.

A replay suite detects change with few calls, but it cannot tell harm from improvement: its tests were chosen among the
items that the deployed version passes. This gate blocks on a replay alarm only if a multilingual sample also measures
harm, that is a rise of more than 1 point overall or 2 points in a language (the benchmark's definition of harm; use your
own). A clear regression in one language blocks without an alarm. The two paths share the error level: if each test keeps
to its own level, the probability to block an unchanged model is at most alpha (union bound).

Calls. The suite may use half of the budget. Calls that it does not need go to the sample, so with a large budget nearly
all calls go there (results/benchmark/check_calls.csv). In the sample, a language gets its share of the traffic but at
least 1/L before the shares are scaled to sum to one (L languages). With five languages and 80% English traffic that is 50%
English and 12.5% for each other language. floor=1 gives every language the same share, floor=0 the traffic share.

The idea came from results on this benchmark, so scores on it are optimistic. results/benchmark/tuning_heldout.csv has
scores on datasets that played no part in choosing the settings.

    python -m replaygate benchmark --gate examples/replay_check.py:ReplayCheck
"""
from replaygate.benchmark import Decision, Gate
from replaygate.benchmark.gates import pick_tests, suite_pvalue
from replaygate.benchmark.tools import clustered_test, stratified_units


class ReplayCheck(Gate):
    name = "replay + check"

    def __init__(self, suite_share: float = 0.5, repeats: int = 3, replay_alpha: float = 0.5, check: bool = True,
                 n: int = 2000, harm: float = 0.01, harm_language: float = 0.02, floor: float | None = None):
        self.suite_share, self.repeats, self.replay_alpha, self.check = suite_share, repeats, replay_alpha, check
        self.n, self.harm, self.harm_language, self.floor = n, harm, harm_language, floor

    def decide(self, ctx):
        pairs = self.suite_share * ctx.pairs_left(default=self.n)
        suite = pick_tests(ctx, ctx.suite("fixed"), pairs)
        alarm = suite_pvalue(ctx, suite, pairs, self.repeats) <= self.replay_alpha * ctx.alpha

        languages = range(len(ctx.languages))
        floor = 1 / len(languages) if self.floor is None else self.floor
        items, language, weight = stratified_units(ctx, ctx.pairs_left(default=self.n), floor=floor)
        base, cand = ctx.run_pair(items)
        change = cand.astype(float) - base                       # 1 = newly wrong, -1 = newly right
        level = (1 - self.replay_alpha) * ctx.alpha / len(languages)
        for j in languages:
            mine = language == j
            if mine.any() and clustered_test(change[mine], items[mine]) <= level:
                return Decision(True, f"regression in {ctx.languages[j]}")
        if not alarm or not self.check:
            return Decision(alarm, "replay alarm" if alarm else "")
        harmful = (weight * change).mean() > self.harm or any(
            change[language == j].mean() > self.harm_language for j in languages if (language == j).any())
        return Decision(harmful, "replay alarm and measured harm" if harmful else "replay alarm without measured harm")
