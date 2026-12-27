"""From decision counts to benchmark scores.

Scores of a gate (a rate over replicates, averaged over transitions):

  false_block       unchanged pairs that are blocked. A gate is valid unless this rate is shown to exceed the error level alpha.
  shipped_harm      harmful transitions that ship. Harmful: worse by more than eps overall or eps_lang in some language.
  blocked_harmless  harmless transitions that are blocked: pairs of different versions that are not harmful
  decision_error    the mean of the last two (the balanced error rate): how often a decision on a transition is wrong if
                    harmful and harmless transitions are equally likely. Valid gates are ranked by it.
  decision_error_certified  the same over the transitions whose class is certain: at least one change is a certified
                    regression, or all changes are certified absences (data/benchmark/labels.csv)
  mixup_harmless    how often a gate finds more evidence against a harmless transition than against a harmful one: the area
                    over the curve of blocked harmful against blocked harmless transitions when the error level varies
                    (1 - AUC, 0.5 = coin flip). mixup_unchanged: the same for an unchanged model.
  miss_nonen        regressions in a non-English language that ship, averaged over languages
  miss_worst        the same for the language where the gate misses most
  miss_certified    miss_nonen over the regressions whose 95% interval lies above the threshold
  shipped_hidden    transitions with hidden harm that ship: a non-English language gets worse, and neither the
                    traffic-weighted average nor English does. shipped_hidden_certified: where that language is a
                    certified regression.
  calls             model calls per decision, counted by the harness

Intervals: Wilson for false_block; for the others a bootstrap over candidate configurations, because the same
configuration appears in several datasets. All gates share the bootstrap draws, so differences between gates are paired.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from ..stats import wilson_interval
from .world import DATASETS, EPS, EPS_LANG, ROOT, release_table, traffic_mix

LANGS = ("en", "es", "zh", "hi", "sw")
SCORES = ("decision_error", "shipped_harm", "blocked_harmless", "decision_error_certified", "miss_nonen", "miss_worst",
          "miss_certified", "shipped_hidden", "shipped_hidden_certified")
KEY = ["traffic", "gate", "budget"]


def load_labels(datasets=DATASETS, traffic=0.80, grading: str = "primary", root: str = str(ROOT)) -> pd.DataFrame:
    """Changes of every transition under a traffic mix, estimated from the reference runs, with the certified class of each
    language label (columns c_<language>: regression, absence or uncertain)."""
    t = release_table(datasets, traffic_mix(traffic), root, grading)
    cert = pd.read_csv(Path(root) / "data" / "benchmark" / "labels.csv")
    wide = cert.pivot_table(index=["dataset", "pair"], columns="quantity", values="class", aggfunc="first").reset_index()
    wide = wide.rename(columns={f"d_{l}": f"c_{l}" for l in LANGS} | {"d_pop": "c_pop"})
    return t.merge(wide, on=["dataset", "pair"], how="left")


def languages(lab: pd.DataFrame) -> list[str]:
    """The languages of a label table, in the order of LANGS and then of the table."""
    have = [c[2:] for c in lab.columns if c.startswith("d_") and c != "d_pop"]
    return [l for l in LANGS if l in have] + [l for l in have if l not in LANGS]


def _masks(lab: pd.DataFrame, eps: float, eps_lang: float) -> dict:
    langs = languages(lab)
    d = {l: lab[f"d_{l}"].to_numpy(float) for l in langs}
    worse = {l: np.nan_to_num(v, nan=-1.0) > eps_lang for l, v in d.items()}
    cert = {l: (lab[f"c_{l}"] == "regression").to_numpy() if f"c_{l}" in lab else np.zeros(len(lab), bool) for l in langs}
    overall = lab["d_pop"].to_numpy(float) > eps
    harmful = overall | np.any(list(worse.values()), axis=0)
    hidden = harmful & ~overall & ~worse.get("en", np.zeros(len(lab), bool))
    classes = [(lab[f"c_{q}"], lab[f"d_{q}"].notna()) for q in ("pop", *langs) if f"c_{q}" in lab]
    regression = np.any([(c == "regression") & has for c, has in classes], axis=0) if classes else np.zeros(len(lab), bool)
    absence = np.all([(c == "absence") | ~has for c, has in classes], axis=0) if classes else np.zeros(len(lab), bool)
    return {"harmful": harmful, "worse": worse, "certified": cert, "hidden": hidden,
            "hidden_certified": hidden & np.any([v for l, v in cert.items() if l != "en"], axis=0),
            "harmful_certified": harmful & regression, "harmless_certified": ~harmful & absence}


def harmful(lab: pd.DataFrame, eps: float = EPS, eps_lang: float = EPS_LANG) -> np.ndarray:
    """True for every transition that is worse by more than eps overall or by more than eps_lang in some language."""
    return _masks(lab, eps, eps_lang)["harmful"]


class Scorer:
    """Scores for one label table. weights: bootstrap counts of each candidate configuration (first row = all ones)."""

    def __init__(self, labels: pd.DataFrame, eps: float = EPS, eps_lang: float = EPS_LANG, n_boot: int = 2000, seed: int = 0):
        self.lab = labels.reset_index(drop=True)
        self.index = pd.MultiIndex.from_frame(self.lab[["dataset", "pair"]])
        self.m = _masks(self.lab, eps, eps_lang)
        cl = self.lab["candidate"].to_numpy()
        ids, inv = np.unique(cl, return_inverse=True)
        rng = np.random.default_rng(seed)
        pick = rng.integers(0, len(ids), size=(n_boot, len(ids)))
        cnt = np.stack([np.bincount(p, minlength=len(ids)) for p in pick]) if n_boot else np.zeros((0, len(ids)))
        self.w = np.vstack([np.ones(len(cl)), cnt[:, inv]])

    def _rate(self, x: np.ndarray, mask: np.ndarray) -> np.ndarray:
        if not mask.any():
            return np.full(len(self.w), np.nan)
        w = self.w[:, mask]
        tot = w.sum(axis=1)
        return np.divide(w @ x[mask], tot, out=np.full(len(w), np.nan), where=tot > 0)

    def draws(self, block: np.ndarray) -> dict[str, np.ndarray]:
        """block: block rate of each transition. Returns score -> array (estimate first, then bootstrap draws)."""
        ship = 1.0 - np.asarray(block, float)
        harm, harmless = self._rate(ship, self.m["harmful"]), self._rate(1.0 - ship, ~self.m["harmful"])
        non_en = [l for l in self.m["worse"] if l != "en"]
        per = np.stack([self._rate(ship, self.m["worse"][l]) for l in non_en])
        cer = np.stack([self._rate(ship, self.m["certified"][l]) for l in non_en])
        with np.errstate(all="ignore"):
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                return {"decision_error": (harm + harmless) / 2, "shipped_harm": harm, "blocked_harmless": harmless,
                        "decision_error_certified": (self._rate(ship, self.m["harmful_certified"])
                                                     + self._rate(1.0 - ship, self.m["harmless_certified"])) / 2,
                        "miss_nonen": np.nanmean(per, axis=0),
                        "miss_worst": np.nanmax(per, axis=0), "miss_certified": np.nanmean(cer, axis=0),
                        "shipped_hidden": self._rate(ship, self.m["hidden"]),
                        "shipped_hidden_certified": self._rate(ship, self.m["hidden_certified"]),
                        **{f"miss_{l}": per[i] for i, l in enumerate(non_en)}}

    def align(self, x: pd.DataFrame) -> np.ndarray:
        r = x.set_index(["dataset", "pair"])
        return (r["blocks"] / r["n"]).reindex(self.index).to_numpy(float)


def interval(draws: np.ndarray) -> tuple[float, float]:
    d = draws[1:][~np.isnan(draws[1:])]
    return (float(np.quantile(d, 0.025)), float(np.quantile(d, 0.975))) if len(d) else (np.nan, np.nan)


def score_table(dec: pd.DataFrame, labels: dict[str, pd.DataFrame], eps: float = EPS, eps_lang: float = EPS_LANG,
                n_boot: int = 2000, seed: int = 0) -> pd.DataFrame:
    """One row per traffic mix, gate and budget. labels: traffic name -> label table."""
    rows = []
    for tr, d in dec.groupby("traffic", sort=False):
        lab = labels[tr][labels[tr]["dataset"].isin(d["dataset"].unique())]
        sc = Scorer(lab, eps, eps_lang, n_boot, seed)
        d = d.assign(budget=d["budget"].astype(float).fillna(0))
        for (gate, b), x in d.groupby(["gate", "budget"], sort=False):
            aa, real = x[x["kind"] == "unchanged"], x[x["kind"] == "release"]
            k, n = int(aa["blocks"].sum()), int(aa["n"].sum())
            lo, hi = wilson_interval(k, n)
            row = {"traffic": tr, "gate": gate, "budget": np.nan if b == 0 else int(b), "false_block": k / n if n else np.nan,
                   "false_block_lo": lo, "false_block_hi": hi}
            for name, dr in sc.draws(sc.align(real)).items():
                row[name], (row[f"{name}_lo"], row[f"{name}_hi"]) = float(dr[0]), interval(dr)
            row.update({"calls": float(real["calls"].mean()), "max_calls": int(real["max_calls"].max()),
                        "n_unchanged": n, "n_releases": len(real), "replicates": int(real["n"].iloc[0])})
            rows.append(row)
    return pd.DataFrame(rows)


def differences(dec: pd.DataFrame, labels: pd.DataFrame, pairs: list, eps: float = EPS, eps_lang: float = EPS_LANG,
                n_boot: int = 2000, seed: int = 0) -> pd.DataFrame:
    """Paired differences first - second, with bootstrap intervals.

    dec: the rows of decisions.csv of one traffic mix. labels: load_labels(datasets, traffic) for the same mix.
    pairs: list of ((gate, budget or None), (gate, budget or None))."""
    d = dec[dec["kind"] == "release"].assign(budget=lambda x: x["budget"].astype(float).fillna(0))
    sc = Scorer(labels[labels["dataset"].isin(d["dataset"].unique())], eps, eps_lang, n_boot, seed)
    seen: dict = {}

    def get(g, b):
        if (g, b) not in seen:
            seen[(g, b)] = sc.draws(sc.align(d[(d["gate"] == g) & (d["budget"] == (b or 0))]))
        return seen[(g, b)]

    rows = []
    for (g1, b1), (g2, b2) in pairs:
        a, b = get(g1, b1), get(g2, b2)
        for s in SCORES:
            lo, hi = interval(a[s] - b[s])
            rows.append({"first": g1, "first_budget": b1, "second": g2, "second_budget": b2, "score": s,
                         "diff": float(a[s][0] - b[s][0]), "lo": lo, "hi": hi})
    return pd.DataFrame(rows)


def _area(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Area under y (harmful transitions that ship) against x (other transitions that are blocked) in every row, over the error
    levels in the columns and the two trivial gates that always ship (0, 1) and always block (1, 0)."""
    x, y = np.maximum.accumulate(x, axis=1), np.minimum.accumulate(y, axis=1)
    one, zero = np.ones((len(x), 1)), np.zeros((len(x), 1))
    x, y = np.hstack([zero, x, one]), np.hstack([one, y, zero])
    return ((x[:, 1:] - x[:, :-1]) * (y[:, 1:] + y[:, :-1]) / 2).sum(axis=1)


