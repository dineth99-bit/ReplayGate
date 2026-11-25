"""E2: second targeted fix, llama31-8b-bf16 -> llama31-8b-bf16-fix (the frozen lookup rule),
our benchmark, mode t. Readouts as for B2:
  1. export data/banks/bank_ours_r3{,_strict}.npz from data/raw/bank_ours_r3.sqlite (0 missing runs, 0 reasoning
     blocks, every pre-existing configuration identical to data/banks/bank_ours.npz);
  2. each gate's block rate on the fix pair (run_main and run_matched gates, 100 replicates, k = 1);
  3. true change overall, per language and per task, with a 95% bootstrap over truth-pool runs (1,000 draws);
  4. replay suites built from the baseline's own incidents: one-sided improvement and regression tests per scope.
Writes results/second_fix/*.csv. Usage: .venv/bin/python experiments/second_fix/run.py"""
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from replaygate.analysis import revision
from replaygate.analysis.experiments import AnalysisConfig, run_main
from replaygate.analysis.world import World
from replaygate.bank.builder import export
from replaygate.bank.store import Bank
from replaygate.models.configs import load_configs
from replaygate.stats import wilson_interval
from replaygate.tasks import read_items

BASE, FIX = "llama31-8b-bf16", "llama31-8b-bf16-fix"
OUT = Path("results/second_fix")
OUT.mkdir(parents=True, exist_ok=True)
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))

# 1. export --------------------------------------------------------------------------------------------
# the fix runs were built on both GPUs (runs 0-5 on GPU 0, runs 6-11 and T=0 on GPU 1): merge them into the
# copy of the main sqlite (pre-existing rows untouched; a conflicting row would raise)
import sqlite3  # noqa: E402
con = sqlite3.connect("data/raw/bank_ours_r3.sqlite")
for side in ("data/raw/fix2_gpu0.sqlite", "data/raw/fix2_gpu1.sqlite"):
    if Path(side).exists():
        con.execute(f"ATTACH DATABASE '{side}' AS side")
        cols = [r[1] for r in con.execute("PRAGMA side.table_info(runs)")]
        con.execute(f"INSERT OR IGNORE INTO runs ({', '.join(cols)}) SELECT {', '.join(cols)} FROM side.runs WHERE config = ?", (FIX,))
        con.commit()
        con.execute("DETACH DATABASE side")
n_fix = con.execute("SELECT COUNT(*) FROM runs WHERE config = ?", (FIX,)).fetchone()[0]
assert n_fix == 2000 * 13, n_fix
con.close()
doc = load_configs("configs/ours_extended.json")
items_path = "data/items/ours_llmreview_primary.jsonl"
items = read_items(items_path)
report = {}
for grading, sfx in (("lenient", ""), ("strict", "_strict")):
    p = f"data/banks/bank_ours_r3{sfx}.npz"
    bank = export("data/raw/bank_ours_r3.sqlite", items, doc, p, items_path, grading=grading, truth_only_from={"t": 8})
    s = bank.summary()
    old = Bank.load(f"data/banks/bank_ours{sfx}.npz")
    same = all(np.array_equal(bank.fails[m][bank.cidx(c["name"])], old.fails[m][old.cidx(c["name"])])
               for m in ("t", "t0") for c in old.configs)
    report[grading] = {"missing_runs": int(s.missing.sum()), "think_nonempty": int(sum(bank.manifest["think_nonempty"].values())),
                       "runs_t": int(bank.fails["t"].shape[2]), "configs": len(bank.configs), "old_configs_identical": bool(same)}
    assert report[grading]["missing_runs"] == 0 and report[grading]["think_nonempty"] == 0 and same, report
json.dump(report, open(OUT / "export_report.json", "w"), indent=1)
print(report, flush=True)

bank = Bank.load("data/banks/bank_ours_r3.npz")
bank.fill_missing(np.random.default_rng(cfg.seed))
valid = bank.items["validated"].astype(object).ne(False).to_numpy()
w = World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)
b, c = bank.cidx(BASE), bank.cidx(FIX)
lgroup = next(g for g in bank.groups if g["name"] == "llama31-8b")
pair_group = {**copy.deepcopy(lgroup), "candidates": [FIX], "mechanisms": {FIX: "prompt"}}


