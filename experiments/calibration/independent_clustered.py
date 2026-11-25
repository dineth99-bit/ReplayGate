"""A/A calibration with GENUINELY independently collected runs, unit-level vs item-clustered.
Our benchmark, configurations with complete fresh runs (E1: runs 12-14, new seeds, collected days later on the same
engine and flags). Arm B always draws from the fresh runs; arm A draws from stored runs of the same configuration,
either the fixed stored gate pool (runs 2-4; one pool pair per configuration) or three stored non-select runs chosen at
random in every replicate (stored arm resampled, which averages over pool realisations on one side). 100 replicates per
configuration, single decision: G2 fixed replay and G3 at alpha, G3L-corrected, language + recurrence and G4 at alpha_1.
Writes results/calibration/independent_clustered.csv and independent_clustered_summary.csv."""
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

FRESH, GATE = (12, 13, 14), (2, 3, 4)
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
free = np.setdiff1d(np.arange(world.f.shape[2]), world.pools.select)
C0 = world.f.shape[0]
world.f = np.concatenate([world.f, np.zeros((2,) + world.f.shape[1:], dtype=world.f.dtype)], axis=0)
sa, sb = C0, C0 + 1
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
        rng0 = np.random.default_rng([cfg.seed, 821, c, rep])
        for variant in ("fixed stored pool", "stored arm resampled"):
            stored = list(GATE) if variant == "fixed stored pool" else list(rng0.permutation(free)[:3])
            world.f[sa] = world.f[c]
            world.f[sb] = world.f[c]
            world.f[sa][:, list(GATE)] = world.f[c][:, stored]
            world.f[sb][:, list(GATE)] = F[c][valid]
            world._p_cache = {}
            suite = build_suite("replay_fixed", world, sa, fixed_incidents(world, sa, _fixed_source(world, g, c), cfg.n_prod,
                                                                        np.random.default_rng([cfg.seed, 822, c, rep])),
                                cfg.suite_size, np.random.default_rng([cfg.seed, 823, c, rep]))
            r = np.random.default_rng([cfg.seed, 824, c, rep])
            bb, cc = world.draw(sa, suite.items, r), world.draw(sb, suite.items, r)
            g2 = mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum())) <= cfg.alpha
            for kind, fn in (("unit-level", component_pvalues), ("item-clustered", clustered_component_pvalues)):
                dec = subset_decisions(fn(world, np.random.default_rng([cfg.seed, 825, c, rep]), sa, sb, suite, cfg.rep_n,
                                          cfg.min_share), a1, L)
                r3 = np.random.default_rng([cfg.seed, 826, c, rep])
                if kind == "unit-level":
                    it = world.sample_items(cfg.rep_n, r3)
                    b3, c3 = world.draw(sa, it, r3), world.draw(sb, it, r3)
                    p3 = mcnemar_pvalue_worse(int((c3 & ~b3).sum()), int((~c3 & b3).sum()))
                else:
                    p3 = clustered_g3_pvalue(world, r3, sa, sb, cfg.rep_n)
                base = {"config": names[c], "rep": rep, "variant": variant, "kind": kind}
                rows += [{**base, "gate": "G2 fixed", "block": g2}, {**base, "gate": "G3", "block": p3 <= cfg.alpha}]
                rows += [{**base, "gate": n, "block": dec[s]["block"]} for s, n in (("lang", "G3L-corrected"), ("lang+rec", "lang+rec"), ("full", "G4"))]
D = pd.DataFrame(rows)
D.to_csv(ROOT / "results/calibration/independent_clustered.csv", index=False)
S = []
for (gate, variant, kind), x in D.groupby(["gate", "variant", "kind"]):
    k, n = int(x.block.sum()), len(x)
    lo, hi = wilson_interval(k, n)
    S.append({"gate": gate, "variant": variant, "kind": kind, "aa_rate": k / n, "ci_low": lo, "ci_high": hi, "n": n,
              "configs": x.config.nunique(), "level": cfg.alpha if gate in ("G2 fixed", "G3") else a1})
S = pd.DataFrame(S)
S.to_csv(ROOT / "results/calibration/independent_clustered_summary.csv", index=False)
print(S.pivot_table(index=["gate", "kind"], columns="variant", values="aa_rate").round(4))
