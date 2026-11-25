"""Package 4: sequential gating of the incident-driven proposal sequence.

Per model, versions V0 (base) .. V5 (proposal k, as frozen in phase11/dev/versions.json). Each policy keeps its own
last shipped version S and, at release k = 1..5, compares proposal V_k with S at level alpha_k = alpha/(k(k+1)):

  G2        fixed replay on the historical suite (exact McNemar at alpha_k)
  G3        2,000 traffic-weighted paired hidden items (exact McNemar at alpha_k)
  G3L-corr  per-language exact McNemar on 2,000 floor-allocated hidden units, each at alpha_k / L
  lang+rec  the language tests and recurrence on the historical suite (G4's split renormalised)
  G4        population z-test + language tests + recurrence (split 0.3 / 0.6 / 0.1)

Pools: development runs 0-2 select incidents and verify fixes, development runs 3-5 are the replay outcomes;
hidden runs 0-2 are gate outcomes, hidden runs 3-11 the truth. Historical suite at release k: the development
incidents (one production window of 4,000 traffic-weighted development queries per version) of every version
shipped so far that S passes in a verification run, at most 300 items. Truth: declared weights
w_i = pi_l / (T_l N_{l,t}); a release is a regression if Delta_pop > 0.01 or any Delta_l > 0.02 against S.
Calls: two per paired unit; the recurrence suite counts only in decisions where the recurrence test runs.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.stats import norm

from replaygate.analysis.revision import ablation_levels, schedule_alpha
from replaygate.analysis.clustered import cluster_mean_pvalue
from replaygate.stats import mcnemar_pvalue_worse

TRAFFIC = {"en": 0.80, "es": 0.08, "zh": 0.06, "hi": 0.04, "sw": 0.02}
SEL, FRESH = (0, 1, 2), (3, 4, 5)
GATE, TRUTH = (0, 1, 2), tuple(range(3, 12))
N_PROD, SUITE_CAP, N_UNITS, FLOOR, ALPHA = 4000, 300, 2000, 0.15, 0.05
EPS, EPS_LANG = 0.01, 0.02
POLICIES = ["G2", "G3", "G3L-corr", "lang+rec", "G4"]


def declared_weights(lang: np.ndarray, task: np.ndarray, langs: list[str]) -> np.ndarray:
    w = np.zeros(len(lang))
    for j, l in enumerate(langs):
        m = lang == j
        ts = np.unique(task[m])
        for t in ts:
            mt = m & (task == t)
            w[mt] = TRAFFIC[l] / len(ts) / mt.sum()
    return w / w.sum()


@dataclass
class SeqData:
    """Outcomes of one model's versions. hid: (V, n_hidden, 12) bool fails; dev: (V, n_dev, 6) bool fails."""
    versions: list[str]
    hid: np.ndarray
    dev: np.ndarray
    hid_lang: np.ndarray
    hid_task: np.ndarray
    dev_lang: np.ndarray
    dev_task: np.ndarray
    langs: list[str]
    clustered: bool = False      # revision 5: item-clustered G3 / per-language / population tests (decision 65)

    def __post_init__(self):
        self.w_hid = declared_weights(self.hid_lang, self.hid_task, self.langs)
        self.w_dev = declared_weights(self.dev_lang, self.dev_task, self.langs)
        self.lang_items = [np.flatnonzero(self.hid_lang == j) for j in range(len(self.langs))]
        self.lang_w = [self.w_hid[ix] / self.w_hid[ix].sum() for ix in self.lang_items]
        q = np.array([max(TRAFFIC[l], FLOOR) for l in self.langs])
        self.q = q / q.sum()
        self.iw = np.array([TRAFFIC[l] for l in self.langs]) / self.q   # pi_l / q_l (traffic shares sum to 1)
        self.truth_rate = self.hid[:, :, list(TRUTH)].mean(axis=2)

    # ---------------------------------------------------------------- truth
    def delta(self, cand: int, ship: int) -> dict:
        d = self.truth_rate[cand] - self.truth_rate[ship]
        out = {"d_pop": float(self.w_hid @ d)}
        for j, l in enumerate(self.langs):
            out[f"d_{l}"] = float(self.lang_w[j] @ d[self.lang_items[j]])
        return out

    def is_regression(self, cand: int, ship: int) -> bool:
        d = self.delta(cand, ship)
        return d["d_pop"] > EPS or max(d[f"d_{l}"] for l in self.langs) > EPS_LANG

    # ---------------------------------------------------------------- draws
    @staticmethod
    def draw(F: np.ndarray, items: np.ndarray, runs, rng) -> np.ndarray:
        r = np.asarray(runs)[rng.integers(0, len(runs), size=len(items))]
        return F[items, r]

    def incidents(self, v: int, rng) -> np.ndarray:
        items = rng.choice(len(self.w_dev), size=N_PROD, p=self.w_dev)
        return np.unique(items[self.draw(self.dev[v], items, SEL, rng)])

    def verified(self, v: int, items: np.ndarray, rng) -> np.ndarray:
        return items[~self.draw(self.dev[v], items, SEL, rng)] if len(items) else items

    def suite(self, shipped: list[int], rng) -> np.ndarray:
        inc = np.unique(np.concatenate([self.incidents(v, rng) for v in shipped]))
        s = self.verified(shipped[-1], inc, rng)
        return np.sort(rng.choice(s, size=SUITE_CAP, replace=False)) if len(s) > SUITE_CAP else s

    # ---------------------------------------------------------------- tests
    def p_replay(self, cand, ship, suite, rng) -> float:
        if not len(suite):
            return 1.0
        b, c = self.draw(self.dev[ship], suite, FRESH, rng), self.draw(self.dev[cand], suite, FRESH, rng)
        return mcnemar_pvalue_worse(int((c & ~b).sum()), int((~c & b).sum()))

    def p_g3(self, cand, ship, rng) -> float:
        items = rng.choice(len(self.w_hid), size=N_UNITS, p=self.w_hid)
        b, c = self.draw(self.hid[ship], items, GATE, rng), self.draw(self.hid[cand], items, GATE, rng)
        if self.clustered:
            return cluster_mean_pvalue(c.astype(float) - b, items)
        return mcnemar_pvalue_worse(int((c & ~b).sum()), int((~c & b).sum()))

    def p_units(self, cand, ship, rng) -> dict:
        """G4's units: language ~ q (floor), then an item by the declared within-language weights."""
        li = rng.choice(len(self.langs), size=N_UNITS, p=self.q)
        items = np.empty(N_UNITS, dtype=np.int64)
        for j in range(len(self.langs)):
            m = li == j
            if m.any():
                items[m] = rng.choice(self.lang_items[j], size=int(m.sum()), p=self.lang_w[j])
        b, c = self.draw(self.hid[ship], items, GATE, rng), self.draw(self.hid[cand], items, GATE, rng)
        x = self.iw[li] * (c.astype(float) - b)
        if self.clustered:
            d = c.astype(float) - b
            return {"pop": cluster_mean_pvalue(x, items),
                    "lang": {l: cluster_mean_pvalue(d[li == j], items[li == j]) for j, l in enumerate(self.langs)}}
        se = x.std(ddof=1) / np.sqrt(N_UNITS)
        p_pop = float(norm.sf(x.mean() / se)) if se > 0 else 1.0
        p_lang = {l: mcnemar_pvalue_worse(int((c[li == j] & ~b[li == j]).sum()), int((~c[li == j] & b[li == j]).sum()))
                  for j, l in enumerate(self.langs)}
        return {"pop": p_pop, "lang": p_lang}

    def decide(self, policy: str, cand: int, ship: int, shipped: list[int], k: int, rng) -> dict:
        a_k = schedule_alpha(ALPHA, k)
        L = len(self.langs)
        needs_suite = policy in ("G2", "lang+rec", "G4")
        suite = self.suite(shipped, rng) if needs_suite else np.array([], dtype=np.int64)
        out = {"suite_size": len(suite)}
        if policy == "G2":
            block, cost = self.p_replay(cand, ship, suite, rng) <= a_k, 2 * len(suite)
        elif policy == "G3":
            block, cost = self.p_g3(cand, ship, rng) <= a_k, 2 * N_UNITS
        else:
            comps = {"G3L-corr": ("lang",), "lang+rec": ("lang", "rec"), "G4": ("pop", "lang", "rec")}[policy]
            lv = ablation_levels(a_k, comps, L)
            pv = self.p_units(cand, ship, rng)
            pop = "pop" in comps and pv["pop"] <= lv["pop"]
            lang = any(p <= lv["lang"] for p in pv["lang"].values())
            block, cost = pop or lang, 2 * N_UNITS
            if "rec" in comps and not block:       # recurrence runs (and costs calls) only if nothing else blocked
                cost += 2 * len(suite)
                block = self.p_replay(cand, ship, suite, rng) <= lv["rec"]
                out["by_rec"] = bool(block)
            out["by_pop"], out["by_lang"] = bool(pop), bool(lang)
        return {**out, "block": bool(block), "cost": int(cost)}