def wilson_rows(df, keys):
    rows = []
    for k, g in df.groupby(keys):
        n, k_ = len(g), int(g.block.sum())
        lo, hi = wilson_interval(k_, n)
        rows.append(dict(zip(keys, k if isinstance(k, tuple) else (k,)), block_rate=k_ / n, ci_low=lo, ci_high=hi, n=n))
    return pd.DataFrame(rows)


# 2. gate block rates -------------------------------------------------------------------------------------
c0 = copy.deepcopy(cfg)
c0.n_aa = 0
main = run_main(w, pair_group, c0, np.random.default_rng([cfg.seed, 910]))
matched = revision.run_matched(w, pair_group, c0, np.random.default_rng([cfg.seed, 911]))
main.to_csv(OUT / "main.csv", index=False)
matched.to_csv(OUT / "matched.csv", index=False)
gates = pd.concat([wilson_rows(main[main.policy.isin(["replay", "replay_fixed", "-"])], ["gate", "policy"]),
                   wilson_rows(matched[matched.gate.isin(["G4_prop", "G3L_corrected", "G4_margin"])], ["gate", "policy"])])
gates.to_csv(OUT / "gate_block_rates.csv", index=False)
print(gates.round(3).to_string(index=False), flush=True)
reasons = matched[matched.gate == "G3L_per_language"].reason.fillna("").str.split(",").explode()
(reasons[reasons != ""].value_counts() / 100).rename("share").to_csv(OUT / "g3l_languages.csv")

# 3. truth with bootstrap over truth-pool runs ---------------------------------------------------------------
rng = np.random.default_rng([cfg.seed, 912])
T = w.pools.truth
fb, fc = w.f[b][:, T].astype(float), w.f[c][:, T].astype(float)
task = w.task_of


def deltas(pb, pc, mask=None):
    m = np.ones(w.n, bool) if mask is None else mask
    out = {}
    ww = w.w * m
    out["pop"] = float(ww @ (pc - pb) / ww.sum())
    for l, idx in w.lang_items.items():
        lw = w.lang_w[l] * m[idx]
        out[l] = float(lw @ (pc[idx] - pb[idx]) / lw.sum()) if lw.sum() > 0 else np.nan
    return out


rows = []
for scope, mask in (("all", None), ("lookup", task == "lookup"), ("arithmetic", task == "arithmetic")):
    est = deltas(fb.mean(1), fc.mean(1), mask)
    draws = []
    for _ in range(1000):
        r = rng.integers(0, len(T), size=(w.n, len(T)))
        draws.append(deltas(np.take_along_axis(fb, r, 1).mean(1), np.take_along_axis(fc, r, 1).mean(1), mask))
    D = pd.DataFrame(draws)
    for q in est:
        thr = cfg.eps if q == "pop" else cfg.eps_lang
        lab = "worse" if est[q] > thr else ("gray" if est[q] > 0 else "not worse")
        flips = ((D[q] > thr) != (est[q] > thr)).mean()
        rows.append({"scope": scope, "quantity": q, "estimate": est[q], "ci_low": D[q].quantile(0.025),
                     "ci_high": D[q].quantile(0.975), "label": lab, "label_flip_share": flips})
truth = pd.DataFrame(rows)
truth.to_csv(OUT / "truth.csv", index=False)
print(truth.round(4).to_string(index=False), flush=True)

# 4. replay suites from the baseline's own incidents -----------------------------------------------------
rep = revision.run_fix_replay(w, b, c, cfg, np.random.default_rng([cfg.seed, 913]), n_suites=100)
rep.to_csv(OUT / "replay_suites.csv", index=False)
summ = rep.groupby("scope").agg(n_suites=("suite", "size"), mean_items=("n_items", "mean"), base_rate=("base_rate", "mean"),
                                cand_rate=("cand_rate", "mean"), improve_reject=("improve_reject", "mean"),
                                worse_reject=("worse_reject", "mean")).reset_index()
summ.to_csv(OUT / "replay_summary.csv", index=False)
print(summ.round(3).to_string(index=False))
print("done")