def level_tables(dec: pd.DataFrame, labels: pd.DataFrame, eps: float = EPS, eps_lang: float = EPS_LANG, n_boot: int = 2000,
                 seed: int = 0) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(tradeoff, separation). tradeoff: the error rates of every gate at every budget and error level.
    separation: mixup_harmless and mixup_unchanged of every gate and budget, over all error levels."""
    sc = Scorer(labels[labels["dataset"].isin(dec["dataset"].unique())], eps, eps_lang, n_boot, seed)
    curve, sep = [], []
    for (gate, b), x in dec.groupby(["gate", "budget"], sort=False):
        ship, harmless, same = [], [], []
        for a, y in x.groupby("alpha"):
            d, aa = sc.draws(sc.align(y[y["kind"] == "release"])), y[y["kind"] == "unchanged"]
            ship.append(d["shipped_harm"])
            harmless.append(d["blocked_harmless"])
            same.append(np.full(len(ship[-1]), aa["blocks"].sum() / aa["n"].sum()))
            curve.append({"gate": gate, "budget": b, "alpha": a, "shipped_harm": ship[-1][0], "blocked_harmless": harmless[-1][0],
                          "false_block": same[-1][0]})
        row = {"gate": gate, "budget": b}
        for name, other in (("mixup_harmless", harmless), ("mixup_unchanged", same)):
            v = _area(np.stack(other, axis=1), np.stack(ship, axis=1))
            row[name], (row[f"{name}_lo"], row[f"{name}_hi"]) = float(v[0]), interval(v)
        sep.append(row)
    return pd.DataFrame(curve), pd.DataFrame(sep)


def sequence_table(seq: pd.DataFrame) -> pd.DataFrame:
    """Chance that at least one of the unchanged pairs in a sequence is blocked."""
    rows = []
    for (gate, sch), x in seq.groupby(["gate", "schedule"], sort=False):
        k, n = int((x["first_block"] > 0).sum()), len(x)
        lo, hi = wilson_interval(k, n)
        per = x.groupby("dataset")["first_block"].apply(lambda v: float((v > 0).mean()))
        rows.append({"gate": gate, "schedule": sch, "any_false_block": k / n, "lo": lo, "hi": hi, "sequences": n,
                     "lowest_dataset": per.min(), "highest_dataset": per.max()})
    return pd.DataFrame(rows)


def history_table(h: pd.DataFrame) -> pd.DataFrame:
    """Per development history and gate: harmful transitions shipped per sequence, harmless ones blocked, calls."""
    h = h.assign(shipped_harm=h["harmful"] & ~h["block"], blocked_harmless=h["block"] & ~h["harmful"])
    per = h.groupby(["model", "releases", "gate", "rep"], sort=False).agg(
        shipped_harm=("shipped_harm", "sum"), blocked_harmless=("blocked_harmless", "sum"), ships=("block", lambda b: int((~b).sum())),
        calls=("calls", "mean")).reset_index()
    return per.groupby(["model", "releases", "gate"], sort=False)[["shipped_harm", "blocked_harmless", "ships", "calls"]].mean().reset_index()
