"""Offline experiments on the outcome bank (no model calls).

main           A/A replicates (Type-I) and real release pairs (power, estimand disagreement,
               language-blind misses) for every gate x suite policy, including replay_fixed
sequences      release sequences with growing replay suites: false blocks accumulate
language       language transfer matrix: suites from language-ls incidents, native vs
               cross-rendered into lt, against regressions in lt
mechanism      change-type transfer matrix: incidents from a mechanism-X release, gating
               mechanism-Y releases
skew           English traffic share sweep: language-blind miss rate as incidents get more English
suite_size     replay suite size sweep: more items, more confident, same conditional estimand
budget         cost of language coverage: G4 miss rate vs total budget and per-language floor
rtm            regression-to-the-mean prediction vs observed stale A/A replay fail rate

Replicates within one release pair resample the bank: they measure gate noise on that pair.
Evidence ACROSS releases comes only from the number of distinct pairs, which every summary reports.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from ..models.configs import mechanism_of
from .gates import FreshReplay, Representative, Stratified, global_gates, suite_gates
from .suites import POLICIES, TRANSFER_POLICIES, build_suite, cross_rendered_into, fixed_incidents, incidents
from .world import DEFAULT_TRAFFIC, World


@dataclass
class AnalysisConfig:
    alpha: float = 0.05
    eps: float = 0.01          # population regression worth blocking (1 point of failure rate)
    eps_lang: float = 0.02     # per-language regression worth catching (2 points)
    suite_size: int = 300
    n_prod: int = 4000         # production queries per incident window
    family_size: int = 5
    rep_n: int = 2000          # paired units for G3 / G3L / G4
    min_share: float = 0.15    # per-language floor of the G4 sampling allocation
    rec_share: float = 0.1     # share of alpha for recurrence on the replay suite
    over_share: float = 0.3    # share of alpha for the population test (rest: split over languages)
    n_aa: int = 500            # A/A replicates per group (spread over its configs)
    n_real: int = 100          # replicates per real release pair
    seq_n: int = 200
    seq_len: int = 20
    seq_p_aa: float = 0.3
    seq_new: int = 40
    lt_reps: int = 60
    mt_reps: int = 60
    skew_grid: tuple = (0.5, 0.7, 0.9, 0.97)
    skew_reps: int = 60
    size_grid: tuple = (50, 100, 200, 400, 800, 1600)
    size_reps: int = 60
    budget_grid: tuple = (1000, 2000, 4000, 8000)
    floor_grid: tuple = (0.05, 0.15, 0.25)
    budget_reps: int = 40
    traffic: dict = field(default_factory=lambda: dict(DEFAULT_TRAFFIC))
    policies: tuple = tuple(POLICIES)  # suite policies to evaluate (replay/replay_fixed are always built)
    pool_fractions: tuple = (0.25, 0.5, 0.25)  # share of runs in the select / gate / truth pools
    transfer_suite: str = "replay"  # G2's suite in `language` and `skew`: replay | replay_fixed | cross_rendered_fixed (skew only)
    seed: int = 0

    def quick(self) -> "AnalysisConfig":
        self.n_aa, self.n_real, self.seq_n, self.seq_len = 60, 15, 20, 8
        self.lt_reps = self.mt_reps = self.skew_reps = self.size_reps = self.budget_reps = 8
        self.rep_n = 1000
        return self


def _pairs(world: World, group: dict):
    bank = world.bank
    base = bank.cidx(group["baseline"])
    out = []
    for n in group["candidates"]:
        out.append((base, bank.cidx(n), mechanism_of(group, bank.configs[bank.cidx(n)])))
    return base, out


def predecessor(world: World, group: dict) -> int:
    """The 'earlier release' whose failures the baseline fixed (source of replay_fixed incidents).
    Group key "predecessor" if given; else the model_size candidate; else the worst candidate."""
    bank = world.bank
    if group.get("predecessor"):
        return bank.cidx(group["predecessor"])
    base, pairs = _pairs(world, group)
    for _, c, m in pairs:
        if m == "model_size":
            return c
    return max(pairs, key=lambda t: world.d_pop(t[1], base))[1]


def _fixed_source(world, group, b):
    pred = predecessor(world, group)
    return pred if pred != b else world.bank.cidx(group["baseline"])


def truth_table(world: World, group: dict) -> pd.DataFrame:
    base, pairs = _pairs(world, group)
    rows = []
    for _, cand, mech in pairs:
        row = {"pair": f"{world.bank.configs[base]['name']}->{world.bank.configs[cand]['name']}",
               "mechanism": mech, "d_pop": world.d_pop(cand, base)}
        row.update({f"d_{l}": v for l, v in world.d_lang(cand, base).items()})
        rows.append(row)
    return pd.DataFrame(rows)


def _row(world, mode, group, base, cand, kind, mech, rep, policy, gate, res, d_pop, d_suite):
    return {"mode": mode, "group": group["name"],
            "pair": f"{world.bank.configs[base]['name']}->{world.bank.configs[cand]['name']}",
            "kind": kind, "mechanism": mech, "rep": rep, "policy": policy, "gate": gate.name,
            "block": res.block, "est": res.est, "cost": res.cost,
            "cand_rate": res.extras.get("cand_rate", np.nan), "base_rate": res.extras.get("base_rate", np.nan),
            "reason": res.extras.get("reason", res.extras.get("languages", "")),
            "d_pop": d_pop, "d_suite": d_suite}


def run_main(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    base, pairs = _pairs(world, group)
    sg = suite_gates(cfg.alpha)
    gg = global_gates(cfg.alpha, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share)
    configs = [base] + [c for _, c, _ in pairs]
    jobs = [("aa", configs[r % len(configs)], configs[r % len(configs)], None, r) for r in range(cfg.n_aa)]
    jobs += [("real", base, cand, mech, r) for _, cand, mech in pairs for r in range(cfg.n_real)]
    rows = []
    for kind, b, c, mech, rep in jobs:
        d_pop = world.d_pop(c, b)
        inc = incidents(world, b, cfg.n_prod, rng)
        inc_fixed = fixed_incidents(world, b, _fixed_source(world, group, b), cfg.n_prod, rng)
        needed = list(dict.fromkeys(["replay", "replay_fixed", *cfg.policies]))
        suites = {p: build_suite(p, world, b, inc_fixed if p == "replay_fixed" else inc, cfg.suite_size, rng,
                                 cfg.family_size) for p in needed}
        for p in cfg.policies:
            s = suites[p]
            d_suite = world.d_items(c, b, s.items)
            for g in sg:
                rows.append(_row(world, world.mode, group, b, c, kind, mech, rep, p, g,
                                 g.decide(world, rng, b, c, s), d_pop, d_suite))
        for g in gg:
            rows.append(_row(world, world.mode, group, b, c, kind, mech, rep, "-", g,   # G4 recurrence: fixed tests
                             g.decide(world, rng, b, c, suites["replay_fixed"], k=1), d_pop, np.nan))
    return pd.DataFrame(rows)


def run_sequences(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    """Shipping follows ground truth so every gate sees the same sequence; decisions are scored.

    Two growing suites: `replay` adds each window's incidents as they occurred; `replay_fixed`
    holds incidents as pending until a later shipped release passes a verification run on them
    (fix-then-add). G4's recurrence test uses the fixed suite.
    """
    base0, pairs = _pairs(world, group)
    configs = [base0] + [c for _, c, _ in pairs]
    g2 = FreshReplay(cfg.alpha)
    gg = global_gates(cfg.alpha, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share)
    rows = []
    for s_i in range(cfg.seq_n):
        base = base0
        replay = build_suite("replay", world, base, incidents(world, base, cfg.n_prod, rng), cfg.suite_size, rng)
        fixed = build_suite("replay_fixed", world, base,
                            fixed_incidents(world, base, _fixed_source(world, group, base), cfg.n_prod, rng),
                            cfg.suite_size, rng)
        pending = np.empty(0, dtype=np.int64)
        for k in range(1, cfg.seq_len + 1):
            aa = rng.random() < cfg.seq_p_aa
            cand = base if aa else int(rng.choice([c for c in configs if c != base]))
            d_pop, d_lang = world.d_pop(cand, base), world.d_lang(cand, base)
            jobs = [(g2, replay, "replay"), (g2, fixed, "replay_fixed")] + [(g, fixed, "-") for g in gg]
            for g, suite, pol in jobs:
                res = g.decide(world, rng, base, cand, suite, k=k)
                rows.append({"mode": world.mode, "group": group["name"], "seq": s_i, "k": k,
                             "kind": "aa" if aa else "real", "gate": g.name, "policy": pol, "block": res.block,
                             "d_pop": d_pop, "max_d_lang": max(d_lang.values()), "cost": res.cost,
                             "suite_size": len(suite)})
            if d_pop <= cfg.eps and max(d_lang.values()) <= cfg.eps_lang:
                base = cand
            new = incidents(world, base, cfg.n_prod // 4, rng)
            add = np.setdiff1d(new, replay.items)[: cfg.seq_new]
            replay.items = np.concatenate([replay.items, add])
            replay.stale = np.concatenate([replay.stale, np.ones(len(add), dtype=bool)])
            # fix-then-add: pending incidents enter the fixed suite once the shipped release passes them
            pending = np.union1d(pending, new)
            if len(pending):
                passed = pending[~world.draw(base, pending, rng, "select")]
                passed = np.setdiff1d(passed, fixed.items)[: cfg.seq_new]
                fixed.items = np.concatenate([fixed.items, passed])
                fixed.stale = np.concatenate([fixed.stale, np.zeros(len(passed), dtype=bool)])
                pending = np.setdiff1d(pending, passed)
    return pd.DataFrame(rows)


def run_language_transfer(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    """cfg.transfer_suite = "replay": suites from language-ls incidents of the baseline (as they
    occurred), cross-rendered into lt; "replay_fixed" (or "cross_rendered_fixed"): from fixed
    incidents (failures of the earlier release in ls that the baseline passes in a verification
    run), and the cross-rendered suite keeps only lt renderings that pass a verification run
    (cross_rendered_fixed)."""
    base, pairs = _pairs(world, group)
    gate = FreshReplay(cfg.alpha)
    fixed = cfg.transfer_suite in ("replay_fixed", "cross_rendered_fixed")
    rows = []
    for rep in range(cfg.lt_reps):
        for ls in world.langs:
            if fixed:
                inc = fixed_incidents(world, base, _fixed_source(world, group, base), cfg.n_prod, rng, language=ls)
            else:
                inc = incidents(world, base, cfg.n_prod, rng, language=ls)
            native = build_suite("replay_fixed" if fixed else "replay", world, base, inc, cfg.suite_size, rng)
            xr = {lt: cross_rendered_into(world, base, inc, lt, cfg.suite_size, rng, verify=fixed) for lt in world.langs}
            for _, cand, mech in pairs:
                d_lang = world.d_lang(cand, base)
                for lt in world.langs:
                    if d_lang[lt] <= cfg.eps_lang:
                        continue
                    nb = gate.decide(world, rng, base, cand, native).block
                    xb = gate.decide(world, rng, base, cand, xr[lt]).block if len(xr[lt]) else np.nan
                    rows.append({"mode": world.mode, "group": group["name"], "rep": rep, "suite": cfg.transfer_suite,
                                 "pair": world.bank.configs[cand]["name"], "mechanism": mech,
                                 "source_lang": ls, "target_lang": lt, "native_block": nb, "xr_block": xb,
                                 "d_target": d_lang[lt], "d_source": d_lang[ls],
                                 "d_suite_native": world.d_items(cand, base, native.items),
                                 "d_suite_xr": world.d_items(cand, base, xr[lt].items)})
    return pd.DataFrame(rows)


def run_mechanism_transfer(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    """Incident source for mechanism X = the first candidate with mechanism X (regression
    incidents: failures new relative to the baseline). The diagonal uses other releases of X."""
    base, pairs = _pairs(world, group)
    src = {}
    for _, cand, mech in pairs:
        src.setdefault(mech, cand)
    gate = FreshReplay(cfg.alpha)
    rows = []
    for rep in range(cfg.mt_reps):
        suites = {}
        for x, cx in src.items():
            inc = incidents(world, cx, cfg.n_prod, rng, new_vs=base)
            for p in [q for q in TRANSFER_POLICIES if q in cfg.policies]:
                suites[(x, p)] = build_suite(p, world, base, inc, cfg.suite_size, rng, cfg.family_size)
        for _, cand, y in pairs:
            d_pop = world.d_pop(cand, base)
            if d_pop <= cfg.eps:
                continue
            for (x, p), s in suites.items():
                if x == y and cand == src[x]:
                    continue
                rows.append({"mode": world.mode, "group": group["name"], "rep": rep, "policy": p,
                             "source_mech": x, "target_mech": y, "pair": world.bank.configs[cand]["name"],
                             "detected": gate.decide(world, rng, base, cand, s).block, "d_pop": d_pop,
                             "d_suite": world.d_items(cand, base, s.items)})
    return pd.DataFrame(rows)


def run_skew(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    base, pairs = _pairs(world, group)
    others = [l for l in world.langs if l != "en"]
    rows = []
    for share in cfg.skew_grid:
        traffic = {"en": share, **{l: (1 - share) / max(1, len(others)) for l in others}}
        w = world.with_traffic(traffic)
        gates = [FreshReplay(cfg.alpha), Stratified(cfg.alpha, False, cfg.rep_n, cfg.min_share,
                                                     cfg.rec_share, cfg.over_share, test="fixed")]
        for _, cand, mech in pairs:
            d_lang = w.d_lang(cand, base)
            hit = [l for l in others if d_lang[l] > cfg.eps_lang]
            if not hit:
                continue
            for rep in range(cfg.skew_reps):
                inc = incidents(w, base, cfg.n_prod, rng)
                replay = build_suite("replay", w, base, inc, cfg.suite_size, rng)
                inc_fixed = fixed_incidents(w, base, _fixed_source(w, group, base), cfg.n_prod, rng)
                fixed = build_suite("replay_fixed", w, base, inc_fixed, cfg.suite_size, rng)
                g2_suite = {"replay": replay, "replay_fixed": fixed}.get(cfg.transfer_suite)
                if cfg.transfer_suite == "cross_rendered_fixed":
                    g2_suite = build_suite("cross_rendered_fixed", w, base, inc_fixed, cfg.suite_size, rng)
                en_frac = float((w.lang_of[g2_suite.items] == w.langs.index("en")).mean()) if "en" in w.langs else np.nan
                for g in gates:
                    res = g.decide(w, rng, base, cand, g2_suite if isinstance(g, FreshReplay) else fixed, k=1)
                    for l in hit:
                        rows.append({"mode": w.mode, "group": group["name"], "en_share": share,
                                     "suite": cfg.transfer_suite,
                                     "pair": world.bank.configs[cand]["name"], "rep": rep, "gate": g.name,
                                     "language": l, "block": res.block, "d_lang": d_lang[l],
                                     "replay_en_fraction": en_frac, "d_pop": w.d_pop(cand, base)})
    return pd.DataFrame(rows)


def run_suite_size(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    base, pairs = _pairs(world, group)
    gate = FreshReplay(cfg.alpha)
    src = _fixed_source(world, group, base)
    rows = []
    for size in cfg.size_grid:
        n_prod = max(cfg.n_prod, int(size / max(world.p_truth(base) @ world.w, 1e-3) * 1.5))
        for _, cand, mech in pairs:
            for rep in range(cfg.size_reps):
                for pol in ("replay", "replay_fixed"):
                    inc = (incidents(world, base, n_prod, rng) if pol == "replay"
                           else fixed_incidents(world, base, src, n_prod, rng))
                    s = build_suite(pol, world, base, inc, size, rng)
                    res = gate.decide(world, rng, base, cand, s)
                    rows.append({"mode": world.mode, "group": group["name"], "policy": pol, "size": size,
                                 "actual_size": len(s), "pair": world.bank.configs[cand]["name"], "rep": rep,
                                 "block": res.block, "est": res.est, "d_suite": world.d_items(cand, base, s.items),
                                 "d_pop": world.d_pop(cand, base)})
    return pd.DataFrame(rows)


def run_budget(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    """Cost of language coverage: G4 per-language miss rate and A/A false blocks as a function
    of the total budget and the per-language sampling floor; G3 at the same budget for reference.
    Uses alpha_k for release k=1 of a spending sequence, i.e. the guarantee-carrying level."""
    base, pairs = _pairs(world, group)
    targets = [(c, m, world.d_lang(c, base)) for _, c, m in pairs]
    targets = [(c, m, d) for c, m, d in targets if max(d.values()) > cfg.eps_lang]
    rows = []
    for n in cfg.budget_grid:
        for floor in cfg.floor_grid:
            g4 = Stratified(cfg.alpha, True, n, floor, cfg.rec_share, cfg.over_share, test="fixed")
            g3 = Representative(cfg.alpha, n)
            for gate in (g4, g3):
                if gate is g3 and floor != cfg.floor_grid[0]:
                    continue  # G3 does not depend on the floor
                for rep in range(cfg.budget_reps):
                    replay = build_suite("replay_fixed", world, base,
                                         fixed_incidents(world, base, _fixed_source(world, group, base), cfg.n_prod, rng),
                                         cfg.suite_size, rng)
                    aa = gate.decide(world, rng, base, base, replay, k=1)
                    rows.append({"mode": world.mode, "group": group["name"], "gate": gate.name, "budget": n,
                                 "floor": floor if gate is g4 else np.nan, "pair": "A/A", "language": "-",
                                 "kind": "aa", "block": aa.block, "cost": aa.cost, "d_lang": 0.0})
                    for cand, mech, d in targets:
                        res = gate.decide(world, rng, base, cand, replay, k=1)
                        for l, v in d.items():
                            if v > cfg.eps_lang:
                                rows.append({"mode": world.mode, "group": group["name"], "gate": gate.name,
                                             "budget": n, "floor": floor if gate is g4 else np.nan,
                                             "pair": world.bank.configs[cand]["name"], "language": l, "kind": "real",
                                             "block": res.block, "cost": res.cost, "d_lang": v})
    return pd.DataFrame(rows)


def rtm_table(world: World, group: dict, n_prod: int) -> pd.DataFrame:
    """Predicted fail rate of an independent rerun on a failure-replay suite.

    Item i enters the suite if it fails at least once in a production window of n_prod
    traffic-weighted queries: P(select_i) = 1 - (1 - w_i p_i)^n_prod. The rerun fails it with
    probability p_i, so the predicted suite fail rate is sum_i s_i p_i / sum_i s_i.
    For small windows this reduces to the textbook E_w[p^2] / E_w[p]; both are reported.
    """
    base, pairs = _pairs(world, group)
    rows = []
    for c in [base] + [c for _, c, _ in pairs]:
        p = world.f[c][:, world.pools.gate].mean(axis=1)          # rerun failure prob
        p_sel = world.f[c][:, world.pools.select].mean(axis=1)   # production runs come from the select pool
        sel = 1.0 - (1.0 - world.w * p_sel) ** n_prod
        num, den = float(world.w @ (p * p)), float(world.w @ p)
        src = _fixed_source(world, group, c)
        p_src = world.f[src][:, world.pools.select].mean(axis=1)
        sel_fixed = (1.0 - (1.0 - world.w * p_src) ** n_prod) * (1.0 - p_sel)  # failed earlier, verified passing
        rows.append({"mode": world.mode, "group": group["name"], "config": world.bank.configs[c]["name"],
                     "traffic_fail_rate": den,
                     "predicted_rerun_fail_rate_on_replay": float(sel @ p / sel.sum()) if sel.sum() else np.nan,
                     "predicted_rerun_fail_rate_on_fixed": float(sel_fixed @ p / sel_fixed.sum()) if sel_fixed.sum() else np.nan,
                     "small_window_approx_Ep2_over_Ep": num / den if den else np.nan,
                     "deterministic": world.pools.deterministic})
    return pd.DataFrame(rows)


EXPERIMENTS = {"main": run_main, "sequences": run_sequences, "language": run_language_transfer,
               "mechanism": run_mechanism_transfer, "skew": run_skew, "suite_size": run_suite_size,
               "budget": run_budget}


def paraphrase_table(world: World, group: dict) -> pd.DataFrame:
    """Paraphrase sensitivity (only when items have >= 2 paraphrases). For each config and
    language: mean |p(paraphrase 0) - p(paraphrase 1)| over cases, and the flip rate (one
    phrasing usually fails, the other usually passes). For each release pair: the change in
    failure rate measured on each phrasing separately."""
    para = world.para_of
    if para.max() < 1:
        return pd.DataFrame()
    base, pairs = _pairs(world, group)
    key = pd.Series(world.case_of + "|" + np.array(world.langs)[world.lang_of])
    i0 = pd.Series(np.flatnonzero(para == 0), index=key[para == 0].to_numpy())
    i1 = pd.Series(np.flatnonzero(para == 1), index=key[para == 1].to_numpy())
    both = i0.index.intersection(i1.index)
    a, b = i0[both].to_numpy(), i1[both].to_numpy()
    lang = world.lang_of[a]
    rows = []
    for c in [base] + [c for _, c, _ in pairs]:
        p = world.p_truth(c)
        for k, l in enumerate(world.langs):
            m = lang == k
            if not m.any():
                continue
            pa, pb = p[a[m]], p[b[m]]
            row = {"mode": world.mode, "group": group["name"], "config": world.bank.configs[c]["name"], "language": l,
                   "n_cases": int(m.sum()), "mean_abs_diff": float(np.abs(pa - pb).mean()),
                   "flip_rate": float(((pa > 0.5) != (pb > 0.5)).mean())}
            if c != base:
                pb0, pb1 = world.p_truth(base)[a[m]], world.p_truth(base)[b[m]]
                row.update({"d_paraphrase0": float((pa - pb0).mean()), "d_paraphrase1": float((pb - pb1).mean()),
                            "case_delta_corr": float(np.corrcoef(pa - pb0, pb - pb1)[0, 1])
                            if np.std(pa - pb0) > 0 and np.std(pb - pb1) > 0 else np.nan})
            rows.append(row)
    return pd.DataFrame(rows)


def run_all(bank, cfg: AnalysisConfig, experiments=tuple(EXPERIMENTS), item_mask=None, log=print) -> dict[str, pd.DataFrame]:
    out: dict[str, list] = {name: [] for name in [*experiments, "truth", "rtm", "paraphrase"]}
    for m_i, mode in enumerate(bank.modes):
        world = World(bank, mode, cfg.traffic, item_mask=item_mask, pool_fractions=cfg.pool_fractions)
        for g_i, group in enumerate(bank.groups):
            t = truth_table(world, group)
            t.insert(0, "group", group["name"])
            t.insert(0, "mode", mode)
            out["truth"].append(t)
            out["rtm"].append(rtm_table(world, group, cfg.n_prod))
            out["paraphrase"].append(paraphrase_table(world, group))
            for name in experiments:
                rng = np.random.default_rng([cfg.seed, g_i, m_i, list(EXPERIMENTS).index(name)])
                log(f"  [{mode}] {group['name']}: {name}")
                out[name].append(EXPERIMENTS[name](world, group, cfg, rng))
    return {k: (pd.concat(v, ignore_index=True) if v else pd.DataFrame()) for k, v in out.items()}
