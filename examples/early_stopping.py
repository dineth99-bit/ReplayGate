"""Look at the results while they come in, and stop as soon as the new version is clearly worse.

A test with a fixed sample must not be read before the sample is complete: whoever looks after every batch and stops at the first
p-value below 5% blocks far more than 5% of unchanged models. An anytime-valid test may be read after every batch. This gate
uses the sequential version of the exact McNemar test. Among the questions on which the two versions differ, an unchanged
model is newly wrong with probability 1/2. The evidence is the likelihood ratio against that, averaged over all probabilities
above 1/2 (a mixture e-process). Its expected value never exceeds 1, whenever one stops, if the following holds: given all
earlier outcomes, the next question on which the versions differ is newly wrong with probability at most 1/2. Evidence of
1/alpha is then reached with probability at most alpha (Ville's inequality). An unchanged model meets this condition. A new
version that is no worse on average need not meet it, because the questions are drawn without replacement and the change can
differ between them.

One process per language and one for all languages together are averaged, which again gives a valid process, and the gate blocks when
the average reaches 1/alpha. Every language gets the same number of questions. Each question is used once, because the bank stores
few runs per question and a repeated question would not bring independent evidence; a budget beyond that is not spent.

The gate stops early only to block. To show that no language is two points worse takes thousands of calls, so a rule that stops
early to ship would hardly ever apply. stop=False gives the same tests with a single look at the end (exact McNemar tests, the
error level divided by the number of tests), to measure the price of looking early.

    python -m replaygate benchmark --gate examples/early_stopping.py:EarlyStopping
"""
import numpy as np

from replaygate.benchmark import Decision, Gate
from replaygate.stats import log_mixture_bf_worse, mcnemar_pvalue_worse


class EarlyStopping(Gate):
    name = "early stopping"

    def __init__(self, batch: int = 100, n: int = 2000, stop: bool = True):
        self.batch, self.n, self.stop = batch, n, stop        # batch: calls between two looks; n: paired units without a budget

    def decide(self, ctx):
        names = ctx.languages
        order = [ctx.rng.permutation(ctx.items(l)) for l in names]
        turn = np.concatenate([np.arange(len(o)) for o in order])
        queue = np.concatenate(order)[np.lexsort((ctx.rng.random(len(turn)), turn))][: ctx.pairs_left(self.n)]   # one question per language and turn
        worse, better = np.zeros(len(names), int), np.zeros(len(names), int)
        step = max(1, self.batch // 2) if self.stop else max(1, len(queue))
        for start in range(0, len(queue), step):
            items = queue[start: start + step]
            base, cand = ctx.run_pair(items)
            language = ctx.language_of(items)
            worse += np.bincount(language[cand & ~base], minlength=len(names))
            better += np.bincount(language[base & ~cand], minlength=len(names))
            tests = [*zip(worse, better), (worse.sum(), better.sum())]
            if self.stop and np.mean([np.exp(log_mixture_bf_worse(int(w), int(b))) for w, b in tests]) >= 1 / ctx.alpha:
                return Decision(True, f"clearly worse after {ctx.calls} calls")
        return not self.stop and min(mcnemar_pvalue_worse(int(w), int(b)) for w, b in tests) <= ctx.alpha / len(tests)
