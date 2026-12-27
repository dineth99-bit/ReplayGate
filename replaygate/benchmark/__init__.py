"""ReplayGate as a benchmark: compare release gates on stored model outcomes, without model calls.

    from replaygate.benchmark import Gate            # subclass it and implement decide(ctx)
    python -m replaygate benchmark --gate my_gate.py:MyGate
"""
from .api import BudgetExceeded, Decision, Gate, GateContext, Suite, make_gate, register
from . import gates  # noqa: F401  (registers the reference gates)

__all__ = ["BudgetExceeded", "Decision", "Gate", "GateContext", "Suite", "make_gate", "register"]
