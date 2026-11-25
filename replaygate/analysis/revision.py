"""Revision Phase A analyses on the existing outcome bank (no model calls).

R1 matched baselines   G4_prop (G4 with traffic-proportional allocation, q = pi) and G3L_corrected
                        (per-language exact tests on traffic-sampled units, Bonferroni across
                        languages, the same release spending as G4)
R2 hypotheses           G4_margin (H0: Delta_pop <= eps and Delta_l <= eps_lang), the population
                        z-test vs a sign-flip randomization test on the importance-weighted differences
R3 sequential power     spending schedules alpha/(k(k+1)), 6 alpha/(pi^2 k^2) and alpha/20 (20 releases)
R4 Equation 4           per-suite vs pooled rerun failure rate of the unchanged model, by simulation
R5/R6                   see revision_run.py (stable labels, label bootstrap, protocol facts)
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import norm

from .experiments import AnalysisConfig, _fixed_source, _pairs
from .gates import FreshReplay, Gate, GateResult, PerLanguageNaive, Representative, Stratified, _mcnemar, allocation
from .suites import build_suite, fixed_incidents, incidents
from .world import World

SCHEDULES = ("kk1", "basel", "fixed20")


def schedule_alpha(alpha: float, k: int, schedule: str = "kk1") -> float:
    """Per-release level at release k = 1, 2, ...; each schedule sums to <= alpha over 20 releases."""
    if schedule == "kk1":
        return alpha / (k * (k + 1))
    if schedule == "basel":
        return 6 * alpha / (np.pi ** 2 * k * k)
    if schedule == "fixed20":
        return alpha / 20 if k <= 20 else 0.0
    raise ValueError(f"unknown schedule {schedule!r}")


class StratifiedSchedule(Stratified):
    """G4 with a chosen alpha-spending schedule across releases (default: the paper's alpha/(k(k+1)))."""

    def __init__(self, *a, schedule: str = "kk1", **kw):
        super().__init__(*a, **kw)
        self.schedule = schedule
        if schedule != "kk1":
            self.name = f"{self.name}_{schedule}"

    def _levels(self, world, suite, k):
        a_k = schedule_alpha(self.alpha, k, self.schedule) if self.spending else self.alpha
        rec_share = self.rec_share if (suite is not None and len(suite)) else 0.0
        return (a_k, a_k * self.over_share, a_k * (1 - self.over_share - rec_share) / len(world.langs),
                a_k * rec_share)


def g4_prop(alpha: float, n: int, rec_share: float, over_share: float, schedule: str = "kk1") -> Stratified:
    """G4's tests, alpha split, spending and paired budget, but allocation q = pi (no language floor)."""
    g = StratifiedSchedule(alpha, True, n, 0.0, rec_share, over_share, test="fixed", schedule=schedule)
    g.name = "G4_prop" if schedule == "kk1" else f"G4_prop_{schedule}"
    return g


class G3LCorrected(Gate):
    """Per-language exact McNemar tests on n traffic-sampled paired units (q = pi), each at
    alpha_k / L (Bonferroni across languages), alpha_k = alpha/(k(k+1)) as in G4. No population or
    recurrence test."""
    name = "G3L_corrected"
    uses_suite = False

    def __init__(self, alpha: float = 0.05, n: int = 2000, schedule: str = "kk1"):
        self.alpha, self.n, self.schedule = alpha, n, schedule

    def level(self, world, k=1):
        return schedule_alpha(self.alpha, k, self.schedule) / len(world.langs)

    def decide(self, world, rng, base, cand, suite=None, k=1):
        a = self.level(world, k)
        langs = world.langs
        qa = np.array([world.traffic[l] for l in langs])
        li = rng.choice(len(langs), size=self.n, p=qa)
        items = np.empty(self.n, dtype=np.int64)
        for j, l in enumerate(langs):
            m = li == j
            if m.any():
                items[m] = world.sample_items(int(m.sum()), rng, l)
        b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
        blocked, ests = [], {}
        for j, l in enumerate(langs):
            m = li == j
            ests[l] = float((c[m].astype(float) - b[m]).mean()) if m.any() else float("nan")
            if m.any() and _mcnemar(b[m], c[m], a)[0]:
                blocked.append(l)
        return GateResult(bool(blocked), float(c.mean() - b.mean()), 2 * self.n,
                          {"reason": ",".join(f"language:{l}" for l in blocked), "lang_est": ests})


class G4Margin(Stratified):
    """G4 with margin-based nulls (R2): population H0: Delta_pop <= eps (one-sided z-test on the
    importance-weighted paired differences minus eps); each language H0: Delta_l <= eps_lang
    (one-sided z-test on the paired differences of that language minus eps_lang); recurrence
    unchanged (exact McNemar, H0: Delta_S <= 0). Same allocation, alpha split and spending as G4."""

    def __init__(self, alpha, n, min_share, rec_share, over_share, eps=0.01, eps_lang=0.02, name="G4_margin"):
        super().__init__(alpha, True, n, min_share, rec_share, over_share, test="fixed", name=name)
        self.eps, self.eps_lang = eps, eps_lang

    def decide(self, world, rng, base, cand, suite=None, k=1):
        a_k, a_over, a_lang, a_rec = self._levels(world, suite, k)
        q = allocation(world, self.min_share)
        langs = world.langs
        qa = np.array([q[l] for l in langs])
        wt = np.array([world.traffic[l] / q[l] for l in langs])
        li, b, c = self._draw_units(world, rng, base, cand, self.n, qa)
        d = c.astype(float) - b.astype(float)
        x = wt[li] * d
        reason = ""
        se = x.std(ddof=1) / np.sqrt(len(x))
        if se > 0 and norm.sf((x.mean() - self.eps) / se) <= a_over:
            reason = "population"
        for j, l in enumerate(langs):
            m = li == j
            if reason or m.sum() < 2:
                continue
            se_l = d[m].std(ddof=1) / np.sqrt(m.sum())
            if se_l > 0 and norm.sf((d[m].mean() - self.eps_lang) / se_l) <= a_lang:
                reason = f"language:{l}"
        cost = 2 * self.n
        if not reason and a_rec > 0 and suite is not None and len(suite):
            bb, cc = world.draw(base, suite.items, rng), world.draw(cand, suite.items, rng)
            cost += 2 * len(suite)
            if _mcnemar(bb, cc, a_rec)[0]:
                reason = "recurrence"
        return GateResult(bool(reason), float(x.mean()), cost, {"reason": reason})


# ----------------------------------------------------------------------------- R2 population component
def signflip_pvalue(x: np.ndarray, b: int, rng) -> float:
    """One-sided sign-flip randomization p-value for H0: the paired differences are symmetric about 0
    (exchangeable baseline/candidate within each pair), statistic = mean(x), alternative mean > 0."""
    x = np.asarray(x, dtype=float)
    nz = x[x != 0]
    if len(nz) == 0:
        return 1.0
    obs = nz.sum()
    signs = rng.choice([-1.0, 1.0], size=(b, len(nz)))
    sims = signs @ nz
    return float((1 + np.sum(sims >= obs - 1e-12)) / (b + 1))


def population_component(world: World, rng, base: int, cand: int, n: int, min_share: float, b: int = 999) -> dict:
    """G4's population test alone: draw n paired units with the G4 allocation, compute the one-sided
    z-test p-value on the importance-weighted differences and the sign-flip p-value on the same data."""
    q = allocation(world, min_share)
    langs = world.langs
    qa = np.array([q[l] for l in langs])
    wt = np.array([world.traffic[l] / q[l] for l in langs])
    li = rng.choice(len(langs), size=n, p=qa)
    items = np.empty(n, dtype=np.int64)
    for j, l in enumerate(langs):
        m = li == j
        if m.any():
            items[m] = world.sample_items(int(m.sum()), rng, l)
    d = world.draw(cand, items, rng).astype(float) - world.draw(base, items, rng)
    x = wt[li] * d
    se = x.std(ddof=1) / np.sqrt(n)
    p_z = float(norm.sf(x.mean() / se)) if se > 0 else 1.0
    return {"p_z": p_z, "p_signflip": signflip_pvalue(x, b, rng), "est": float(x.mean())}


# ----------------------------------------------------------------------------- R1/R2 matched run
def revision_gates(cfg: AnalysisConfig) -> list:
    return [Representative(cfg.alpha, cfg.rep_n),
            PerLanguageNaive(cfg.alpha, cfg.rep_n, cfg.min_share),
            Stratified(cfg.alpha, True, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share, test="fixed"),
            g4_prop(cfg.alpha, cfg.rep_n, cfg.rec_share, cfg.over_share),
            G3LCorrected(cfg.alpha, cfg.rep_n),
            G4Margin(cfg.alpha, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share, cfg.eps, cfg.eps_lang)]


def run_matched(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    """Same replicate design as experiments.run_main (A/A and real pairs, a fresh fixed suite per
    replicate) for G2 on the fixed suite, G3, G3L, G4, G4_prop, G3L_corrected and G4_margin, all at k=1."""
    base, pairs = _pairs(world, group)
    gates = revision_gates(cfg)
    g2 = FreshReplay(cfg.alpha)
    configs = [base] + [c for _, c, _ in pairs]
    jobs = [("aa", configs[r % len(configs)], configs[r % len(configs)], None, r) for r in range(cfg.n_aa)]
    jobs += [("real", base, cand, mech, r) for _, cand, mech in pairs for r in range(cfg.n_real)]
    rows = []
    for kind, b, c, mech, rep in jobs:
        fixed = build_suite("replay_fixed", world, b, fixed_incidents(world, b, _fixed_source(world, group, b), cfg.n_prod, rng),
                            cfg.suite_size, rng)
        pair = f"{world.bank.configs[b]['name']}->{world.bank.configs[c]['name']}"
        d_pop = world.d_pop(c, b)
        for g, pol in [(g2, "replay_fixed")] + [(g, "-") for g in gates]:
            res = g.decide(world, rng, b, c, fixed, k=1)
            rows.append({"mode": world.mode, "group": group["name"], "pair": pair, "kind": kind, "mechanism": mech,
                         "rep": rep, "policy": pol, "gate": g.name, "block": res.block, "est": res.est,
                         "cost": res.cost, "reason": res.extras.get("reason", res.extras.get("languages", "")),
                         "d_pop": d_pop, "suite_size": len(fixed)})
    return pd.DataFrame(rows)


def run_popcheck(world: World, group: dict, cfg: AnalysisConfig, rng, n_rep: int = 1000, b: int = 999) -> pd.DataFrame:
    """A/A replicates of G4's population test: z-test vs sign-flip p-values on identical data,
    for the floor allocation (G4) and the proportional allocation (G4_prop)."""
    base, pairs = _pairs(world, group)
    configs = [base] + [c for _, c, _ in pairs]
    rows = []
    for r in range(n_rep):
        c = configs[r % len(configs)]
        for name, floor in (("G4", cfg.min_share), ("G4_prop", 0.0)):
            out = population_component(world, rng, c, c, cfg.rep_n, floor, b)
            rows.append({"mode": world.mode, "group": group["name"], "config": world.bank.configs[c]["name"],
                         "rep": r, "allocation": name, **out})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- R3 sequential power
def run_seqpower(world: World, group: dict, cfg: AnalysisConfig, rng, positions=(1, 5, 10, 20), n_rep: int = 40,
                 n_seq: int = 200, seq_len: int = 20) -> dict[str, pd.DataFrame]:
    """(a) per-position power: G4 (and G4_prop) at release positions k on every real pair, per schedule;
    (b) A/A FWER over 20 unchanged releases per schedule;
    (c) detection delay: a regression (random real pair) first appears at a random position r and is
        carried by every later release, which is gated against a pinned pre-regression reference;
        releases before r are unchanged (A/A). Delay = first block at or after r, minus r."""
    base, pairs = _pairs(world, group)
    fixed_src = _fixed_source(world, group, base)

    def suite():
        return build_suite("replay_fixed", world, base, fixed_incidents(world, base, fixed_src, cfg.n_prod, rng),
                           cfg.suite_size, rng)

    def gate(sch, prop=False):
        if prop:
            return g4_prop(cfg.alpha, cfg.rep_n, cfg.rec_share, cfg.over_share, schedule=sch)
        return StratifiedSchedule(cfg.alpha, True, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share,
                                  test="fixed", schedule=sch)

    pos_rows, fwer_rows, delay_rows = [], [], []
    for sch in SCHEDULES:
        for prop in (False, True):
            g = gate(sch, prop)
            for _, cand, mech in pairs:
                pair = f"{world.bank.configs[base]['name']}->{world.bank.configs[cand]['name']}"
                for k in positions:
                    for r in range(n_rep):
                        res = g.decide(world, rng, base, cand, suite(), k=k)
                        pos_rows.append({"mode": world.mode, "group": group["name"], "schedule": sch, "gate": g.name,
                                         "pair": pair, "mechanism": mech, "k": k, "rep": r, "block": res.block,
                                         "d_pop": world.d_pop(cand, base)})
        g = gate(sch)
        for s in range(n_seq):
            s_fixed = suite()
            blocks = [g.decide(world, rng, base, base, s_fixed, k=k).block for k in range(1, seq_len + 1)]
            fwer_rows.append({"mode": world.mode, "group": group["name"], "schedule": sch, "seq": s,
                              "any_block": any(blocks), "first_block": (blocks.index(True) + 1) if any(blocks) else 0})
            _, cand, _ = pairs[int(rng.integers(len(pairs)))]
            r0 = int(rng.integers(1, seq_len + 1))
            s_fixed = suite()
            first, false_before = 0, False
            for k in range(1, seq_len + 1):
                c = base if k < r0 else cand
                if g.decide(world, rng, base, c, s_fixed, k=k).block:
                    if k < r0:
                        false_before = True
                    else:
                        first = k
                        break
            delay_rows.append({"mode": world.mode, "group": group["name"], "schedule": sch, "seq": s,
                               "pair": f"{world.bank.configs[base]['name']}->{world.bank.configs[cand]['name']}",
                               "start": r0, "detected_at": first, "delay": (first - r0) if first else np.nan,
                               "false_block_before": false_before, "d_pop": world.d_pop(cand, base),
                               "max_d_lang": max(world.d_lang(cand, base).values())})
    return {"seqpower_positions": pd.DataFrame(pos_rows), "seqpower_fwer": pd.DataFrame(fwer_rows),
            "seqpower_delay": pd.DataFrame(delay_rows)}


# ----------------------------------------------------------------------------- R4 Equation 4
def run_rtm_sim(world: World, group: dict, cfg: AnalysisConfig, rng, n_windows: int = 200) -> pd.DataFrame:
    """For every config: simulate production windows, build the 300-item replay (unfixed) and fixed
    suites exactly as the analysis does, rerun the unchanged model (gate pool), and record per-suite
    rerun failure rate, suite size and the number of unique incidents."""
    base, pairs = _pairs(world, group)
    rows = []
    for c in [base] + [c for _, c, _ in pairs]:
        src = _fixed_source(world, group, c)
        for w_i in range(n_windows):
            inc = incidents(world, c, cfg.n_prod, rng)
            inc_f = fixed_incidents(world, c, src, cfg.n_prod, rng)
            for pol, src_inc in (("replay", inc), ("replay_fixed", inc_f)):
                s = build_suite(pol, world, c, src_inc, cfg.suite_size, rng)
                fails = int(world.draw(c, s.items, rng).sum()) if len(s) else 0
                rows.append({"mode": world.mode, "group": group["name"], "config": world.bank.configs[c]["name"],
                             "window": w_i, "policy": pol, "unique_incidents": len(src_inc), "suite_size": len(s),
                             "rerun_fails": fails})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- A2 component ablation
SHARES = {"pop": 0.3, "lang": 0.6, "rec": 0.1}          # G4's alpha split
SUBSETS = {"pop": ("pop",), "lang": ("lang",), "rec": ("rec",), "pop+lang": ("pop", "lang"),
           "lang+rec": ("lang", "rec"), "full": ("pop", "lang", "rec")}


def ablation_levels(a_k: float, comps, n_lang: int) -> dict:
    """G4's alpha split restricted to the chosen components and renormalised to a_k. 'lang' is the
    level of EACH language test (its share is divided equally among the n_lang languages)."""
    tot = sum(SHARES[c] for c in comps)
    lv = {c: a_k * SHARES[c] / tot for c in comps}
    if "lang" in lv:
        lv["lang"] /= n_lang
    return lv


def component_pvalues(world: World, rng, base: int, cand: int, suite, n: int, min_share: float) -> dict:
    """All three G4 component p-values on one draw: population z-test on the importance-weighted
    paired differences, exact McNemar per language, exact McNemar recurrence on the suite (1.0 if no suite)."""
    from ..stats import mcnemar_pvalue_worse
    q = allocation(world, min_share)
    langs = world.langs
    qa = np.array([q[l] for l in langs])
    wt = np.array([world.traffic[l] / q[l] for l in langs])
    li = rng.choice(len(langs), size=n, p=qa)
    items = np.empty(n, dtype=np.int64)
    for j, l in enumerate(langs):
        m = li == j
        if m.any():
            items[m] = world.sample_items(int(m.sum()), rng, l)
    b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
    x = wt[li] * (c.astype(float) - b)
    se = x.std(ddof=1) / np.sqrt(n)
    p_pop = float(norm.sf(x.mean() / se)) if se > 0 else 1.0
    p_lang = {}
    for j, l in enumerate(langs):
        m = li == j
        p_lang[l] = mcnemar_pvalue_worse(int((c[m] & ~b[m]).sum()), int((~c[m] & b[m]).sum())) if m.any() else 1.0
    p_rec = 1.0
    if suite is not None and len(suite):
        bb, cc = world.draw(base, suite.items, rng), world.draw(cand, suite.items, rng)
        p_rec = mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum()))
    return {"pop": p_pop, "lang": p_lang, "rec": p_rec}


