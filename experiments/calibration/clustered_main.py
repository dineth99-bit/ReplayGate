"""the main gate comparisons recomputed with item-clustered tests. Replicate design of the
A2 ablation (A/A replicates spread over the group's configurations, 100 replicates per real pair, one fixed suite per
replicate, single decision k = 1). Per replicate: fixed replay G2 (exact McNemar on the suite, each item once), G3
naive and clustered (2,000 traffic-weighted units, alpha), and G4's components naive and clustered at alpha_1 with
the floor allocation: lang (G3L-corrected), lang+rec, full (G4). Naive and clustered use the same random draws. Also, clustered only: the budget ladder (300, 500, 1,000 units)
and G3 at G4's calls (2,050 units) and at alpha_1.
Writes results/calibration/<ds>/clustered_main.csv. Usage: .venv/bin/python experiments/calibration/clustered_main.py <dataset>"""
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from replaygate.analysis import robustness as r3lib  # noqa: E402
from replaygate.analysis.clustered import clustered_component_pvalues, clustered_g3_pvalue  # noqa: E402
from replaygate.analysis.experiments import AnalysisConfig, _fixed_source  # noqa: E402
from replaygate.analysis.gates import FreshReplay  # noqa: E402
from replaygate.analysis.revision import component_pvalues, schedule_alpha, subset_decisions  # noqa: E402
from replaygate.analysis.suites import build_suite, fixed_incidents  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402
from replaygate.stats import mcnemar_pvalue_worse  # noqa: E402

ds = sys.argv[1]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
bank = Bank.load(ROOT / f"data/banks/bank_{ds}.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
a1 = schedule_alpha(cfg.alpha, 1)
L = len(world.langs)
g2 = FreshReplay(cfg.alpha)
rows = []
for g_i, group in enumerate(bank.groups):
    t0 = time.time()
    rng = np.random.default_rng([cfg.seed, g_i, 650])
    for kind_, b, c, mech, rep in r3lib._jobs(world, group, cfg):
        fixed = build_suite("replay_fixed", world, b, fixed_incidents(world, b, _fixed_source(world, group, b), cfg.n_prod, rng),
                            cfg.suite_size, rng)
        common = {"mode": world.mode, "group": group["name"], "pair": r3lib._name(world, b, c), "kind": kind_, "mechanism": mech,
                  "rep": rep, "d_pop": world.d_pop(c, b), "policy": "-"}
        res = g2.decide(world, rng, b, c, fixed, k=1)
        rows.append({**common, "gate": "G2_fixed", "block": res.block, "cost": res.cost})
        seed = int(rng.integers(0, 2 ** 31))
        for kind, fn in (("naive", component_pvalues), ("clustered", clustered_component_pvalues)):
            dec = subset_decisions(fn(world, np.random.default_rng(seed), b, c, fixed, cfg.rep_n, cfg.min_share), a1, L)
            for sub, name in (("lang", "G3L-corrected"), ("lang+rec", "lang+rec"), ("full", "G4")):
                cost = 2 * cfg.rep_n + (2 * len(fixed) if sub != "lang" and not dec[sub]["lang"] and not dec[sub]["pop"] else 0)
                rows.append({**common, "gate": f"{name}_{kind}", "block": dec[sub]["block"], "cost": cost})
        dec = subset_decisions(clustered_component_pvalues(world, np.random.default_rng([seed, 7]), b, c, fixed, cfg.rep_n, 0.0),
                               a1, L)                 # G4 without the floor (traffic allocation), clustered
        rows.append({**common, "gate": "G4-prop_clustered", "block": dec["full"]["block"], "cost": 2 * cfg.rep_n})
        r2 = np.random.default_rng([seed, 9])
        bb2, cc2 = world.draw(b, fixed.items, r2), world.draw(c, fixed.items, r2)
        rows.append({**common, "gate": "G2_fixed_a025", "cost": 2 * len(fixed),
                     "block": mcnemar_pvalue_worse(int((cc2 & ~bb2).sum()), int((~cc2 & bb2).sum())) <= a1})
        for n_ in (300, 500, 1000):          # budget ladder, clustered tests only
            dec = subset_decisions(clustered_component_pvalues(world, np.random.default_rng([seed, n_]), b, c, fixed, n_,
                                                               cfg.min_share), a1, L)
            for sub, name in (("lang", "G3L-corrected"), ("lang+rec", "lang+rec"), ("full", "G4")):
                cost = 2 * n_ + (2 * len(fixed) if sub != "lang" and not dec[sub]["lang"] and not dec[sub]["pop"] else 0)
                rows.append({**common, "gate": f"{name}_clustered_n{n_}", "block": dec[sub]["block"], "cost": cost})
        seed = int(rng.integers(0, 2 ** 31))
        r_ = np.random.default_rng(seed)
        it = world.sample_items(cfg.rep_n, r_)
        bb, cc = world.draw(b, it, r_), world.draw(c, it, r_)
        rows.append({**common, "gate": "G3_naive", "cost": 2 * cfg.rep_n,
                     "block": mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum())) <= cfg.alpha})
        rows.append({**common, "gate": "G3_clustered", "cost": 2 * cfg.rep_n,
                     "block": clustered_g3_pvalue(world, np.random.default_rng(seed), b, c, cfg.rep_n) <= cfg.alpha})
        rows.append({**common, "gate": "G3_clustered_n2050", "cost": 2 * 2050,
                     "block": clustered_g3_pvalue(world, np.random.default_rng([seed, 2050]), b, c, 2050) <= cfg.alpha})
        rows.append({**common, "gate": "G3_clustered_a025", "cost": 2 * cfg.rep_n,
                     "block": clustered_g3_pvalue(world, np.random.default_rng([seed, 25]), b, c, cfg.rep_n) <= a1})
    print(f"{ds} {group['name']} {time.time() - t0:.0f}s", flush=True)
out = ROOT / f"results/calibration/{ds}"
out.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(out / "clustered_main.csv", index=False)
print("done", ds)
