"""How far do the leads on the prompt track depend on single labels? Chosen after the outcomes were known, not part of the protocol.

Most labels of this track are uncertain (labels.csv). The decisions of the gates stay as they are here, and only labels change.

  label_changes.csv  part "worst case": the lead of one gate over another when up to three uncertain labels are wrong, for the choice
                     of labels that hurts the lead most (all choices are tried), with the number of choices that turn the lead around
                     part "redrawn": all labels are drawn anew from the failure rates of all stored runs, with as many runs as the
                     reference has (mean and 95% range of 1,000 draws, and the share of the draws in which the lead is positive)

The lead is the decision error of the second gate minus that of the first, so a positive lead speaks for the first gate.
Reads results/prompt_changes/labels.csv and decisions.csv, so score.py runs first. Usage: python experiments/prompt_changes/label_changes.py"""
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer
from replaygate.benchmark.world import load_world, release_table, releases, tag, traffic_mix
from score import FILES, OUT

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "benchmark"))
from noise_floor import DRAWS, harmful  # noqa: E402

BUDGET, MOST = 4000, 3
PAIRS = [("replay + check", "stratified"), ("fixed questions", "stratified"), ("replay + check", "replay x3")]


def lead(d: np.ndarray, h: np.ndarray) -> np.ndarray:
    """d: block rate of the first gate minus that of the second, per transition; h: label sets, one per row (true: harmful).
    A block of a harmful transition is right and one of a harmless transition is wrong."""
    return ((h @ d) / h.sum(axis=1) - (~h @ d) / (~h).sum(axis=1)) / 2


def drawn_labels() -> np.ndarray:
    """Label sets of the whole track, one per row, in the order of release_table."""
    out = []
    for file in FILES:
        w = load_world(file)
        p, m, rng = w.f.mean(axis=2), len(w.pools.truth), np.random.default_rng([tag("label changes"), tag(file.rsplit("/", 1)[1])])
        out.append(np.stack([harmful(w, rng.binomial(m, p) / m, releases(w, "release")) for _ in range(DRAWS)]))
    return np.concatenate(out, axis=1)


if __name__ == "__main__":
    C, D = pd.read_csv(OUT / "labels.csv"), pd.read_csv(OUT / "decisions.csv")
    wide = C.pivot(index=["dataset", "pair"], columns="quantity", values="class").rename(columns=lambda q: "c_" + q[2:]).reset_index()
    sc = Scorer(release_table(FILES, traffic_mix(0.80)).merge(wide, on=["dataset", "pair"]), n_boot=0)
    h, D = sc.m["harmful"], D[(D["kind"] == "release") & (D["budget"] == BUDGET)]
    uncertain, redrawn, rows = np.flatnonzero(~(sc.m["harmful_certified"] | sc.m["harmless_certified"])), drawn_labels(), []
    for first, second in PAIRS:
        d = sc.align(D[D["gate"] == first]) - sc.align(D[D["gate"] == second])
        base = {"first": first, "second": second, "budget": BUDGET, "transitions": len(h), "uncertain": len(uncertain), "lead": float(lead(d, h[None])[0])}
        for k in range(1, MOST + 1):
            picks = np.array(list(combinations(uncertain, k)))
            flipped = np.repeat(h[None], len(picks), axis=0)
            flipped[np.arange(len(picks))[:, None], picks] ^= True
            x = lead(d, flipped)
            rows.append({"part": "worst case", **base, "changed": k, "sets": len(picks), "value": x.min(), "not_positive": int((x <= 0).sum())})
        x = lead(d, redrawn)
        rows.append({"part": "redrawn", **base, "changed": float((redrawn != h).sum(axis=1).mean()), "sets": len(x), "value": x.mean(),
                     "lo": np.quantile(x, 0.025), "hi": np.quantile(x, 0.975), "not_positive": int((x <= 0).sum())})
    T = pd.DataFrame(rows)
    T.to_csv(OUT / "label_changes.csv", index=False, float_format="%.6g")
    print(T.round(4).to_string(index=False))
