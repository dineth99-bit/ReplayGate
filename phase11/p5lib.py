"""Package 5: curation vs suite size. Same replicate design as O4 (phase10/r3lib.run_curated):
per replicate one default fixed suite ("full"), one curated suite ("cur") and N_RAND random subsets of the full
suite with the curated suite's size ("rand"; the whole full suite when the curated one is not smaller).
Per suite: G2 (fresh replay, alpha 0.05) and G4's lang+rec and full G4 (floor allocation, alpha_1) with the
recurrence test on that suite. The language and population p-values are drawn ONCE per replicate and shared by
all suites, so the suite is the only thing that differs between the compared policies."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase10"))
import r3lib  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig, _fixed_source  # noqa: E402
from replaygate.analysis.gates import FreshReplay  # noqa: E402
from replaygate.analysis.revision import ablation_levels, component_pvalues, schedule_alpha, subset_decisions  # noqa: E402
from replaygate.analysis.suites import Suite, build_suite, fixed_incidents  # noqa: E402
from replaygate.stats import mcnemar_pvalue_worse  # noqa: E402

N_RAND = 20


def size_matched_subset(suite: Suite, n: int, rng) -> Suite:
    """A uniformly random subset of `suite` with min(n, len(suite)) items (recorded outcomes kept)."""
    if n >= len(suite):
        return Suite(suite.policy, suite.items.copy(), suite.stale.copy())
    pick = np.sort(rng.choice(len(suite), size=n, replace=False))
    return Suite(suite.policy, suite.items[pick], suite.stale[pick])


def coverage(world, s: Suite) -> dict:
    n = {l: int((world.lang_of[s.items] == k).sum()) for k, l in enumerate(world.langs)}
    return {"suite_size": len(s), "langs_present": sum(v > 0 for v in n.values()),
            "nonen_share": (1 - n.get("en", 0) / len(s)) if len(s) else np.nan, **{f"n_{l}": v for l, v in n.items()}}


def run_curation_vs_size(world, group: dict, cfg: AnalysisConfig, rng, cap: int = 10) -> pd.DataFrame:
    a1 = schedule_alpha(cfg.alpha, 1)
    g2 = FreshReplay(cfg.alpha)
    rows = []
    for kind, b, c, mech, rep in r3lib._jobs(world, group, cfg):
        src = _fixed_source(world, group, b)
        full = build_suite("replay_fixed", world, b, fixed_incidents(world, b, src, cfg.n_prod, rng), cfg.suite_size, rng)
        cur = build_suite("replay_fixed", world, b, r3lib.curated_fixed_incidents(world, b, src, cfg.n_prod, rng, cap),
                          cfg.suite_size, rng)
        suites = [("full", 0, full), ("cur", 0, cur)] + [("rand", j, size_matched_subset(full, len(cur), rng))
                                                          for j in range(N_RAND)]
        pv = component_pvalues(world, rng, b, c, None, cfg.rep_n, cfg.min_share)   # language + population, shared
        common = {"mode": world.mode, "group": group["name"], "pair": r3lib._name(world, b, c), "kind": kind,
                  "mechanism": mech, "rep": rep, "d_pop": world.d_pop(c, b)}
        for tag, j, s in suites:
            cov = coverage(world, s)
            res = g2.decide(world, rng, b, c, s, k=1)
            rows.append({**common, "suite": tag, "sub": j, "policy": "-", "gate": f"G2_{tag}", "block": res.block,
                         "cost": res.cost, **cov})
            if len(s):
                bb, cc = world.draw(b, s.items, rng), world.draw(c, s.items, rng)
                p_rec = mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum()))
            else:
                p_rec = 1.0
            dec = subset_decisions({**pv, "rec": p_rec}, a1, len(world.langs))
            for sub in ("lang+rec", "full"):
                d = dec[sub]
                rows.append({**common, "suite": tag, "sub": j, "policy": "-", "gate": f"{sub}_{tag}", "block": d["block"],
                             "cost": 2 * cfg.rep_n + 2 * len(s), "by_lang": d["lang"], "by_rec": d["rec"], **cov})
    return pd.DataFrame(rows)


__all__ = ["run_curation_vs_size", "size_matched_subset", "ablation_levels"]
