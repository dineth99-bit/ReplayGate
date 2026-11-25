"""Robustness analyses on top of replaygate.analysis. No change to existing gates:
every gate here is an existing class with other parameters, or G4's component p-values combined as in the A2
ablation. Replicate design = revision.run_matched (A/A replicates spread over the group's configs, 100
replicates per real pair, a fresh fixed suite per replicate, k = 1)."""
from __future__ import annotations

import numpy as np
import pandas as pd

from replaygate.analysis.experiments import AnalysisConfig, _fixed_source, _pairs
from replaygate.analysis.gates import FreshReplay, Representative
from replaygate.analysis.revision import component_pvalues, schedule_alpha, subset_decisions
from replaygate.analysis.suites import Suite, build_suite, fixed_incidents
from replaygate.analysis.world import World, Pools


def _jobs(world, group, cfg):
    base, pairs = _pairs(world, group)
    configs = [base] + [c for _, c, _ in pairs]
    jobs = [("aa", configs[r % len(configs)], configs[r % len(configs)], None, r) for r in range(cfg.n_aa)]
    jobs += [("real", base, cand, mech, r) for _, cand, mech in pairs for r in range(cfg.n_real)]
    return jobs


def _name(world, b, c):
    return f"{world.bank.configs[b]['name']}->{world.bank.configs[c]['name']}"


def _abl_rows(world, b, c, suite, n, floor, a_k, prefix, common, subsets=("lang", "lang+rec", "full")):
    pv = component_pvalues(world, common["_rng"], b, c, suite, n, floor)
    out = []
    dec = subset_decisions(pv, a_k, len(world.langs))
    for s in subsets:
        d = dec[s]
        cost = 2 * n + (2 * len(suite) if s in ("rec", "lang+rec", "full") and suite is not None else 0)
        out.append({**{k: v for k, v in common.items() if k != "_rng"}, "policy": "-", "gate": f"{prefix}_{s}",
                    "block": d["block"], "cost": cost, "by_lang": d["lang"], "by_rec": d["rec"], "by_pop": d["pop"]})
    return out


# ----------------------------------------------------------------------------- O3 matched budgets
def run_budget_matched(world: World, group: dict, cfg: AnalysisConfig, rng, ladder=(300, 500, 1000)) -> pd.DataFrame:
    """Per replicate (one fixed suite each):
      G2_fixed_a05 / G2_fixed_a025   fresh replay on the fixed suite at alpha 0.05 and at alpha_1 = 0.025
      G3_a05_n2050                   G3 with 2,050 paired units (4,100 calls, G4's cost) at alpha 0.05
      G3_a025                        G3 with 2,000 units at alpha_1 = 0.025 (G4's single-decision error budget)
      abl_n{n}_{lang, lang+rec, full}  G4's components at total alpha_1 with n paired units (floor allocation)
    """
    a1 = schedule_alpha(cfg.alpha, 1)
    g2a, g2b = FreshReplay(cfg.alpha), FreshReplay(a1)
    g3a, g3b = Representative(cfg.alpha, 2050), Representative(a1, cfg.rep_n)
    rows = []
    for kind, b, c, mech, rep in _jobs(world, group, cfg):
        fixed = build_suite("replay_fixed", world, b, fixed_incidents(world, b, _fixed_source(world, group, b), cfg.n_prod, rng),
                            cfg.suite_size, rng)
        common = {"mode": world.mode, "group": group["name"], "pair": _name(world, b, c), "kind": kind, "mechanism": mech,
                  "rep": rep, "d_pop": world.d_pop(c, b), "suite_size": len(fixed), "_rng": rng}
        base_common = {k: v for k, v in common.items() if k != "_rng"}
        for g, name, pol in ((g2a, "G2_fixed_a05", "replay_fixed"), (g2b, "G2_fixed_a025", "replay_fixed"),
                             (g3a, "G3_a05_n2050", "-"), (g3b, "G3_a025", "-")):
            res = g.decide(world, rng, b, c, fixed, k=1)
            rows.append({**base_common, "policy": pol, "gate": name, "block": res.block, "cost": res.cost})
        for n in ladder:
            rows += _abl_rows(world, b, c, fixed, n, cfg.min_share, a1, f"abl_n{n}", common)
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- O4 curated incidents
def curated_fixed_incidents(world: World, base: int, source: int, n_prod: int, rng, cap: int = 10) -> np.ndarray:
    """A curated version of fixed_incidents, closer to the practitioner workflow:
    (i) reproduced: a failed production query enters only if the item also fails a second, different
        select-pool run of the source release (flaky one-off failures are dropped);
    (ii) deduplicated by case: one rendering per underlying case (the first that occurred);
    (iii) representative: at most `cap` incidents per diagnosed category (task x reasoning structure x
        language), chosen at random, so frequent categories do not crowd out rare ones;
    then fix-then-add as in fixed_incidents (the current release passes a verification run)."""
    sel = world.pools.select
    items = world.sample_items(n_prod, rng)
    r1 = rng.integers(0, len(sel), size=n_prod)
    fail1 = world.f[source, items, sel[r1]].astype(bool)
    if len(sel) > 1:
        r2 = (r1 + rng.integers(1, len(sel), size=n_prod)) % len(sel)
        fail2 = world.f[source, items, sel[r2]].astype(bool)
    else:
        fail2 = fail1
    keep = fail1 & fail2
    cand = items[keep]
    _, first = np.unique(cand, return_index=True)
    cand = cand[np.sort(first)]
    _, first = np.unique(world.case_of[cand], return_index=True)
    cand = cand[np.sort(first)]
    cats = pd.Series(cand).groupby([world.task_of[cand], pd.Series(world.inv_of[cand]).astype(str).to_numpy(), world.lang_of[cand]])
    chosen = []
    for _, g in cats:
        v = g.to_numpy()
        chosen.extend(rng.choice(v, size=min(cap, len(v)), replace=False).tolist())
    chosen = np.array(sorted(chosen), dtype=np.int64)
    if len(chosen) == 0:
        return chosen
    return chosen[~world.draw(base, chosen, rng, "select")]


