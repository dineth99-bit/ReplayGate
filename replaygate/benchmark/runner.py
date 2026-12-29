"""Run gates on the tracks of the benchmark (CPU only, no model calls).

  decisions   unchanged pairs and transitions, for every combination of traffic mix and call budget in the
              configuration
  levels      the same decisions at other error levels, to compare gates whatever level a team prefers
  sequences   20 unchanged pairs in a row, with a constant error level and with an error budget spent over the
              sequence; and the two development histories, where each gate keeps its own last shipped version

Every function returns counts per transition and gate, which metrics.py turns into rates and intervals.
"""
from __future__ import annotations

import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from . import gates as _reference  # noqa: F401  (registers the reference gates)
from .api import Decision, make_gate
from .world import (DATASETS, EPS, EPS_LANG, History, Scenario, dataset_name, load_fresh_world, load_later_world, load_world, releases, suite_sources, tag,
                    traffic_mix, with_mix)

KINDS = ("unchanged", "release")


@dataclass
class Settings:
    gates: list
    datasets: tuple = DATASETS
    alpha: float = 0.05
    n_unchanged: int = 100         # replicates per configuration
    n_release: int = 100           # replicates per transition
    n_levels: int = 60             # replicates per transition and error level in the track that varies the level
    n_sequences: int = 200         # sequences of unchanged pairs per dataset, and replays per development history
    sequence_length: int = 20
    sequence_budget: int | None = 4000     # call budget of every decision in the sequence and history tracks
    seed: int = 0
    jobs: int = 0                  # processes; 0 = all cores but two
    grading: str = "primary"
    fresh_runs: bool = False       # our benchmark only: gates see runs that were collected separately
    later_runs: bool = False       # gates see 24 later runs per item (world.load_later_world)
    half: tuple | None = None      # gates see only one half of the questions (world.half_of_questions)
    returns: bool = False          # only transitions that go back to the earlier version, judged by a suite of its own bugs
    traffic: dict = field(default_factory=lambda: {"english-80": 0.80})
    eps: float = EPS               # a transition is harmful if it is worse by more than this overall
    eps_lang: float = EPS_LANG     # or by more than this in some language

    @property
    def workers(self) -> int:
        return self.jobs or max(1, (os.cpu_count() or 2) - 2)


def decide(gate, ctx) -> tuple[bool, str]:
    d = gate.decide(ctx)
    return (bool(d.block), d.reason) if isinstance(d, Decision) else (bool(d), "")


def _world(s: Settings, dataset: str):
    if s.fresh_runs:
        return load_fresh_world()
    return load_later_world(dataset) if s.later_runs else load_world(dataset, grading=s.grading, half=s.half)


def _decision_chunk(s: Settings, dataset: str, traffic: str, kind: str, index: int, budgets: tuple, specs: list,
                    alphas: tuple = ()) -> list[dict]:
    """All replicates of one transition (or one unchanged pair), at the level of the settings or at every level in
    `alphas`. A replicate draws the same suites, items and outcomes at every level."""
    world = _world(s, dataset)
    world, dataset = with_mix(world, traffic_mix(s.traffic[traffic])), dataset_name(dataset)
    rel = releases(world, kind)[index]
    gates = [make_gate(g) for g in specs]
    levels = {label: tuple(alphas if gate.uses_alpha else alphas[:1]) or (s.alpha,) for label, gate in gates}
    acc = {(label, b, a): [0, 0, 0] for label, _ in gates for b in budgets for a in levels[label]}   # blocks, calls, most calls
    n = s.n_levels if alphas else s.n_unchanged if kind == "unchanged" else s.n_release
    tests = checks = 0
    for rep in range(n):
        sc = Scenario(world, rel, [s.seed, tag(dataset), tag(traffic), KINDS.index(kind), index, rep], returns=s.returns)
        for b in budgets:
            for label, gate in gates:
                for level in levels[label]:
                    ctx = sc.context(label, level, b)
                    block, _ = decide(gate, ctx)
                    a = acc[(label, b, level)]
                    a[0] += block
                    a[1] += ctx.calls
                    a[2] = max(a[2], ctx.calls)
        tests += len(sc.suite("fixed"))
        checks += sc.setup_calls["fixed"]
    return [{"dataset": dataset, "traffic": traffic, "kind": kind, "group": world.bank.groups[rel.group]["name"],
             "pair": rel.name, "change": rel.mechanism, "gate": label, "budget": b, "alpha": level, "n": n, "blocks": a[0],
             "calls": a[1] / n, "max_calls": a[2], "suite_tests": tests / n, "suite_setup_calls": checks / n}
            for (label, b, level), a in acc.items()]