def subset_decisions(pv: dict, a_k: float, n_lang: int) -> dict:
    """Decision of every component subset (renormalised split) from one set of component p-values,
    with the components that rejected at that subset's levels."""
    out = {}
    for name, comps in SUBSETS.items():
        lv = ablation_levels(a_k, comps, n_lang)
        pop = "pop" in comps and pv["pop"] <= lv["pop"]
        langs = [l for l, p in pv["lang"].items() if p <= lv["lang"]] if "lang" in comps else []
        rec = "rec" in comps and pv["rec"] <= lv["rec"]
        out[name] = {"block": bool(pop or langs or rec), "pop": bool(pop), "lang": bool(langs),
                     "lang_list": ",".join(langs), "rec": bool(rec)}
    return out


def run_ablation(world: World, group: dict, cfg: AnalysisConfig, rng) -> pd.DataFrame:
    """Component ablation of G4 at k = 1 (alpha_1 = alpha/2), with the floor allocation and with
    traffic-proportional allocation, on the replicate design of run_main (fresh fixed suite each)."""
    base, pairs = _pairs(world, group)
    configs = [base] + [c for _, c, _ in pairs]
    jobs = [("aa", configs[r % len(configs)], configs[r % len(configs)], None, r) for r in range(cfg.n_aa)]
    jobs += [("real", base, cand, mech, r) for _, cand, mech in pairs for r in range(cfg.n_real)]
    a_k = schedule_alpha(cfg.alpha, 1)
    rows = []
    for kind, b, c, mech, rep in jobs:
        fixed = build_suite("replay_fixed", world, b, fixed_incidents(world, b, _fixed_source(world, group, b), cfg.n_prod, rng),
                            cfg.suite_size, rng)
        pair = f"{world.bank.configs[b]['name']}->{world.bank.configs[c]['name']}"
        for alloc, floor in (("floor", cfg.min_share), ("prop", 0.0)):
            pv = component_pvalues(world, rng, b, c, fixed, cfg.rep_n, floor)
            for name, d in subset_decisions(pv, a_k, len(world.langs)).items():
                rows.append({"mode": world.mode, "group": group["name"], "pair": pair, "kind": kind, "mechanism": mech,
                             "rep": rep, "policy": "-", "gate": f"abl_{alloc}_{name}", "block": d["block"],
                             "by_pop": d["pop"], "by_lang": d["lang"], "lang_list": d["lang_list"], "by_rec": d["rec"],
                             "d_pop": world.d_pop(c, b)})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- detection under two deployment rules
