"""Revision Phase 4: B2 fix release and 30B scale check, mode t, lenient.
Inputs: RG_BANKS (data/banks), RG_RESULTS (results/main), RG_A (results/matched).
Writes <RG_A>/B2_*.csv and <RG_A>/S30_*.csv. Usage: python experiments/main/run_fix_and_scale.py"""
import os

import numpy as np
import pandas as pd

from replaygate.analysis import revision
from replaygate.analysis.experiments import AnalysisConfig
from replaygate.analysis.world import World
from replaygate.bank.store import Bank
from replaygate.stats import wilson_interval

BANKS = os.environ.get("RG_BANKS", "data/banks")
RES = os.environ.get("RG_RESULTS", "results/main")
A = os.environ.get("RG_A", "results/matched")
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
FIX = "qwen3-8b-bf16->qwen3-8b-bf16-fix"
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))


def wilson_rows(df, keys):
    rows = []
    for k, g in df.groupby(keys):
        n, b = len(g), int(g.block.sum())
        lo, hi = wilson_interval(b, n)
        rows.append(dict(zip(keys, k if isinstance(k, tuple) else (k,)), block_rate=b / n, ci_low=lo, ci_high=hi, n=n))
    return pd.DataFrame(rows)


def world_for(ds, extra_mask=None):
    bank = Bank.load(f"{BANKS}/bank_{ds}.npz")
    bank.fill_missing(np.random.default_rng(cfg.seed))
    mask = bank.items["validated"].astype(object).ne(False).to_numpy().copy()
    if extra_mask is not None:
        mask &= extra_mask(bank.items)
    return bank, World(bank, "t", cfg.traffic, item_mask=mask, pool_fractions=cfg.pool_fractions)


# ----------------------------------------------------------------------------- B2
main = pd.read_csv(f"{RES}/ours/raw/main.csv").query("mode == 't' and kind == 'real' and pair == @FIX")
if len(main):
    gates = wilson_rows(main, ["gate", "policy"])
    matched = pd.read_csv(f"{A}/ours/matched.csv").query("kind == 'real' and pair == @FIX")
    gates = pd.concat([gates, wilson_rows(matched[matched.gate.isin(["G4_prop", "G3L_corrected", "G4_margin"])], ["gate", "policy"])])
    gates.to_csv(f"{A}/B2_gate_block_rates.csv", index=False)
    print(gates.round(3).to_string(index=False))
    # true change per language (truth pool; runs-bootstrap intervals from analyze-extras)
    tu = pd.read_csv(f"{RES}/ours/truth_uncertainty.csv").query("mode == 't' and pair == @FIX")
    tu.to_csv(f"{A}/B2_truth.csv", index=False)
    print(tu[["quantity", "estimate", "ci_low", "ci_high", "label", "stable"]].round(4).to_string(index=False))
    # the same on lookup items only and on arithmetic items only (truth pool, point estimates)
    rows = []
    for task in ("lookup", "arithmetic"):
        bank, w = world_for("ours", lambda it, t=task: (it["task"] == t).to_numpy())
        b, c = bank.cidx("qwen3-8b-bf16"), bank.cidx("qwen3-8b-bf16-fix")
        rows.append({"task": task, "d_pop": w.d_pop(c, b), **{f"d_{l}": v for l, v in w.d_lang(c, b).items()}})
    pd.DataFrame(rows).to_csv(f"{A}/B2_truth_by_task.csv", index=False)
    print(pd.DataFrame(rows).round(4).to_string(index=False))
    # replay suites from the baseline's own incidents: improvement and per-language regression tests
    bank, w = world_for("ours")
    rep = revision.run_fix_replay(w, bank.cidx("qwen3-8b-bf16"), bank.cidx("qwen3-8b-bf16-fix"), cfg,
                                  np.random.default_rng([cfg.seed, 900]), n_suites=100)
    rep.to_csv(f"{A}/B2_replay_suites.csv", index=False)
    summ = rep.groupby("scope").agg(n_suites=("suite", "size"), mean_items=("n_items", "mean"),
                                    base_rate=("base_rate", "mean"), cand_rate=("cand_rate", "mean"),
                                    improve_reject=("improve_reject", "mean"), worse_reject=("worse_reject", "mean")).reset_index()
    for col in ("improve_reject", "worse_reject"):
        ci = [wilson_interval(int(round(getattr(r, col) * r.n_suites)), int(r.n_suites)) for r in summ.itertuples()]
        summ[col + "_lo"], summ[col + "_hi"] = [c[0] for c in ci], [c[1] for c in ci]
    summ.to_csv(f"{A}/B2_replay_summary.csv", index=False)
    print(summ.round(3).to_string(index=False))
    # which languages G4's language tests reject on this pair (component ablation, full G4, floor allocation)
    ab = pd.read_csv(f"{A}/ours/ablation.csv").query("kind == 'real' and pair == @FIX and gate == 'abl_floor_full'")
    langs = ab.lang_list.dropna().astype(str).str.split(",").explode()
    lr = (langs[langs != ""].value_counts() / len(ab)).rename("reject_share").reset_index()
    lr.to_csv(f"{A}/B2_g4_language_rejections.csv", index=False)
    print("G4 language-test rejections (share of 100 replicates):", lr.to_dict("records"))
else:
    print("no fix pair in", RES)

# ----------------------------------------------------------------------------- 30B scale check
rows = []
for ds in DS:
    m = pd.read_csv(f"{RES}/{ds}/raw/main.csv").query("mode == 't' and kind == 'real' and group == 'qwen3-30b-a3b'")
    if not len(m):
        continue
    t = pd.read_csv(f"{RES}/{ds}/raw/truth.csv").query("mode == 't' and group == 'qwen3-30b-a3b'")
    r = wilson_rows(m, ["pair", "gate", "policy"])
    r.insert(0, "dataset", ds)
    rows.append(r.merge(t.drop(columns=["mode", "group"], errors="ignore"), on="pair", how="left"))
if rows:
    S = pd.concat(rows, ignore_index=True)
    S.to_csv(f"{A}/S30_pairs.csv", index=False)
    show = S[S.gate.isin(["G2_fresh_replay", "G3_representative", "G4_stratified"]) & S.policy.isin(["replay_fixed", "-"])]
    print(show[["dataset", "pair", "gate", "policy", "block_rate", "d_pop"]].round(3).to_string(index=False))
print("done")