def _sequence_chunk(s: Settings, dataset: str, lo: int, hi: int, specs: list) -> list[dict]:
    """Sequences lo..hi-1 of unchanged pairs; every pair draws new disjoint run pools for its two arms."""
    world = with_mix(load_world(dataset, grading=s.grading), traffic_mix(next(iter(s.traffic.values()))))
    dataset = dataset_name(dataset)
    rel = releases(world, "unchanged")
    gates = [make_gate(g) for g in specs]
    rows = []
    for q in range(lo, hi):
        blocked = {}
        for k in range(1, s.sequence_length + 1):
            sc = Scenario(world, rel[q % len(rel)], [s.seed, tag(dataset), tag("sequence"), q, k])
            for label, gate in gates:
                for schedule, level in (("constant", s.alpha), ("spent", s.alpha / (k * (k + 1)))):
                    block, _ = decide(gate, sc.context(label, level, s.sequence_budget, k))
                    if block:
                        blocked.setdefault((label, schedule), k)
        rows += [{"dataset": dataset, "sequence": q, "gate": label, "schedule": sch, "first_block": blocked.get((label, sch), 0)}
                 for label, _ in gates for sch in ("constant", "spent")]
    return rows


def _history_chunk(s: Settings, model: str, spec, only_adopted: bool) -> list[dict]:
    h = History(model)
    label, gate = make_gate(spec)
    steps = [k for k in range(1, len(h.versions)) if not only_adopted or h.adopted[k]]
    rows = []
    for rep in range(s.n_sequences):
        shipped = [0]
        for i, cand in enumerate(steps, start=1):
            ctx = h.context(label, cand, shipped, s.alpha / (i * (i + 1)), [s.seed, tag(model), rep, int(only_adopted)],
                            s.sequence_budget, i)
            block, reason = decide(gate, ctx)
            d = h.data.delta(cand, shipped[-1])
            harmful = d["d_pop"] > s.eps or max(v for q, v in d.items() if q != "d_pop") > s.eps_lang
            rows.append({"model": model, "releases": "adopted" if only_adopted else "all", "gate": label, "rep": rep, "release": i,
                         "candidate": h.versions[cand], "against": h.versions[shipped[-1]], "block": block, "reason": reason,
                         "calls": ctx.calls, "harmful": harmful, **d})
            if not block:
                shipped.append(cand)
    return rows


def _pool(s: Settings, tasks: list, log) -> list[dict]:
    rows, t0 = [], time.time()
    if s.workers == 1:
        for fn, args in tasks:
            rows += fn(s, *args)
        return rows
    with ProcessPoolExecutor(max_workers=min(s.workers, len(tasks))) as ex:
        futures = [ex.submit(fn, s, *args) for fn, args in tasks]
        for i, f in enumerate(as_completed(futures), start=1):
            rows += f.result()
            if i % max(1, len(tasks) // 5) == 0:
                log(f"  {i}/{len(tasks)} parts, {time.time() - t0:.0f}s")
    return rows


def run_decisions(s: Settings, plan: list[dict], log=print) -> pd.DataFrame:
    """plan: list of {"traffic": name, "budgets": [None or calls, ...]}, with "alphas": [...] to vary the error level."""
    tasks = []
    for p in plan:
        for ds in s.datasets:
            w = _world(s, ds)
            for kind in KINDS:
                for i, r in enumerate(releases(w, kind)):
                    if s.returns and suite_sources(w, r, returns=True) == suite_sources(w, r):
                        continue
                    tasks.append((_decision_chunk, (ds, p["traffic"], kind, i, tuple(p["budgets"]), p.get("gates", s.gates),
                                                    tuple(p.get("alphas", ())))))
    d = pd.DataFrame(_pool(s, tasks, log))
    d = d if any("alphas" in p for p in plan) else d.drop(columns="alpha")
    by = [c for c in ("traffic", "dataset", "kind", "pair", "gate", "budget", "alpha") if c in d]
    return d.sort_values(by, na_position="first").reset_index(drop=True)


def run_sequences(s: Settings, specs=None, log=print) -> pd.DataFrame:
    specs, step = specs or s.gates, 10
    tasks = [(_sequence_chunk, (ds, lo, min(lo + step, s.n_sequences), specs)) for ds in s.datasets
             for lo in range(0, s.n_sequences, step)]
    return pd.DataFrame(_pool(s, tasks, log)).sort_values(["dataset", "gate", "schedule", "sequence"]).reset_index(drop=True)


def run_histories(s: Settings, specs=None, log=print) -> pd.DataFrame:
    tasks = [(_history_chunk, (m, g, adopted)) for m in ("qwen3", "llama31") for g in (specs or s.gates) for adopted in (False, True)]
    return pd.DataFrame(_pool(s, tasks, log)).sort_values(["model", "releases", "gate", "rep", "release"]).reset_index(drop=True)
