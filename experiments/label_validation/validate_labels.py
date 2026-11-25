"""Analysis: independent validation of uncertain truth labels (VALIDATION_SET.json, frozen before collection).
For every label: the old estimate (stored truth pool) and the new estimate from the 24 new truth-only runs per item,
both with the declared weights; a 95% bootstrap of the new estimate over items (within language-task cells) and runs;
classification against the label threshold (1 point population, 2 points per language):
  supported regression  CI low > threshold
  supported absence     CI high <= threshold
  unresolved            otherwise
Placebo labels (arithmetic items of the fix releases, unchanged prompts) are expected to show no change.
Gate comparisons with propagated label uncertainty: B draws, each with one configuration-bootstrap resample and one
label draw (validated labels from the new runs' bootstrap, every other label from the stored truth-pool runs
bootstrap); pooled G4 - G3 and G4 - G2 (fixed) non-English miss and any-language disagreement per draw.
Writes results/label_validation/{labels_validated.csv, gate_diffs_label_uncertainty.csv, summary.json}."""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from replaygate.analysis.experiments import AnalysisConfig  # noqa: E402
from replaygate.analysis.pooled import _units  # noqa: E402
from replaygate.analysis.world import World  # noqa: E402
from replaygate.bank.store import Bank  # noqa: E402

V = ROOT / "results/label_validation"
V.mkdir(parents=True, exist_ok=True)
RAW = ROOT / "data/raw"
DS = ["ours", "belebele", "mgsm", "global_mmlu", "xquad"]
EPS, EPS_L = 0.01, 0.02
import os
N_BOOT, B = 1000, int(os.environ.get("RG_VAL_B", 500))
cfg = AnalysisConfig(pool_fractions=(0.25, 0.375, 0.375))
doc = json.loads((ROOT / "data/protocol/VALIDATION_SET.json").read_text())
RUNS = doc["runs"]


def world_for(ds):
    # ours: the extended bank (the main bank plus the second fix; every other configuration identical, verified
    # in experiments/second_fix/run.py)
    bank = Bank.load(ROOT / ("data/banks/bank_ours_r3.npz" if ds == "ours" else f"data/banks/bank_{ds}.npz"))
    bank.fill_missing(np.random.default_rng(cfg.seed))
    valid = bank.items["validated"].astype(object).ne(False).to_numpy()
    return World(bank, "t", cfg.traffic, item_mask=valid, pool_fractions=cfg.pool_fractions)


def new_outcomes(ds, world, extra_names):
    """{config: (n_items, 24) float array, NaN where not run}."""
    iid = {k: i for i, k in enumerate(world.items["item_id"])}
    out = {}
    for db in sorted(RAW.glob(f"val_{ds}_gpu*.sqlite")):
        for c, item, run, fail in sqlite3.connect(db).execute("SELECT config, item_id, run, fail FROM runs WHERE temp > 0"):
            if item in iid and run in RUNS:
                out.setdefault(c, np.full((world.n, len(RUNS)), np.nan))[iid[item], RUNS.index(run)] = fail
    return out


def scope(world, quantity, task=None):
    """Items and weights of a label: population = declared weights over all items, language = within-language weights;
    a task restriction renormalises within the task."""
    m = np.ones(world.n, bool) if task is None else (world.task_of == task)
    if quantity == "d_pop":
        w = world.w * m
    else:
        l = quantity[2:]
        w = np.zeros(world.n)
        w[world.lang_items[l]] = world.lang_w[l]
        w = w * m
    return w / w.sum()


def cells(world, idx):
    keys = pd.Series(list(zip(world.lang_of[idx], world.task_of[idx])))
    return [idx[np.asarray(g)] for g in keys.groupby(keys).indices.values()]


def boot(Pa, Pb, w, idx, rng, n=N_BOOT):
    """Bootstrap of w @ (mean_b - mean_a) over items (within cells) and runs; Pa, Pb: (n_items, R) arrays on idx."""
    cs = cells_cache[id(idx)]
    R = Pa.shape[1]
    out = np.empty(n)
    for k in range(n):
        ix = np.concatenate([rng.choice(c, size=len(c)) for c in cs])
        pos = np.searchsorted(idx, ix)
        ra, rb = rng.integers(0, R, (len(ix), R)), rng.integers(0, R, (len(ix), R))
        da = np.take_along_axis(Pa[pos], ra, 1).mean(1)
        db = np.take_along_axis(Pb[pos], rb, 1).mean(1)
        ww = w[ix] / w[ix].sum()
        out[k] = ww @ (db - da)
    return out


cells_cache = {}
rows, draws_new = [], {}
worlds = {}
for ds in DS:
    L = [l for l in doc["labels"] if l["dataset"] == ds]
    if not L:
        continue
    world = worlds[ds] = world_for(ds)
    names = [c["name"] for c in world.bank.configs]
    new = new_outcomes(ds, world, names)
    rng = np.random.default_rng([4044, DS.index(ds)])
    T = world.pools.truth
    for lab in L:
        a, b = lab["pair"].split("->")
        q, task = lab["quantity"], lab.get("task")
        w = scope(world, q, task)
        idx = np.flatnonzero(w > 0)
        cells_cache[id(idx)] = cells(world, idx)
        thr = EPS if q == "d_pop" else EPS_L
        fa, fb = world.f[names.index(a)][:, T].astype(float), world.f[names.index(b)][:, T].astype(float)
        old = float(w @ (fb.mean(1) - fa.mean(1)))
        old_d = boot(fa[idx], fb[idx], w, idx, rng, 300)
        r = {**{k: lab.get(k) for k in ("dataset", "pair", "quantity", "why")}, "task": task, "threshold": thr,
             "old_est": old, "old_lo": np.quantile(old_d, 0.025), "old_hi": np.quantile(old_d, 0.975),
             "old_runs": len(T), "old_label": "worse" if old > thr else "not worse"}
        if a in new and b in new and not np.isnan(new[a][idx]).any() and not np.isnan(new[b][idx]).any():
            na, nb = new[a][idx], new[b][idx]
            est = float(w[idx] @ (nb.mean(1) - na.mean(1)))
            d = boot(na, nb, w, idx, rng)
            lo, hi = np.quantile(d, [0.025, 0.975])
            draws_new[(ds, lab["pair"], q, task)] = d
            r.update({"new_est": est, "new_lo": lo, "new_hi": hi, "new_runs": len(RUNS),
                      "new_label": "worse" if est > thr else "not worse",
                      "class": "supported regression" if lo > thr else ("supported absence" if hi <= thr else "unresolved")})
            r["label_changed"] = r["new_label"] != r["old_label"]
            r["old_ci_covers_new"] = r["old_lo"] <= est <= r["old_hi"]
        else:
            r["class"] = "not yet collected"
        rows.append(r)
