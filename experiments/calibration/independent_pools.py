"""Collection variability: A/A comparisons whose two arms come from INDEPENDENTLY collected runs, against
the usual A/A whose arms both draw from one pool. Our benchmark, configurations with complete fresh runs (E1, runs
12-14, new seeds, collected days later on the same engine and flags). For each configuration c, a copy c' has c's
stored runs except that its gate pool (stored runs 2-4) is replaced by c's fresh runs; truth and select pools are
identical, so (c, c') is an exact A/A in truth. Per configuration, 100 replicates (k = 1, one fixed suite each, the
configuration's group source as in the main analysis): G2 fixed replay, G3, G3L (uncorrected), G3L-corrected, G4,
on (c, c) [same pool], (c, c') [independent pools: fresh collection] and (c, c'') [control: the candidate's gate pool
is three OTHER stored runs of the same collection, 5-7], with the same random streams for all arms. The control
separates collection-to-collection variation from the finiteness of a three-run gate pool.
Writes results/calibration/independent_pools.csv (per replicate) and results/calibration/independent_pools_summary.csv."""
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from replaygate.analysis.experiments import AnalysisConfig, _fixed_source  # noqa: E402
from replaygate.analysis.gates import FreshReplay, PerLanguageNaive, Representative, Stratified  # noqa: E402
from replaygate.analysis.revision import G3LCorrected  # noqa: E402
from replaygate.analysis.suites import build_suite, fixed_incidents  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402
from replaygate.stats import wilson_interval  # noqa: E402

FRESH, GATE, OTHER_STORED = (12, 13, 14), (2, 3, 4), (5, 6, 7)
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
assert list(world.pools.gate) == list(GATE)
complete = [i for i in range(len(names)) if (F[i][valid] != 255).all()]
copies, controls = {}, {}
for c in complete:
    x = world.f[c].copy()
    x[:, list(GATE)] = F[c][valid]
    copies[c] = world.f.shape[0]
    world.f = np.concatenate([world.f, x[None]], axis=0)
    y = world.f[c].copy()                       # control: other stored runs of the same collection (5-7)
    y[:, list(GATE)] = world.f[c][:, list(OTHER_STORED)]
    controls[c] = world.f.shape[0]
    world.f = np.concatenate([world.f, y[None]], axis=0)
world._p_cache = {}
group_of = {}
for g in bank.groups:
    for m in [g["baseline"], *g["candidates"]]:
        group_of.setdefault(m, g)
gates = [FreshReplay(cfg.alpha), Representative(cfg.alpha, cfg.rep_n), PerLanguageNaive(cfg.alpha, cfg.rep_n, cfg.min_share),
         G3LCorrected(cfg.alpha, cfg.rep_n),
         Stratified(cfg.alpha, True, cfg.rep_n, cfg.min_share, cfg.rec_share, cfg.over_share, test="fixed")]
rows = []
for c in complete:
    g = group_of[names[c]]
    for rep in range(N_REP):
        rng0 = np.random.default_rng([cfg.seed, 777, c, rep])
        suite = build_suite("replay_fixed", world, c, fixed_incidents(world, c, _fixed_source(world, g, c), cfg.n_prod, rng0),
                            cfg.suite_size, rng0)
        for arm, cand in (("same_pool", c), ("independent_pools", copies[c]), ("other_stored_runs", controls[c])):
            rng = np.random.default_rng([cfg.seed, 778, c, rep])     # same stream for both arms
            for gate in gates:
                res = gate.decide(world, rng, c, cand, suite, k=1)
                rows.append({"config": names[c], "rep": rep, "arm": arm, "gate": gate.name, "block": bool(res.block)})
D = pd.DataFrame(rows)
D.to_csv(ROOT / "results/calibration/independent_pools.csv", index=False)
S = []
for (gate, arm), x in D.groupby(["gate", "arm"]):
    k, n = int(x.block.sum()), len(x)
    lo, hi = wilson_interval(k, n)
    S.append({"gate": gate, "arm": arm, "aa_rate": k / n, "ci_low": lo, "ci_high": hi, "n": n, "configs": x.config.nunique()})
S = pd.DataFrame(S)
# paired difference (independent - same) with a bootstrap over configurations
rng = np.random.default_rng(0)
cfgs = D.config.unique()
for gate in D.gate.unique():
    per = D[D.gate == gate].groupby(["config", "arm"]).block.mean().unstack()
    for name, a, b in (("indep_minus_same", "independent_pools", "same_pool"),
                       ("control_minus_same", "other_stored_runs", "same_pool"),
                       ("indep_minus_control", "independent_pools", "other_stored_runs")):
        diff = per[a] - per[b]
        draws = [diff.loc[rng.choice(cfgs, len(cfgs))].mean() for _ in range(2000)]
        S.loc[S.gate == gate, name] = diff.mean()
        S.loc[S.gate == gate, name + "_lo"] = np.quantile(draws, 0.025)
        S.loc[S.gate == gate, name + "_hi"] = np.quantile(draws, 0.975)
S.to_csv(ROOT / "results/calibration/independent_pools_summary.csv", index=False)
print(S.round(4).to_string(index=False))
