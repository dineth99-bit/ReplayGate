"""headline A/A rates with item-clustered tests, single decisions and sequences of 20
unchanged releases, over pool realisations. Each release of a sequence is an A/A comparison of one configuration
(cycled over the dataset's configurations) whose two arms get two disjoint, randomly chosen sets of non-select stored
runs as gate pools, newly drawn at every release (as in pool_resampled_aa.py). Gates:
  G3L uncorrected   per-language tests, each at alpha = 0.05, allocation floor 0.10 (as gates.PerLanguageNaive)
  G4                full G4 at alpha_k = alpha/(k(k+1)) (floor 0.15, split 0.3/0.6/0.1), recurrence on a fixed suite
both with unit-level (pre-specified) and item-clustered tests, the same draws for both. 200 sequences per dataset.
Writes results/calibration/<ds>/pool_resampled_seq.csv. Usage: .venv/bin/python experiments/calibration/pool_resampled_seq.py <dataset>"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from replaygate.analysis.clustered import clustered_component_pvalues  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig, _fixed_source  # noqa: E402
from replaygate.analysis.revision import component_pvalues, schedule_alpha, subset_decisions  # noqa: E402
from replaygate.analysis.suites import build_suite, fixed_incidents  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402

N_SEQ, N_REL = 200, 20
ds = sys.argv[1]
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(ROOT / f"data/banks/bank_{ds}.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
names = [c["name"] for c in bank.configs]
gate = list(world.pools.gate)
R = world.f.shape[2]
free = np.setdiff1d(np.arange(R), world.pools.select)
C0 = world.f.shape[0]
world.f = np.concatenate([world.f, np.zeros((2,) + world.f.shape[1:], dtype=world.f.dtype)], axis=0)
sa, sb = C0, C0 + 1
group_of = {}
for g in bank.groups:
    for m in [g["baseline"], *g["candidates"]]:
        group_of.setdefault(m, g)
cfgs = [c for c in range(C0) if names[c] in group_of]
L = len(world.langs)
rows = []
for seq in range(N_SEQ):
    c = cfgs[seq % len(cfgs)]
    g = group_of[names[c]]
    for k in range(1, N_REL + 1):
        rng0 = np.random.default_rng([cfg.seed, 811, DS.index(ds), seq, k])
        runs = rng0.permutation(free)[: 2 * len(gate)]
        world.f[sa] = world.f[c]
        world.f[sb] = world.f[c]
        world.f[sa][:, gate] = world.f[c][:, runs[: len(gate)]]
        world.f[sb][:, gate] = world.f[c][:, runs[len(gate):]]
        world._p_cache = {}
        suite = build_suite("replay_fixed", world, sa, fixed_incidents(world, sa, _fixed_source(world, g, c), cfg.n_prod, rng0),
                            cfg.suite_size, rng0)
        a_k = schedule_alpha(cfg.alpha, k)
        for kind, fn in (("naive", component_pvalues), ("clustered", clustered_component_pvalues)):
            pv = fn(world, np.random.default_rng([cfg.seed, 812, seq, k]), sa, sb, suite, cfg.rep_n, cfg.min_share)
            g4 = subset_decisions(pv, a_k, L)["full"]["block"]
            pl = fn(world, np.random.default_rng([cfg.seed, 813, seq, k]), sa, sb, None, cfg.rep_n, 0.1)["lang"]
            g3l = any(p <= cfg.alpha for p in pl.values())
            rows.append({"dataset": ds, "seq": seq, "k": k, "config": names[c], "kind": kind, "G4": g4, "G3L": g3l})
    if seq % 50 == 49:
        print(ds, seq + 1, flush=True)
out = ROOT / f"results/calibration/{ds}"
out.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(out / "pool_resampled_seq.csv", index=False)
print("done", ds)
