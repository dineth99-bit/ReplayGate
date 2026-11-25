"""The bank as the world.

Ground truth is defined by the bank: an item's failure probability under a config is its
failure frequency in the TRUTH pool of runs. Every sampled outcome a gate sees comes from
the GATE pool, and incidents are selected with the SELECT pool, so the run that put an
item in a replay suite can never be reused as its "fresh" rerun.

Traffic: production queries arrive by language (default English-heavy) and task; incidents
therefore inherit the traffic's language skew. Population quality is traffic-weighted;
per-language quality weights tasks equally within each language (w_i = pi_l / (T_l N_{l,t})).
"""
from __future__ import annotations

import copy
from dataclasses import dataclass

import numpy as np

from ..bank.store import Bank

DEFAULT_TRAFFIC = {"en": 0.80, "es": 0.08, "zh": 0.06, "hi": 0.04, "sw": 0.02}
DECIMALS = 12   # truth differences are weighted means of failure counts; float noise is ~1e-18


def clean(d):
    """Round a truth difference (or an array of them) so that float noise cannot move it across a
    label threshold (0, eps, eps_lang): exact 0 stays 0, exact eps_lang stays eps_lang."""
    return np.round(d, DECIMALS) + 0.0 if isinstance(d, np.ndarray) else round(float(d), DECIMALS) + 0.0


@dataclass
class Pools:
    select: np.ndarray
    gate: np.ndarray
    truth: np.ndarray
    deterministic: bool


def make_pools(n_runs: int, fractions=(0.25, 0.5, 0.25), truth_only_from: int | None = None) -> Pools:
    """Split run indices into select / gate / truth pools by fractions. truth_only_from = k: only runs
    0..k-1 are split (exactly as make_pools(k)); runs k..n_runs-1 are added to the truth pool only, so
    extra runs improve the truth labels without changing what gates and incident selection see."""
    base = n_runs if truth_only_from is None else int(truth_only_from)
    if base > n_runs:
        raise ValueError(f"truth_only_from={base} but only {n_runs} runs are present")
    extra = np.arange(base, n_runs)
    if base < 3:  # T=0 with 1-2 runs: outcomes are (near) deterministic, all pools coincide
        r = np.arange(base)
        return Pools(r, r, np.concatenate([r, extra]), True)
    n_sel = max(1, int(round(base * fractions[0])))
    n_truth = max(1, int(round(base * fractions[2])))
    n_gate = max(1, base - n_sel - n_truth)
    r = np.arange(base)
    return Pools(r[:n_sel], r[n_sel:n_sel + n_gate],
                 np.concatenate([r[n_sel + n_gate:n_sel + n_gate + n_truth], extra]), False)


class World:
    def __init__(self, bank: Bank, mode: str, traffic: dict | None = None, task_weights: dict | None = None,
                 pool_fractions=(0.25, 0.5, 0.25), item_mask: np.ndarray | None = None):
        items = bank.items
        mask = np.ones(len(items), dtype=bool) if item_mask is None else np.asarray(item_mask, dtype=bool)
        self.bank, self.mode = bank, mode
        self.f = bank.fails[mode][:, mask, :]
        self.items = items[mask].reset_index(drop=True)
        self.n = len(self.items)
        self.pools = make_pools(self.f.shape[2], pool_fractions,
                                (bank.manifest or {}).get("truth_only_from", {}).get(mode))
        self.langs = list(dict.fromkeys(self.items["language"]))
        self.lang_of = self.items["language"].map({l: k for k, l in enumerate(self.langs)}).to_numpy()
        self.task_of = self.items["task"].to_numpy()
        self.case_of = self.items["case_id"].to_numpy()
        self.para_of = self.items["paraphrase"].to_numpy()
        self.task_weights = task_weights or {t: 1.0 for t in self.items["task"].unique()}
        self.by_case: dict[str, np.ndarray] = {k: np.asarray(v) for k, v in self.items.groupby("case_id").indices.items()}
        self.by_inv_lang: dict[tuple, np.ndarray] = {
            k: np.asarray(v) for k, v in self.items.groupby(["invariant", "language"]).indices.items()}
        self.inv_of = self.items["invariant"].to_numpy()
        self._p_cache: dict[int, np.ndarray] = {}
        self.set_traffic(traffic or DEFAULT_TRAFFIC)

    # ------------------------------------------------------------------ traffic
    def set_traffic(self, traffic: dict) -> None:
        t = {l: float(traffic.get(l, 0.0)) for l in self.langs}
        s = sum(t.values())
        if s <= 0:
            raise ValueError("traffic has no weight on the bank's languages")
        self.traffic = {l: v / s for l, v in t.items()}
        self.lang_items = {l: np.flatnonzero(self.lang_of == k) for k, l in enumerate(self.langs)}
        self.lang_w = {}
        w = np.zeros(self.n)
        for l, idx in self.lang_items.items():
            # Declared weights (revision 4, package 1): the tasks present in a language share its mass in
            # proportion to task_weights (equal by default), and items are uniform within a language-task
            # cell: w_i = pi_l * tw_t / (sum_t' tw_t' * N_{l,t}). Unequal cell sizes (template exclusions)
            # no longer shift mass towards the larger task.
            tasks = self.task_of[idx]
            lw = np.zeros(len(idx))
            cells = {t: np.flatnonzero(tasks == t) for t in dict.fromkeys(tasks)}
            tot = sum(self.task_weights.get(t, 1.0) for t in cells)
            for t, pos in cells.items():
                lw[pos] = self.task_weights.get(t, 1.0) / tot / len(pos)
            self.lang_w[l] = lw
            w[idx] = self.traffic[l] * lw
        self.w = w / w.sum()

    def with_traffic(self, traffic: dict) -> "World":
        other = copy.copy(self)
        other.set_traffic(traffic)
        return other

    # ------------------------------------------------------------------ sampling
    def draw(self, c: int, items: np.ndarray, rng: np.random.Generator, pool: str = "gate") -> np.ndarray:
        runs = getattr(self.pools, pool)
        r = runs[rng.integers(0, len(runs), size=len(items))]
        return self.f[c, items, r].astype(bool)

    def sample_items(self, n: int, rng: np.random.Generator, language: str | None = None) -> np.ndarray:
        if language is None:
            return rng.choice(self.n, size=n, p=self.w)
        return self.lang_items[language][rng.choice(len(self.lang_items[language]), size=n, p=self.lang_w[language])]

    def production(self, c: int, n: int, rng: np.random.Generator, language: str | None = None):
        items = self.sample_items(n, rng, language)
        return items, self.draw(c, items, rng, "select")

    # ------------------------------------------------------------------ truth
    def p_truth(self, c: int) -> np.ndarray:
        if c not in self._p_cache:
            self._p_cache[c] = self.f[c][:, self.pools.truth].mean(axis=1)
        return self._p_cache[c]

    def d_pop(self, cand: int, base: int) -> float:
        return clean(self.w @ (self.p_truth(cand) - self.p_truth(base)))

    def d_lang(self, cand: int, base: int) -> dict[str, float]:
        d = self.p_truth(cand) - self.p_truth(base)
        return {l: clean(self.lang_w[l] @ d[idx]) for l, idx in self.lang_items.items()}

    def d_items(self, cand: int, base: int, items: np.ndarray) -> float:
        if len(items) == 0:
            return float("nan")
        return clean((self.p_truth(cand)[items] - self.p_truth(base)[items]).mean())
