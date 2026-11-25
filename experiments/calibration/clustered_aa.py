"""A/A calibration of naive vs item-clustered gates with (a) one gate pool, (b) independently
collected pools (stored gate runs 2-4 vs fresh runs 12-14) and (c) two disjoint stored pools of one collection
(runs 2-4 vs 5-7). Our benchmark, configurations with complete fresh runs, 100 replicates each, single decision
(k = 1): G3 at alpha; G3L-corrected, language + recurrence and G4 at alpha_1 with G4's split and floor allocation.
Naive = the pre-specified tests (exact McNemar per language, unit-level z for the population); clustered =
replaygate.analysis.clustered. Writes results/calibration/clustered_aa.csv and clustered_aa_summary.csv."""
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from replaygate.analysis.clustered import clustered_component_pvalues, clustered_g3_pvalue  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig, _fixed_source  # noqa: E402
from replaygate.analysis.revision import component_pvalues, schedule_alpha, subset_decisions  # noqa: E402
from replaygate.analysis.suites import build_suite, fixed_incidents  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402
from replaygate.stats import mcnemar_pvalue_worse, wilson_interval  # noqa: E402

FRESH, GATE, OTHER = (12, 13, 14), (2, 3, 4), (5, 6, 7)
N_REP = 100
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(ROOT / "data/banks/bank_ours.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
names = [c["name"] for c in bank.configs]
iid = {k: i for i, k in enumerate(bank.items["item_id"])}
F = np.full((len(names), len(iid), 3), 255, dtype=np.uint8)
for db in sorted((ROOT / "data/raw").glob("fresh_ours*.sqlite")):
    for c, item, run, fail in sqlite3.connect(db).execute(
            "SELECT config, item_id, run, fail FROM runs WHERE temp > 0 AND run IN (12, 13, 14)"):
        if c in names and item in iid:
            F[names.index(c), iid[item], FRESH.index(run)] = fail
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
complete = [i for i in range(len(names)) if (F[i][valid] != 255).all()]
arm_cfg = {}
for c in complete:
    for arm, runs in (("independent_pools", None), ("other_stored_runs", OTHER)):
        x = world.f[c].copy()
        x[:, list(GATE)] = F[c][valid] if runs is None else world.f[c][:, list(runs)]
        arm_cfg[(c, arm)] = world.f.shape[0]
        world.f = np.concatenate([world.f, x[None]], axis=0)
    arm_cfg[(c, "same_pool")] = c
world._p_cache = {}
group_of = {}
for g in bank.groups:
    for m in [g["baseline"], *g["candidates"]]:
        group_of.setdefault(m, g)
a1 = schedule_alpha(cfg.alpha, 1)
L = len(world.langs)
rows = []
for c in complete:
    g = group_of[names[c]]
    for rep in range(N_REP):
        rng0 = np.random.default_rng([cfg.seed, 787, c, rep])
        suite = build_suite("replay_fixed", world, c, fixed_incidents(world, c, _fixed_source(world, g, c), cfg.n_prod, rng0),
                            cfg.suite_size, rng0)
        for arm in ("same_pool", "independent_pools", "other_stored_runs"):
            cand = arm_cfg[(c, arm)]
            for kind, fn in (("naive", component_pvalues), ("clustered", clustered_component_pvalues)):
                rng = np.random.default_rng([cfg.seed, 788, c, rep])      # same draws for both arms and both kinds
                pv = fn(world, rng, c, cand, suite, cfg.rep_n, cfg.min_share)
                dec = subset_decisions(pv, a1, L)
                for sub, name in (("lang", "G3L-corrected"), ("lang+rec", "lang+rec"), ("full", "G4")):
                    rows.append({"config": names[c], "rep": rep, "arm": arm, "kind": kind, "gate": name, "block": dec[sub]["block"]})
                rng = np.random.default_rng([cfg.seed, 789, c, rep])
                if kind == "naive":
                    it = world.sample_items(cfg.rep_n, rng)
                    bb, cc = world.draw(c, it, rng), world.draw(cand, it, rng)
                    p3 = mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum()))
                else:
                    p3 = clustered_g3_pvalue(world, rng, c, cand, cfg.rep_n)
                rows.append({"config": names[c], "rep": rep, "arm": arm, "kind": kind, "gate": "G3", "block": p3 <= cfg.alpha})
D = pd.DataFrame(rows)
D.to_csv(ROOT / "results/calibration/clustered_aa.csv", index=False)
S = []
for (gate, kind, arm), x in D.groupby(["gate", "kind", "arm"]):
    k, n = int(x.block.sum()), len(x)
    lo, hi = wilson_interval(k, n)
    S.append({"gate": gate, "kind": kind, "arm": arm, "aa_rate": k / n, "ci_low": lo, "ci_high": hi, "n": n,
              "level": cfg.alpha if gate == "G3" else a1})
S = pd.DataFrame(S)
S.to_csv(ROOT / "results/calibration/clustered_aa_summary.csv", index=False)
print(S.pivot_table(index=["gate", "kind"], columns="arm", values="aa_rate").round(4))
