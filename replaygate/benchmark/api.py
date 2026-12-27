"""The interface between a release gate and the benchmark.

A gate answers one question: given a baseline that is deployed and a candidate that may replace it, block the
candidate or let it ship? It never touches the outcome bank. It gets a GateContext, which offers exactly what a team
would have in practice:

  - the test items (language, task, traffic weight), but not how often any model fails them;
  - replay suites built from earlier incidents, with the outcome recorded when each test was added;
  - run(version, items): run one version on some items and see which answers are wrong. Every item run is one model
    call. The harness counts the calls, so a gate cannot under-report its cost;
  - the error level alpha it has to respect for this decision, and optionally a hard limit on calls.

The true effect of a release, the runs reserved for estimating it and the identity of the models are not available
through the context. A gate that asks for more calls than the budget allows raises BudgetExceeded.

A new gate is a class with a name and a decide method:

    from replaygate.benchmark import Gate

    class MyGate(Gate):
        name = "my-gate"

        def decide(self, ctx):
            items = ctx.sample(ctx.pairs_left(default=500))      # traffic-weighted test items
            base, cand = ctx.run_pair(items)                     # True = wrong answer; two calls per item
            return cand.mean() - base.mean() > 0.02              # True = block the release
"""
from __future__ import annotations

import importlib
import importlib.util
import inspect
import sys
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

import numpy as np


class BudgetExceeded(RuntimeError):
    """The gate asked for more model calls than the budget of this decision allows."""


@dataclass(frozen=True)
class Suite:
    """A replay suite. items: item ids; recorded: True where the test failed when it was added to the suite."""
    items: np.ndarray
    recorded: np.ndarray

    def __len__(self) -> int:
        return len(self.items)


@dataclass(frozen=True)
class Decision:
    """block: keep the baseline and reject the candidate. reason: free text for your own checks; it is not stored."""
    block: bool
    reason: str = ""


