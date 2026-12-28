"""A/A calibration over pool realisations. In every replicate the two arms of an A/A
comparison get two disjoint, randomly chosen sets of stored runs of the same configuration as their gate pools
(three each on ours, two each on the public sets; drawn from the non-select T = 0.7 runs, so the runs that selected
the fixed suite are never gate outcomes; the bank shows no collection effect: experiments/calibration/clustered_aa.py). Each arm thus sees an independently drawn finite pool, as with independently
collected outcomes, and the A/A rate averages over pool realisations instead of conditioning on one pool pair.
Gates as in clustered_aa.py, naive and item-clustered. Every configuration of every dataset, 100 replicates.
Writes pool_resampled_aa.csv (one row per decision) and pool_resampled_aa_summary.csv to results/calibration/, or only the
summary to another folder. The benchmark paper reads results/benchmark/pool_resampled_aa_summary.csv.
Usage: python experiments/calibration/pool_resampled_aa.py [--out results/benchmark] [--jobs N]"""
import argparse
import os
import sys
from functools import lru_cache
from multiprocessing import Pool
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

N_REP = 100
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
a1 = schedule_alpha(cfg.alpha, 1)


@lru_cache(maxsize=1)
def load(ds: str):
    bank = Bank.load(ROOT / f"data/banks/bank_{ds}.npz")
    bank.fill_missing(np.random.default_rng(cfg.seed))
    valid = bank.items["validated"].astype(object).ne(False).to_numpy()
    world = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
    world.f = np.concatenate([world.f, np.zeros((2,) + world.f.shape[1:], dtype=world.f.dtype)], axis=0)
    group_of = {}
    for g in bank.groups:
        for m in [g["baseline"], *g["candidates"]]:
            group_of.setdefault(m, g)
    return world, [c["name"] for c in bank.configs], group_of


def one_configuration(task: tuple[int, int]) -> list[dict]:
    d_i, c = task
    ds, rows = DS[d_i], []
    world, names, group_of = load(ds)
    g = group_of.get(names[c])
    if g is None:
        return rows
    gate, R, L = list(world.pools.gate), world.f.shape[2], len(world.langs)
    sa, sb = len(names), len(names) + 1
    for rep in range(N_REP):
        rng0 = np.random.default_rng([cfg.seed, 797, d_i, c, rep])
        free = np.setdiff1d(np.arange(R), world.pools.select)     # never the runs that selected the suite
        runs = rng0.permutation(free)[: 2 * len(gate)]
        world.f[sa] = world.f[c]
        world.f[sb] = world.f[c]
        world.f[sa][:, gate] = world.f[c][:, runs[: len(gate)]]
        world.f[sb][:, gate] = world.f[c][:, runs[len(gate):]]
        world._p_cache = {}
        suite = build_suite("replay_fixed", world, sa, fixed_incidents(world, sa, _fixed_source(world, g, c), cfg.n_prod, rng0),
                            cfg.suite_size, rng0)
        for kind, fn in (("naive", component_pvalues), ("clustered", clustered_component_pvalues)):
            rng = np.random.default_rng([cfg.seed, 798, d_i, c, rep])
            dec = subset_decisions(fn(world, rng, sa, sb, suite, cfg.rep_n, cfg.min_share), a1, L)
            for sub, name in (("lang", "G3L-corrected"), ("lang+rec", "lang+rec"), ("full", "G4")):
                rows.append({"dataset": ds, "config": names[c], "rep": rep, "kind": kind, "gate": name, "block": dec[sub]["block"]})
            rng = np.random.default_rng([cfg.seed, 799, d_i, c, rep])
            if kind == "naive":
                it = world.sample_items(cfg.rep_n, rng)
                bb, cc = world.draw(sa, it, rng), world.draw(sb, it, rng)
                p3 = mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum()))
            else:
                p3 = clustered_g3_pvalue(world, rng, sa, sb, cfg.rep_n)
            rows.append({"dataset": ds, "config": names[c], "rep": rep, "kind": kind, "gate": "G3", "block": p3 <= cfg.alpha})
            rng = np.random.default_rng([cfg.seed, 800, d_i, c, rep])
            bb, cc = world.draw(sa, suite.items, rng), world.draw(sb, suite.items, rng)
            rows.append({"dataset": ds, "config": names[c], "rep": rep, "kind": kind, "gate": "G2 fixed",
                         "block": mcnemar_pvalue_worse(int((cc & ~bb).sum()), int((~cc & bb).sum())) <= cfg.alpha})
    return rows


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(ROOT / "results/calibration"))
    ap.add_argument("--jobs", type=int, default=0, help="processes (default: all cores but two)")
    args = ap.parse_args()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    tasks = [(d_i, c) for d_i, ds in enumerate(DS) for c in range(len(load(ds)[1]))]
    with Pool(args.jobs or max(1, (os.cpu_count() or 2) - 2)) as pool:
        D = pd.DataFrame([r for rows in pool.imap(one_configuration, tasks) for r in rows])
    if out == ROOT / "results/calibration":
        D.to_csv(out / "pool_resampled_aa.csv", index=False)
    S = []
    for keys, x in list(D.groupby(["gate", "kind"])) + list(D.groupby(["gate", "kind", "dataset"])):
        k, n = int(x.block.sum()), len(x)
        lo, hi = wilson_interval(k, n)
        S.append({"gate": keys[0], "kind": keys[1], "dataset": keys[2] if len(keys) > 2 else "all", "aa_rate": k / n,
                  "ci_low": lo, "ci_high": hi, "n": n, "level": cfg.alpha if keys[0] in ("G3", "G2 fixed") else a1})
    S = pd.DataFrame(S)
    S.to_csv(out / "pool_resampled_aa_summary.csv", index=False)
    print(S.pivot_table(index=["gate", "kind"], columns="dataset", values="aa_rate").round(4))
