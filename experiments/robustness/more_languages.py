"""O7: what happens to G4's per-language test when more languages share a fixed budget.
Traffic: English 80%, the other L-1 languages share 20% equally; G4's floor rule q_l ∝ max(pi_l, 0.15);
n = 2,000 paired units; each language test is an exact one-sided McNemar test at 0.6 * alpha_1 / L with
alpha_1 = 0.025 (G4's single-decision split). Power to detect a regression of d points in one non-English
language is computed exactly: the number of discordant units is Binomial(n_l, r) with n_l = n * q_l (rounded),
and given N discordant units the candidate-only failures are Binomial(N, (r + d) / (2 r)).
r (the per-unit discordance rate) is taken from the bank: for every real release pair of every dataset and every
non-English language, r = mean over the language's items of p_a(1-p_b) + p_b(1-p_a) (truth pool); we report
power at the 25th, 50th and 75th percentile of r. Also: units per language and total paired units needed to
keep 80% power for a 5-point regression at the median r.
Writes results/robustness/O7_languages.csv and results/robustness/O7_discordance.csv."""
import numpy as np
import pandas as pd
from scipy.stats import binom

from replaygate.analysis.experiments import AnalysisConfig, _pairs
from replaygate.analysis.world import World
from replaygate.bank.store import Bank

DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
rows = []
for ds in DS:
    bank = Bank.load(f"data/banks/bank_{ds}.npz")
    bank.fill_missing(np.random.default_rng(cfg.seed))
    valid = bank.items["validated"].astype(object).ne(False).to_numpy()
    w = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
    for group in bank.groups:
        base, pairs = _pairs(w, group)
        for _, cand, _ in pairs:
            pa, pb = w.p_truth(base), w.p_truth(cand)
            disc = pa * (1 - pb) + pb * (1 - pa)
            for l, idx in w.lang_items.items():
                if l != "en":
                    rows.append({"dataset": ds, "group": group["name"], "cand": bank.configs[cand]["name"], "language": l,
                                 "r": float(w.lang_w[l] @ disc[idx])})
D = pd.DataFrame(rows).drop_duplicates(["dataset", "cand", "language", "group"])
D.to_csv("results/robustness/O7_discordance.csv", index=False)
rq = D.r.quantile([0.25, 0.5, 0.75]).to_dict()


def mcnemar_power(n_l, r, d, level):
    """Exact power of the one-sided McNemar test (reject if P(Bin(N, 1/2) >= n10) <= level)."""
    if d > r:
        return 1.0
    p1 = (r + d) / (2 * r)
    N = np.arange(n_l + 1)
    pN = binom.pmf(N, n_l, r)
    pw = 0.0
    for Nn, w_ in zip(N, pN):
        if w_ < 1e-12 or Nn == 0:
            continue
        k = np.arange(Nn + 1)
        crit = k[binom.sf(k - 1, Nn, 0.5) <= level]
        if len(crit):
            pw += w_ * binom.sf(crit[0] - 1, Nn, p1)
    return pw


def shares(L):
    pi = {"en": 0.8, **{f"l{j}": 0.2 / (L - 1) for j in range(1, L)}}
    q = {k: max(v, 0.15) for k, v in pi.items()}
    s = sum(q.values())
    return {k: v / s for k, v in q.items()}


a1 = 0.025
out = []
for L in (5, 10, 20, 40):
    q = shares(L)
    n_l = int(round(2000 * q["l1"]))
    level = 0.6 * a1 / L
    for qn, r in rq.items():
        for d in (0.02, 0.05, 0.10):
            out.append({"languages": L, "units_per_language": n_l, "share_en": q["en"], "level": level, "r_quantile": qn,
                        "r": r, "regression_points": 100 * d, "power": mcnemar_power(n_l, r, d, level)})
    # units per language for 80% power at d = 5 points, median r
    need = next(n for n in range(20, 20001, 10) if mcnemar_power(n, rq[0.5], 0.05, level) >= 0.8)
    out.append({"languages": L, "units_per_language": need, "share_en": q["en"], "level": level, "r_quantile": 0.5,
                "r": rq[0.5], "regression_points": 5.0, "power": np.nan, "needed_for_80": True,
                "total_units_needed": int(np.ceil(need / q["l1"]))})
O = pd.DataFrame(out)
O.to_csv("results/robustness/O7_languages.csv", index=False)
print(rq)
print(O.round(3).to_string())