class GateContext:
    """Everything a gate may know and do for one release decision (see the module docstring)."""

    def __init__(self, *, draw, languages, traffic, language_of, task_of, weight, suites, alpha, budget=None,
                 release_index=1, rng=None):
        self._draw = draw
        self.languages = tuple(languages)
        self.traffic = dict(traffic)
        self._language_of = np.asarray(language_of)
        self._task_of = np.asarray(task_of)
        self._weight = np.asarray(weight, dtype=float)
        self._suites = suites
        self.alpha = float(alpha)
        self.budget = None if budget is None else int(budget)
        self.release_index = int(release_index)
        self.rng = np.random.default_rng() if rng is None else rng
        self.calls = 0
        self._pool: dict = {}

    # ------------------------------------------------------------------ what a gate may know
    def suite(self, kind: str = "fixed") -> Suite:
        """'fixed': incidents of an earlier release that the baseline passed when they were verified.
        'unfixed': incidents of the baseline as they occurred, so every recorded outcome is a failure."""
        s = self._suites[kind]
        return s() if callable(s) else s

    def language_of(self, items) -> np.ndarray:
        """Position in `languages` (0, 1, ...) for each item."""
        return self._language_of[np.asarray(items)]

    def task_of(self, items) -> np.ndarray:
        return self._task_of[np.asarray(items)]

    def items(self, language: str | int | None = None) -> np.ndarray:
        """All test items that can be sampled (of one language, given by its code or its position in `languages`)."""
        return self._items_and_p(language)[0]

    def weight(self, items) -> np.ndarray:
        """Traffic weight of each item; the weights of all items that can be sampled sum to 1."""
        return self._weight[np.asarray(items)]

    # ------------------------------------------------------------------ what a gate may do
    def sample(self, n: int, language: str | int | None = None, exclude=None) -> np.ndarray:
        """n test items drawn with replacement by traffic weight (within one language, if given by its code or its
        position in `languages`). Free: only running a model costs calls. Items can repeat, and the bank holds few runs per
        item, so repeated units are not independent evidence: use a test that clusters by item (tools.clustered_test).
        exclude: items to leave out, for example those that an earlier stage of the gate has tested. If no item is left,
        the sample is empty."""
        ids, p = self._items_and_p(language)
        if exclude is not None:
            keep = ~np.isin(ids, np.asarray(exclude))
            if not keep.any():
                return ids[:0]
            ids, p = ids[keep], p[keep] / p[keep].sum()
        return ids[self.rng.choice(len(ids), size=int(n), p=p)]

    def run(self, version: str, items) -> np.ndarray:
        """Run 'baseline' or 'candidate' once on each item. Returns True where the answer is wrong. A run is one of the
        two or three stored gate runs of the item, drawn at random, so a second request can return the same run again."""
        if version not in ("baseline", "candidate"):
            raise ValueError(f"version must be 'baseline' or 'candidate', got {version!r}")
        items = np.asarray(items, dtype=np.int64)
        if self.budget is not None and self.calls + len(items) > self.budget:
            raise BudgetExceeded(f"{self.calls + len(items)} calls requested, budget is {self.budget}")
        self.calls += len(items)
        return self._draw(version, items, self.rng)

    def run_pair(self, items) -> tuple[np.ndarray, np.ndarray]:
        """(baseline, candidate) outcomes on the same items: two calls per item."""
        return self.run("baseline", items), self.run("candidate", items)

    @property
    def calls_left(self) -> float:
        return float("inf") if self.budget is None else self.budget - self.calls

    def pairs_left(self, default: int) -> int:
        """Paired units the remaining budget pays for, or `default` if the decision has no budget."""
        return int(default) if self.budget is None else int(self.calls_left // 2)

    # ------------------------------------------------------------------ internals
    def _items_and_p(self, language):
        if language not in self._pool:
            w = self._weight
            m = w > 0
            if language is not None:
                if language not in (self.languages if isinstance(language, str) else range(len(self.languages))):
                    raise ValueError(f"no language {language!r}; this dataset has {', '.join(self.languages)}")
                m = m & (self._language_of == (self.languages.index(language) if isinstance(language, str) else language))
            ids = np.flatnonzero(m)
            self._pool[language] = (ids, w[ids] / w[ids].sum())
        return self._pool[language]


class Gate(ABC):
    """Base class of every gate. `name` identifies it in configurations and result tables. Set uses_alpha = False for a
    rule that ignores ctx.alpha; the track that varies the error level then runs it only once."""
    name: str = ""
    family: str = "custom"
    uses_alpha: bool = True

    @abstractmethod
    def decide(self, ctx: GateContext) -> bool | Decision:
        """Return True (or Decision(True, reason)) to block the candidate."""


REGISTRY: dict[str, type[Gate]] = {}


def register(cls: type[Gate]) -> type[Gate]:
    """Class decorator: make a gate available by name in configurations and on the command line."""
    if not cls.name:
        raise ValueError(f"{cls.__name__} needs a name")
    if cls.name in REGISTRY and REGISTRY[cls.name] is not cls:
        raise ValueError(f"a gate named {cls.name!r} is already registered")
    REGISTRY[cls.name] = cls
    return cls


def make_gate(spec: str | dict) -> tuple[str, Gate]:
    """(label, gate) from a configuration entry.

    spec: a registered name ("replay"), a class in a file ("path/to/my_gate.py:MyGate") or in a module
    ("package.module:MyGate"), or a dict {"gate": <one of these>, "label": <name in tables>, "params": {...}}."""
    entry = {"gate": spec} if isinstance(spec, str) else dict(spec)
    where, params = entry["gate"], entry.get("params", {})
    if where in REGISTRY:
        cls = REGISTRY[where]
    elif ":" in where:
        cls = _load_class(*where.rsplit(":", 1))
    else:
        raise KeyError(f"unknown gate {where!r}; registered gates: {', '.join(sorted(REGISTRY))}. "
                       "Use path/to/file.py:ClassName for your own gate.")
    gate = cls(**params)
    return entry.get("label") or gate.name or cls.__name__, gate


def _load_class(where: str, name: str) -> type[Gate]:
    if where.endswith(".py"):
        path = Path(where).resolve()
        mod_name = f"_replaygate_user_{path.stem}"
        if mod_name in sys.modules and getattr(sys.modules[mod_name], "__file__", None) == str(path):
            module = sys.modules[mod_name]
        else:
            spec = importlib.util.spec_from_file_location(mod_name, path)
            if spec is None or not path.exists():
                raise FileNotFoundError(f"no gate file at {path}")
            module = importlib.util.module_from_spec(spec)
            sys.modules[mod_name] = module
            spec.loader.exec_module(module)
    else:
        module = importlib.import_module(where)
    cls = getattr(module, name, None)
    if not (inspect.isclass(cls) and issubclass(cls, Gate)):
        raise TypeError(f"{where}:{name} is not a subclass of replaygate.benchmark.Gate")
    return cls
