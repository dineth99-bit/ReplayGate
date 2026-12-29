"""Releases, suites and outcome draws: the part of the benchmark a gate never sees.

A Scenario is one replicate of one release decision: a dataset, a traffic mix, a baseline and a candidate, the runs each
version may answer with, and freshly built replay suites. Every gate gets its own GateContext on the same scenario, so
gates are compared on the same releases, suites and stored outcomes. Random streams depend only on the scenario and on
the gate's label, never on which other gates are evaluated or on how the work is split over processes.
"""
from __future__ import annotations

import json
import zlib
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import numpy as np
import pandas as pd

from ..analysis.experiments import _fixed_source, _pairs
from ..analysis.suites import build_suite, fixed_incidents, incidents
from ..analysis.world import DEFAULT_TRAFFIC, Pools, World
from ..bank.store import Bank
from .api import GateContext, Suite

ROOT = Path(__file__).resolve().parents[2]
DATASETS = ("ours", "belebele", "mgsm", "global_mmlu", "xquad")
POOLS = (0.25, 0.375, 0.375)               # share of the original runs in the select / gate / truth pools
N_QUERIES, SUITE_SIZE = 4000, 300          # production queries per incident window; largest suite
EPS, EPS_LANG = 0.01, 0.02                 # a transition is harmful above 1 point overall or 2 points in one language


def traffic_mix(spec) -> dict[str, float]:
    """A traffic mix from its English share (the other languages keep their default proportions) or from a dict."""
    if isinstance(spec, dict):
        return {k: float(v) for k, v in spec.items()}
    share = float(spec)
    if share == DEFAULT_TRAFFIC["en"]:
        return dict(DEFAULT_TRAFFIC)
    rest = {l: v for l, v in DEFAULT_TRAFFIC.items() if l != "en"}
    tot = sum(rest.values())
    return {"en": share, **{l: (1 - share) * v / tot for l, v in rest.items()}}


def tag(text: str) -> int:
    return zlib.crc32(str(text).encode())


def is_file(dataset: str) -> bool:
    """A dataset is one of the released banks, by name, or any other outcome bank, by the path of its .npz file."""
    return str(dataset).endswith(".npz")


def dataset_name(dataset: str) -> str:
    """The name of a dataset in result tables and random streams: for a file, its name without folder and extension."""
    return Path(dataset).stem if is_file(dataset) else str(dataset)


def half_of_questions(items: pd.DataFrame, half: tuple[int, int]) -> np.ndarray:
    """Mask of the items in one of two random halves of the questions. half: (number of the split, 0 or 1). All language
    versions of a question stay together, so the other half holds no version of a question of this one."""
    split, side = half
    cases = np.sort(items["case_id"].unique())
    order = np.random.default_rng([tag("halves of the questions"), split]).permutation(len(cases))
    return items["case_id"].isin(cases[order[side::2]]).to_numpy()


@lru_cache(maxsize=None)
def load_world(dataset: str, root: str = str(ROOT), grading: str = "primary", half: tuple[int, int] | None = None) -> World:
    if is_file(dataset):
        if dataset_name(dataset) in DATASETS:
            raise ValueError(f"rename {dataset}: {dataset_name(dataset)!r} is the name of a released bank")
        path = Path(dataset)                      # its outcomes are used as they are, whatever the grading option says
    else:
        path = Path(root) / "data" / "banks" / f"bank_{dataset}{ {'primary': '', 'strict': '_strict'}[grading] }.npz"
    bank = Bank.load(path)
    bank.fill_missing(np.random.default_rng(0))
    valid = bank.items["validated"].astype(object).ne(False).to_numpy()
    if half is not None:
        valid = valid & half_of_questions(bank.items, half)
    world = World(bank, "t", {l: DEFAULT_TRAFFIC.get(l, 1.0) for l in bank.items["language"].unique()}, item_mask=valid,
                  pool_fractions=POOLS)
    if world.pools.deterministic:
        raise ValueError(f"{path} has fewer than 3 sampled runs per item, too few for separate select, gate and truth pools")
    return world


def with_mix(world: World, mix: dict[str, float]) -> World:
    """The world under a traffic mix. Every language of the bank needs a share, or its regressions would be invisible."""
    missing = [l for l in world.langs if l not in mix]
    if missing:
        raise ValueError(f"no traffic share for {', '.join(missing)}; give all shares in the configuration, for example "
                         '"releases": {"traffic": {"en": 0.9, "te": 0.1}, ...}')
    return world.with_traffic(mix)


