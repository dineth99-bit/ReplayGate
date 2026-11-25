"""Suite construction policies (equal sizes across policies).

replay          items that failed in production, in the language they failed in (unfixed)
replay_fixed    "fix the bug, then add the test": items that failed under an EARLIER release
                and enter the suite only after a verification run shows the current release
                passes them. Selection on passing: the mirror image of replay's selection bias.
amplified       Incident2Invariant families: other cases with the same invariant, same
                language as the incident, never selected on their own outcomes
random          traffic-weighted random items (no selection; control)
cross_rendered  each incident's CASE rendered in every language (same paraphrase)

Each suite item carries a stale outcome: the outcome recorded when it entered the suite
(1 for replayed incidents, 0 for verified fixes, one select-pool run of the baseline otherwise).
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .world import World

POLICIES = ["replay", "replay_fixed", "amplified", "random", "cross_rendered"]
TRANSFER_POLICIES = ["replay", "amplified", "random", "cross_rendered"]  # suites built from one incident source


@dataclass
class Suite:
    policy: str
    items: np.ndarray
    stale: np.ndarray

    def __len__(self) -> int:
        return len(self.items)


def incidents(world: World, base: int, n_prod: int, rng, language: str | None = None,
              new_vs: int | None = None) -> np.ndarray:
    """Unique items that failed in a production window. With new_vs, only failures that
    are NEW relative to config new_vs on the same queries (regression incidents)."""
    items, fails = world.production(base, n_prod, rng, language)
    if new_vs is not None:
        fails = fails & ~world.draw(new_vs, items, rng, "select")
    _, first = np.unique(items[fails], return_index=True)
    return items[fails][np.sort(first)]


def fixed_incidents(world: World, base: int, source: int, n_prod: int, rng, language: str | None = None) -> np.ndarray:
    """Incidents of an earlier release `source` that the current release `base` passes in a
    verification run (select pool): the tests a team adds after fixing the bugs."""
    inc = incidents(world, source, n_prod, rng, language)
    if len(inc) == 0:
        return inc
    return inc[~world.draw(base, inc, rng, "select")]


def _with_stale(world, base, items, rng, known_fail: np.ndarray | None = None) -> np.ndarray:
    stale = world.draw(base, items, rng, "select")
    if known_fail is not None:
        stale = stale | known_fail
    return stale


def build_suite(policy: str, world: World, base: int, inc: np.ndarray, size: int, rng,
                family_size: int = 5) -> Suite:
    inc = np.asarray(inc, dtype=np.int64)
    if policy == "replay":
        pick = inc if len(inc) <= size else rng.choice(inc, size=size, replace=False)
        return Suite(policy, pick, np.ones(len(pick), dtype=bool))

    if policy == "replay_fixed":  # `inc` must come from fixed_incidents(); recorded outcome = verified pass
        pick = inc if len(inc) <= size else rng.choice(inc, size=size, replace=False)
        return Suite(policy, pick, np.zeros(len(pick), dtype=bool))

    if policy == "amplified":
        chosen: list[int] = []
        seen: set[int] = set()
        for i in rng.permutation(inc):
            fam = world.by_inv_lang[(world.inv_of[i], world.langs[world.lang_of[i]])]
            fam = fam[world.case_of[fam] != world.case_of[i]]
            for j in rng.permutation(fam)[:family_size]:
                if int(j) not in seen:
                    seen.add(int(j))
                    chosen.append(int(j))
            if len(chosen) >= size:
                break
        items = np.array(chosen[:size], dtype=np.int64)
        return Suite(policy, items, _with_stale(world, base, items, rng))

    if policy == "random":
        draw = world.sample_items(size * 3, rng)
        _, first = np.unique(draw, return_index=True)
        items = draw[np.sort(first)][:size]
        return Suite(policy, items, _with_stale(world, base, items, rng))

    if policy == "cross_rendered":
        chosen, known = [], []
        seen = set()
        for i in rng.permutation(inc):
            sibs = world.by_case[world.case_of[i]]
            sibs = sibs[world.para_of[sibs] == world.para_of[i]]
            for j in sibs:
                if int(j) not in seen:
                    seen.add(int(j))
                    chosen.append(int(j))
                    known.append(int(j) == int(i))
            if len(chosen) >= size:
                break
        items = np.array(chosen[:size], dtype=np.int64)
        return Suite(policy, items, _with_stale(world, base, items, rng, np.array(known[:size], dtype=bool)))

    if policy == "cross_rendered_fixed":  # `inc` from fixed_incidents(); every rendering verified as a pass
        chosen, seen = [], set()
        for i in rng.permutation(inc):
            sibs = world.by_case[world.case_of[i]]
            sibs = np.array([j for j in sibs[world.para_of[sibs] == world.para_of[i]] if int(j) not in seen],
                            dtype=np.int64)
            if len(sibs) == 0:
                continue
            for j in sibs[~world.draw(base, sibs, rng, "select")]:
                seen.add(int(j))
                chosen.append(int(j))
            if len(chosen) >= size:
                break
        items = np.array(chosen[:size], dtype=np.int64)
        return Suite(policy, items, np.zeros(len(items), dtype=bool))

    raise ValueError(policy)


def cross_rendered_into(world: World, base: int, inc: np.ndarray, language: str, size: int, rng,
                        verify: bool = False) -> Suite:
    """The incidents' cases rendered in ONE target language (for the language transfer matrix).
    verify=True (cross_rendered_fixed): keep a rendering only if the baseline passes it in a
    verification run (select pool), as replay_fixed does; its recorded outcome is then a pass."""
    chosen = []
    for i in rng.permutation(np.asarray(inc, dtype=np.int64)):
        sibs = world.by_case[world.case_of[i]]
        sibs = sibs[(world.lang_of[sibs] == world.langs.index(language)) & (world.para_of[sibs] == world.para_of[i])]
        if verify and len(sibs):
            sibs = sibs[~world.draw(base, sibs, rng, "select")]
        chosen.extend(int(j) for j in sibs)
        if len(chosen) >= size:
            break
    items = np.array(chosen[:size], dtype=np.int64)
    if verify:
        return Suite("cross_rendered_fixed", items, np.zeros(len(items), dtype=bool))
    return Suite("cross_rendered", items, _with_stale(world, base, items, rng))
