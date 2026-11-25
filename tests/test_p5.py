"""Revision 4, package 5: size-matched random subsets of the default fixed suite."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase11"))
from p5lib import size_matched_subset  # noqa: E402
from replaygate.analysis.suites import Suite  # noqa: E402


def test_subset_size_and_membership():
    s = Suite("replay_fixed", np.arange(100, 160), np.zeros(60, bool))
    rng = np.random.default_rng(0)
    sub = size_matched_subset(s, 20, rng)
    assert len(sub) == 20 and set(sub.items) <= set(s.items) and len(set(sub.items)) == 20


def test_subset_not_smaller_returns_full_suite():
    s = Suite("replay_fixed", np.arange(10), np.zeros(10, bool))
    assert np.array_equal(size_matched_subset(s, 30, np.random.default_rng(0)).items, s.items)


def test_subsets_are_uniform():
    s = Suite("replay_fixed", np.arange(10), np.zeros(10, bool))
    rng = np.random.default_rng(1)
    counts = np.zeros(10)
    for _ in range(4000):
        counts[size_matched_subset(s, 3, rng).items] += 1
    assert np.allclose(counts / 4000, 0.3, atol=0.03)