@lru_cache(maxsize=None)
def load_fresh_world(root: str = str(ROOT)) -> World:
    """Our benchmark with the gate runs replaced by three runs per item that were collected later with new seeds.
    Suites and true changes are unchanged; in comparisons of a model with itself, one arm answers with stored runs and
    the other with the new ones, so the two arms really were collected separately."""
    import copy
    w = copy.copy(load_world("ours", root))
    z = np.load(Path(root) / "data" / "banks" / "bank_ours_fresh.npz")
    names = json.loads(bytes(z["meta"]).decode())["configs"]
    assert names == [c["name"] for c in w.bank.configs]
    fresh = z["fails"][:, w.bank.items["validated"].astype(object).ne(False).to_numpy(), :]
    n = w.f.shape[2]
    w.f, w._p_cache = np.concatenate([w.f, fresh], axis=2), {}
    w.pools = Pools(w.pools.select, np.arange(n, n + fresh.shape[2]), w.pools.truth, False)
    w.stored_runs = np.setdiff1d(np.arange(n), w.pools.select)
    return w


NEW_RUNS = 24                              # later runs per item in data/banks/bank_validation.npz


def later_runs(dataset: str, root: str = str(ROOT)) -> dict[str, tuple[np.ndarray, frozenset]]:
    """Configuration -> (outcomes of 24 later runs on the items of the benchmark, the languages that have them). The runs were
    collected with new seeds to check the labels closest to a threshold, so some configurations have them only in some
    languages; elsewhere the outcome is 255. No gate sees them in the tracks of the benchmark."""
    w = load_world(dataset, root)
    with np.load(Path(root) / "data" / "banks" / "bank_validation.npz") as z:
        names, runs = json.loads(bytes(z["meta"]).decode())["configs"][dataset], z[dataset]
    runs = runs[:, w.bank.items["item_id"].isin(w.items["item_id"]).to_numpy()]
    return {c: (f, frozenset(l for l, i in w.lang_items.items() if (f[i] != 255).all())) for c, f in zip(names, runs)}


@lru_cache(maxsize=None)
def load_later_world(dataset: str, root: str = str(ROOT)) -> World:
    """A dataset with the gate runs replaced by the 24 later runs per item, so that a large budget meets few responses that it
    has seen before. Suites and labels are unchanged. Only the pairs of configurations with later runs in every language
    are left. In comparisons of a model with itself, each arm answers with twelve of these runs."""
    import copy
    w = copy.copy(load_world(dataset, root))
    later, n = later_runs(dataset, root), w.f.shape[2]
    names = [c["name"] for c in w.bank.configs]
    new = np.stack([later[c][0] if c in later else np.full((w.n, NEW_RUNS), 255, w.f.dtype) for c in names]).astype(w.f.dtype)
    w.f, w._p_cache = np.concatenate([w.f, new], axis=2), {}
    w.pools = Pools(w.pools.select, np.arange(n, n + NEW_RUNS), w.pools.truth, False)
    w.unchanged_runs = np.arange(n, n + NEW_RUNS)
    w.usable = frozenset(k for k, c in enumerate(names) if c in later and later[c][1] == frozenset(w.langs))
    return w


@dataclass(frozen=True)
class Release:
    kind: str            # "unchanged" (a configuration against itself) or "release" (a transition between two configurations)
    group: int
    base: int
    cand: int
    mechanism: str
    name: str


def releases(world: World, kind: str) -> list[Release]:
    usable = getattr(world, "usable", None)                # load_later_world: configurations with later runs
    return [r for r in _all_releases(world, kind) if usable is None or {r.base, r.cand} <= usable]


def _all_releases(world: World, kind: str) -> list[Release]:
    names = [c["name"] for c in world.bank.configs]
    out = []
    if kind == "release":
        for g, group in enumerate(world.bank.groups):
            for b, c, mech in _pairs(world, group)[1]:
                out.append(Release(kind, g, b, c, mech, f"{names[b]}->{names[c]}"))
        return out
    seen = set()
    for g, group in enumerate(world.bank.groups):
        for m in [group["baseline"], *group["candidates"]]:
            if m not in seen:
                seen.add(m)
                c = world.bank.cidx(m)
                out.append(Release("unchanged", g, c, c, "none", m))
    return sorted(out, key=lambda r: r.base)


