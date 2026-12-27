"""A minimal gate: a paired test on a traffic sample, plus a tolerance for noise.

    python -m replaygate benchmark --gate examples/simple_gate.py:SimpleGate --quick
"""
from replaygate.benchmark import Decision, Gate
from replaygate.benchmark.tools import clustered_test


class SimpleGate(Gate):
    name = "simple-gate"

    def __init__(self, n: int = 1000, tolerance: float = 0.01):
        self.n, self.tolerance = n, tolerance

    def decide(self, ctx):
        items = ctx.sample(ctx.pairs_left(default=self.n))       # test items drawn like user traffic
        base, cand = ctx.run_pair(items)                         # two model calls per item; True = wrong answer
        worse = cand.astype(float) - base
        significant = clustered_test(worse, items) <= ctx.alpha  # items can repeat, so cluster by item
        return Decision(significant and worse.mean() > self.tolerance, f"measured change {worse.mean():+.3f}")