def simulate(data: SeqData, n_rep: int = 200, seed: int = 4042, policies=POLICIES) -> pd.DataFrame:
    """One row per (policy, replicate, release k). Each policy keeps its own last shipped version."""
    rows = []
    V = len(data.versions)
    for p_i, policy in enumerate(policies):
        for rep in range(n_rep):
            rng = np.random.default_rng([seed, p_i, rep])
            shipped = [0]
            for k in range(1, V):
                ship = shipped[-1]
                d = data.decide(policy, k, ship, shipped, k, rng)
                reg = data.is_regression(k, ship)
                rows.append({"policy": policy, "rep": rep, "k": k, "candidate": data.versions[k],
                             "shipped_before": data.versions[ship], **data.delta(k, ship), "regression": reg,
                             "shipped_regression": reg and not d["block"], **d})
                if not d["block"]:
                    shipped.append(k)
    return pd.DataFrame(rows)


def summarise(steps: pd.DataFrame) -> pd.DataFrame:
    g = steps.groupby(["policy", "rep"])
    per = pd.DataFrame({"ships": g.block.apply(lambda b: int((~b).sum())),
                        "shipped_regressions": g.shipped_regression.sum(),
                        "blocked_non_regressions": g.apply(lambda x: int((x.block & ~x.regression).sum()), include_groups=False),
                        "calls": g.cost.sum()}).reset_index()
    out = per.groupby("policy").agg(ships=("ships", "mean"), shipped_regressions=("shipped_regressions", "mean"),
                                    any_shipped_regression=("shipped_regressions", lambda s: (s > 0).mean()),
                                    blocked_non_regressions=("blocked_non_regressions", "mean"),
                                    calls=("calls", "mean")).reset_index()
    return out