def run_detection(world: World, group: dict, cfg: AnalysisConfig, rng, n_seq: int = 200, seq_len: int = 20) -> pd.DataFrame:
    """A regression (a random real pair that is worse overall or in a language) first appears at a random
    position r of a seq_len-release sequence; earlier releases are unchanged.
    best_case: every later release carries the regression and is gated against a pinned pre-regression
               reference; detected at the first block at or after r.
    deployed:  each release is gated against the currently deployed version; if the regression is not
               blocked at r it ships, becomes the baseline, and is never detected later.
    Gates: G4, G4_prop, G3L_corrected (alpha_k = alpha/(k(k+1))), and G2 on the fixed suite and G3 at alpha."""
    base, pairs = _pairs(world, group)
    regress = [(c, m) for _, c, m in pairs
               if world.d_pop(c, base) > cfg.eps or max(world.d_lang(c, base).values()) > cfg.eps_lang]
    if not regress:
        return pd.DataFrame()
    src = _fixed_source(world, group, base)
    gates = [StratifiedSchedule(cfg.alpha, True, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share, test="fixed"),
             g4_prop(cfg.alpha, cfg.rep_n, cfg.rec_share, cfg.over_share), G3LCorrected(cfg.alpha, cfg.rep_n),
             FreshReplay(cfg.alpha), Representative(cfg.alpha, cfg.rep_n)]
    rows = []
    for s in range(n_seq):
        cand, _ = regress[int(rng.integers(len(regress)))]
        r0 = int(rng.integers(1, seq_len + 1))
        pair = f"{world.bank.configs[base]['name']}->{world.bank.configs[cand]['name']}"
        for g in gates:
            suite = build_suite("replay_fixed", world, base, fixed_incidents(world, base, src, cfg.n_prod, rng),
                                cfg.suite_size, rng)
            # best case: pinned reference, regression persists from r0
            first = 0
            for k in range(r0, seq_len + 1):
                if g.decide(world, rng, base, cand, suite, k=k).block:
                    first = k
                    break
            rows.append({"mode": world.mode, "group": group["name"], "rule": "best_case", "gate": g.name, "seq": s,
                         "pair": pair, "start": r0, "detected_at": first, "delay": (first - r0) if first else np.nan,
                         "d_pop": world.d_pop(cand, base), "max_d_lang": max(world.d_lang(cand, base).values())})
            # deployed rule: one chance, at r0, against the deployed (pre-regression) version
            hit = g.decide(world, rng, base, cand, suite, k=r0).block
            rows.append({"mode": world.mode, "group": group["name"], "rule": "deployed", "gate": g.name, "seq": s,
                         "pair": pair, "start": r0, "detected_at": r0 if hit else 0, "delay": 0.0 if hit else np.nan,
                         "d_pop": world.d_pop(cand, base), "max_d_lang": max(world.d_lang(cand, base).values())})
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- Phase 4: B2 fix release
def run_fix_replay(world: World, base: int, cand: int, cfg: AnalysisConfig, rng, n_suites: int = 100,
                   alpha: float = 0.05) -> pd.DataFrame:
    """Replay suites built from the baseline's own production incidents (policy "replay", as in run_main),
    both versions freshly drawn from the gate pool. Per suite and scope (all items, lookup items, each
    language): exact one-sided McNemar tests that the candidate is better (improvement) and worse
    (regression), each at alpha."""
    from ..stats import mcnemar_pvalue_worse
    task = world.items["task"].to_numpy()
    rows = []
    for s in range(n_suites):
        suite = build_suite("replay", world, base, incidents(world, base, cfg.n_prod, rng), cfg.suite_size, rng)
        items = suite.items
        b, c = world.draw(base, items, rng), world.draw(cand, items, rng)
        scopes = {"all": np.ones(len(items), dtype=bool), "task:lookup": task[items] == "lookup"}
        for k, l in enumerate(world.langs):
            scopes[f"lang:{l}"] = world.lang_of[items] == k
        for scope, m in scopes.items():
            if not m.any():
                continue
            n10, n01 = int((c[m] & ~b[m]).sum()), int((~c[m] & b[m]).sum())
            pw, pi = mcnemar_pvalue_worse(n10, n01), mcnemar_pvalue_worse(n01, n10)
            rows.append({"suite": s, "scope": scope, "n_items": int(m.sum()), "base_rate": float(b[m].mean()),
                         "cand_rate": float(c[m].mean()), "worse_p": pw, "improve_p": pi,
                         "worse_reject": pw <= alpha, "improve_reject": pi <= alpha})
    return pd.DataFrame(rows)