def run_curated(world: World, group: dict, cfg: AnalysisConfig, rng, cap: int = 10) -> pd.DataFrame:
    """Same replicate design; per replicate a standard fixed suite and a curated fixed suite.
    G2 on each suite (alpha 0.05) and G4's components (full G4 and lang+rec, floor allocation, alpha_1) with
    the recurrence test on each suite. The language and population tests draw the same units for both
    suite versions (one component_pvalues call each, independent draws), so differences come from the suite."""
    a1 = schedule_alpha(cfg.alpha, 1)
    g2 = FreshReplay(cfg.alpha)
    rows = []
    for kind, b, c, mech, rep in _jobs(world, group, cfg):
        src = _fixed_source(world, group, b)
        std = build_suite("replay_fixed", world, b, fixed_incidents(world, b, src, cfg.n_prod, rng), cfg.suite_size, rng)
        cur_inc = curated_fixed_incidents(world, b, src, cfg.n_prod, rng, cap)
        cur = build_suite("replay_fixed", world, b, cur_inc, cfg.suite_size, rng)
        base = {"mode": world.mode, "group": group["name"], "pair": _name(world, b, c), "kind": kind, "mechanism": mech,
                "rep": rep, "d_pop": world.d_pop(c, b)}
        for tag, s in (("std", std), ("cur", cur)):
            res = g2.decide(world, rng, b, c, s, k=1)
            n_lang = {l: int((world.lang_of[s.items] == k).sum()) for k, l in enumerate(world.langs)}
            rows.append({**base, "policy": f"fixed_{tag}", "gate": "G2_fresh_replay", "block": res.block, "cost": res.cost,
                         "suite_size": len(s), **{f"n_{l}": v for l, v in n_lang.items()}})
            rows += [{**r, "suite_size": len(s)} for r in
                     _abl_rows(world, b, c, s, cfg.rep_n, cfg.min_share, a1, f"abl_{tag}", {**base, "_rng": rng},
                               subsets=("lang+rec", "full"))]
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- O5 item split / E1 fresh pools
def split_mask(world: World, seed: int = 2027) -> np.ndarray:
    """True for items in half A: cases are assigned at random to two halves (all renderings of a case stay together)."""
    cases = np.unique(world.case_of)
    a = set(np.random.default_rng(seed).permutation(cases)[: len(cases) // 2])
    return np.array([c in a for c in world.case_of])


def with_gate_runs(world: World, gate_runs) -> World:
    """The same world (items, traffic, select and truth pools) with the gate pool replaced by `gate_runs`."""
    gate_runs = np.asarray(gate_runs)
    assert not set(gate_runs) & set(world.pools.select) and not set(gate_runs) & set(world.pools.truth)
    world.pools = Pools(world.pools.select, gate_runs, world.pools.truth, world.pools.deterministic)
    world._p_cache = {}
    return world