Lv = pd.DataFrame(rows)
Lv.to_csv(V / "labels_validated.csv", index=False)
done = Lv[Lv["class"] != "not yet collected"]
summary = {"labels": len(Lv), "collected": len(done),
           "class_counts": done.groupby(["why", "class"]).size().rename("n").reset_index().to_dict("records") if len(done) else [],
           "label_changed": int((done["new_label"] != done["old_label"]).sum()) if len(done) else 0,
           "old_ci_covers_new": float(((done.old_lo <= done.new_est) & (done.new_est <= done.old_hi)).mean()) if len(done) else None}

# ---- gate comparisons with propagated label uncertainty
if len(done) == len(Lv) or os.environ.get("RG_VAL_FORCE"):
    rng = np.random.default_rng(4045)
    CL = os.environ.get("RG_VAL_CLUSTERED")      # the item-clustered gate rows (experiments/calibration/clustered_main.py)
    M = {ds: (pd.read_csv(ROOT / f"results/calibration/{ds}/clustered_main.csv").drop(columns=["d_pop"]) if CL else
              pd.read_csv(ROOT / f"results/matched/{ds}/matched.csv")) for ds in DS}
    G4N, G3N, G2N, G2P = (("G4_clustered", "G3_clustered", "G2_fixed", "-") if CL else
                          ("G4_stratified", "G3_representative", "G2_fresh_replay", "replay_fixed"))
    TT = {ds: pd.read_csv(ROOT / f"results/matched/{ds}/truth.csv") for ds in DS}
    for ds in DS:
        worlds.setdefault(ds, world_for(ds))
    res = []
    for k in range(B):
        tabs = {}
        for ds in DS:
            world = worlds[ds]
            names = [c["name"] for c in world.bank.configs]
            T = world.pools.truth
            t = TT[ds].copy()
            rr = rng.integers(0, len(T), size=(world.n, len(T)))      # one truth-pool run resample per draw
            p = {c: np.take_along_axis(world.f[i][:, T].astype(float), rr, 1).mean(1) for i, c in enumerate(names)}
            for j, row in t.iterrows():
                a, b = row.pair.split("->")
                d = p[b] - p[a]
                t.loc[j, "d_pop"] = world.w @ d
                for l, idx in world.lang_items.items():
                    t.loc[j, f"d_{l}"] = world.lang_w[l] @ d[idx]
                for q in ["d_pop"] + [f"d_{l}" for l in world.lang_items]:
                    key = (ds, row.pair, q, None)
                    if key in draws_new:
                        t.loc[j, q] = draws_new[key][rng.integers(0, N_BOOT)]
            tabs[ds] = t
        U = pd.concat([_units(M[ds], tabs[ds], EPS, EPS_L).assign(dataset=ds) for ds in DS], ignore_index=True)
        U["cluster"] = U["pair"].str.split("->").str[-1]
        ids = U["cluster"].unique()
        cnt = pd.Series(rng.choice(ids, len(ids))).value_counts()

        def stat(gate, policy, metric):
            u = U[(U.gate == gate) & (U.policy == policy)]
            if metric == "nonen":
                u = u[(u.metric == "language_blind_miss") & (u.language != "en")]
                vals = []
                for l in sorted(u.language.unique()):
                    x = u[u.language == l]
                    ww = x.cluster.map(cnt).fillna(0).to_numpy()
                    if ww.sum():
                        vals.append((x.value.to_numpy() * ww).sum() / ww.sum())
                return np.mean(vals)
            x = u[u.metric == metric]
            ww = x.cluster.map(cnt).fillna(0).to_numpy()
            return (x.value.to_numpy() * ww).sum() / ww.sum()
        r = {}
        for m in ("nonen", "disagreement_any_language"):
            g4, g3, g2 = stat(G4N, "-", m), stat(G3N, "-", m), stat(G2N, G2P, m)
            r[f"{m}_G4-G3"], r[f"{m}_G4-G2fixed"] = g4 - g3, g4 - g2
        res.append(r)
    R = pd.DataFrame(res)
    G = pd.DataFrame([{"comparison": c, "mean": R[c].mean(), "ci_low": R[c].quantile(0.025), "ci_high": R[c].quantile(0.975),
                       "share_below_0": (R[c] < 0).mean()} for c in R.columns])
    G.to_csv(V / ("gate_diffs_label_uncertainty_clustered.csv" if CL else "gate_diffs_label_uncertainty.csv"), index=False)
    summary["gate_diffs"] = G.to_dict("records")
(V / ("summary_clustered.json" if os.environ.get("RG_VAL_CLUSTERED") else "summary.json")).write_text(json.dumps(summary, indent=1, default=float))
print(json.dumps(summary, indent=1, default=float)[:3000])