def suite_sources(world: World, release: Release, returns: bool = False) -> list[int]:
    """The versions whose bugs fill the replay suite of fixed bugs.

    Normally one version: the earlier version of the group ("predecessor" in the model configuration, here a smaller
    model). If the candidate is that very version, its own bugs would fill the suite that judges it, and replay would win
    by construction. The bugs then come from the baselines of the other model families, one of them drawn in every
    replicate. returns=True keeps the earlier version even then: a team that goes back to the version it once replaced."""
    bank, group = world.bank, world.bank.groups[release.group]
    source = _fixed_source(world, group, release.base)
    if release.kind == "unchanged" or source != release.cand or returns:
        return [source]
    family = [c.get("family") for c in bank.configs]
    others = [bank.cidx(g["baseline"]) for g in bank.groups]
    others = [c for c in dict.fromkeys(others) if family[c] != family[release.base] and c not in (release.base, release.cand)]
    same_group = [c for c in map(bank.cidx, group["candidates"]) if c not in (release.base, release.cand)]
    return others or same_group or [source]


class Scenario:
    """One replicate of one release decision. returns: see suite_sources."""

    def __init__(self, world: World, release: Release, key: list[int], n_queries: int = N_QUERIES,
                 suite_size: int = SUITE_SIZE, returns: bool = False):
        self.world, self.release, self.key = world, release, [int(k) for k in key]
        self.n_queries, self.suite_size = n_queries, suite_size
        self.sources = suite_sources(world, release, returns)
        self._suites: dict = {}
        self.setup_calls: dict = {}
        pools = world.pools
        stored = getattr(world, "stored_runs", None)
        if release.kind == "unchanged" and stored is not None:
            runs = np.random.default_rng([*self.key, 0]).permutation(stored)[: len(pools.gate)]
            self.runs = {"baseline": runs, "candidate": pools.gate}
        elif release.kind == "unchanged":
            # Two arms of the same model: disjoint random sets of stored runs, never the runs that selected the suite,
            # as if each arm had been collected separately.
            free = getattr(world, "unchanged_runs", None)
            free = np.setdiff1d(np.arange(world.f.shape[2]), pools.select) if free is None else free
            m = min(len(pools.gate), len(free) // 2)
            runs = np.random.default_rng([*self.key, 0]).permutation(free)[: 2 * m]
            self.runs = {"baseline": runs[:m], "candidate": runs[m:]}
        else:
            self.runs = {"baseline": pools.gate, "candidate": pools.gate}
        self.config = {"baseline": release.base, "candidate": release.cand}

    def draw(self, version: str, items: np.ndarray, rng) -> np.ndarray:
        runs = self.runs[version]
        return self.world.f[self.config[version], items, runs[rng.integers(0, len(runs), size=len(items))]].astype(bool)

    def suite(self, kind: str) -> Suite:
        if kind not in self._suites:
            w, base = self.world, self.release.base
            if kind == "fixed":
                rng = np.random.default_rng([*self.key, 1])
                source = self.sources[0] if len(self.sources) == 1 else self.sources[rng.integers(len(self.sources))]
                seen = incidents(w, source, self.n_queries, rng)
                self.setup_calls[kind] = len(seen)             # one verification run of the baseline per incident
                inc = seen[~w.draw(base, seen, rng, "select")] if len(seen) else seen
                s = build_suite("replay_fixed", w, base, inc, self.suite_size, rng)
            elif kind == "unfixed":
                rng = np.random.default_rng([*self.key, 2])
                self.setup_calls[kind] = 0                     # the failures were observed in production
                s = build_suite("replay", w, base, incidents(w, base, self.n_queries, rng), self.suite_size, rng)
            else:
                raise KeyError(kind)
            self._suites[kind] = Suite(s.items, s.stale.astype(bool))
        return self._suites[kind]

    def context(self, label: str, alpha: float, budget: int | None = None, k: int = 1) -> GateContext:
        w = self.world
        rng = np.random.default_rng([*self.key, 3, tag(label), 0 if budget is None else int(budget), k])
        return GateContext(draw=self.draw, languages=w.langs, traffic=w.traffic, language_of=w.lang_of, task_of=w.task_of,
                           weight=w.w, suites={"fixed": lambda: self.suite("fixed"), "unfixed": lambda: self.suite("unfixed")},
                           alpha=alpha, budget=budget, release_index=k, rng=rng)


def truth(world: World, release: Release) -> dict[str, float]:
    """Reference estimate of the change of a transition, overall and per language (from the reference runs, the pool that
    the files call "truth"; never shown to a gate)."""
    return {"d_pop": world.d_pop(release.cand, release.base),
            **{f"d_{l}": v for l, v in world.d_lang(release.cand, release.base).items()}}


def release_table(datasets=DATASETS, traffic=None, root: str = str(ROOT), grading: str = "primary",
                  half: tuple[int, int] | None = None) -> pd.DataFrame:
    """One row per dataset and release pair: versions, kind of change, source of the suite of fixed bugs, true changes.
    half: use only these questions (see half_of_questions)."""
    rows = []
    for ds in datasets:
        w = load_world(ds, root, grading, half)
        w = w if traffic is None else with_mix(w, traffic)
        names = [c["name"] for c in w.bank.configs]
        for r in releases(w, "release"):
            g = w.bank.groups[r.group]
            t = truth(w, r)
            source = " or ".join(names[c] for c in suite_sources(w, r))
            langs = {k: v for k, v in t.items() if k != "d_pop"}
            rows.append({"dataset": dataset_name(ds), "group": g["name"], "pair": r.name, "baseline": names[r.base], "candidate": names[r.cand],
                         "change": r.mechanism, "incident_source": source, **t,
                         "harmful": t["d_pop"] > EPS or max(langs.values()) > EPS_LANG})
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------------------------ development histories
class History:
    """The two development histories: a base model and five prompt changes proposed one after another.

    Items that can be sampled are the hidden items; replay tests are development incidents of the versions shipped so
    far that the shipped version passes when verified. Gates see runs 0-2 of the hidden items and runs 3-5 of the
    development items; runs 3-11 of the hidden items give the true change."""

    def __init__(self, model: str, root: str = str(ROOT)):
        from ..analysis.sequential import FRESH, GATE, SeqData
        z = np.load(Path(root) / "data" / "banks" / "bank_sequential.npz")
        meta = json.loads(bytes(z["meta"]).decode())
        m = meta["models"][model]
        self.model, self.versions, self.adopted = model, m["versions"], m["adopted"]
        self.data = SeqData(m["versions"], z[f"{model}__hidden"].astype(bool), z[f"{model}__dev"].astype(bool),
                            z["hidden_language"].astype(int), z["hidden_task"].astype(int), z["dev_language"].astype(int),
                            z["dev_task"].astype(int), meta["languages"], clustered=True)
        self.n_hidden = self.data.hid.shape[1]
        self.f = np.concatenate([self.data.hid[:, :, list(GATE)], self.data.dev[:, :, list(FRESH)]], axis=1)
        self.language_of = np.concatenate([self.data.hid_lang, self.data.dev_lang])
        self.task_of = np.concatenate([self.data.hid_task, self.data.dev_task])
        self.weight = np.concatenate([self.data.w_hid, np.zeros(len(self.data.dev_lang))])

    def context(self, label: str, cand: int, shipped: list[int], alpha: float, key: list[int], budget: int | None = None,
                release_index: int = 1) -> GateContext:
        ship = shipped[-1]

        def draw(version, items, rng):
            v = ship if version == "baseline" else cand
            return self.f[v, items, rng.integers(0, self.f.shape[2], size=len(items))]

        def suite(kind):
            rng = np.random.default_rng([*key, cand, 1 if kind == "fixed" else 2])
            if kind == "fixed":
                items = self.data.suite(shipped, rng)
                return Suite(items + self.n_hidden, np.zeros(len(items), dtype=bool))
            items = self.data.incidents(ship, rng)
            return Suite(items + self.n_hidden, np.ones(len(items), dtype=bool))

        from ..analysis.sequential import TRAFFIC
        return GateContext(draw=draw, languages=self.data.langs, traffic=TRAFFIC, language_of=self.language_of,
                           task_of=self.task_of, weight=self.weight,
                           suites={"fixed": lambda: suite("fixed"), "unfixed": lambda: suite("unfixed")}, alpha=alpha,
                           budget=budget, release_index=release_index, rng=np.random.default_rng([*key, cand, 3, tag(label)]))
