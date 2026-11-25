"""Analysis, after the hidden runs. For each model:
  per proposal: target category before/after on development and hidden items, hidden population and per-language
                change against its parent (development chain) with a 95% bootstrap over items and truth runs,
                the threshold label, and each policy's block rate when that proposal is the candidate;
  per policy:   ships, shipped regressions, any shipped regression, blocked non-regressions and calls over the
                five releases (200 sequence replicates; replaygate/analysis/sequential.py).
Writes results/sequential/R4_proposals.csv, R4_policies.csv, R4_steps.csv. Usage: .venv/bin/python experiments/sequential/analyze.py"""
from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
from replaygate import sequential_dev as r4lib  # noqa: E402
from replaygate.analysis import sequential as seqlib  # noqa: E402

LANGS = ["en", "es", "zh", "hi", "sw"]
TASKS = ["arithmetic", "lookup"]


def load(model: str):
    vs = [v for v in json.loads((ROOT / "data/protocol/versions.json").read_text()) if v["model"] == model and not v.get("withdrawn")]
    dev_items, hid_items = r4lib.read_items("data/items/r4_dev.jsonl"), r4lib.read_items("data/items/r4_hidden.jsonl")

    def cube(db, items, runs):
        con = sqlite3.connect(ROOT / db)
        out = np.zeros((len(vs), len(items), len(runs)), dtype=bool)
        idx = {it["item_id"]: i for i, it in enumerate(items)}
        resp = {}
        for vi, v in enumerate(vs):
            seen = np.zeros((len(items), len(runs)), bool)
            for iid, r, fail, response, parsed in con.execute(
                    "SELECT item_id, run, fail, response, parsed FROM runs WHERE config=? AND temp=0.7", (v["name"],)):
                if iid in idx and r in runs:
                    out[vi, idx[iid], runs.index(r)] = bool(fail)
                    seen[idx[iid], runs.index(r)] = True
                    resp[(vi, iid, r)] = {"fail": fail, "response": response, "parsed": parsed, "parse_mode": None}
            assert seen.all(), f"{v['name']}: {int((~seen).sum())} missing outcomes in {db}"
        return out, resp

    dev, dresp = cube(f"data/raw/r4_dev_{model}.sqlite", dev_items, r4lib.DEV_RUNS)
    hid, hresp = cube(f"data/raw/r4_hidden_{model}.sqlite", hid_items, r4lib.HIDDEN_RUNS)
    li = lambda its: np.array([LANGS.index(it["language"]) for it in its])  # noqa: E731
    ti = lambda its: np.array([TASKS.index(it["task"]) for it in its])  # noqa: E731
    data = seqlib.SeqData([v["name"] for v in vs], hid, dev, li(hid_items), ti(hid_items), li(dev_items), ti(dev_items), LANGS)
    return vs, data, (dev_items, dresp), (hid_items, hresp)


def category_rate(items, resp, vi, runs, cat, w) -> float:
    share = np.array([np.mean([r4lib.categorise(it, resp[(vi, it["item_id"], r)]) == cat for r in runs]) for it in items])
    return float(w @ share)


def boot_delta(data, a: int, b: int, rng, n_boot=1000):
    """Delta (a - b) with a bootstrap over items (within language-task cells) and truth runs."""
    T = list(seqlib.TRUTH)
    Fa, Fb = data.hid[a][:, T].astype(float), data.hid[b][:, T].astype(float)
    est = data.delta(a, b)
    draws = []
    cells = [np.flatnonzero((data.hid_lang == j) & (data.hid_task == t)) for j in range(len(LANGS)) for t in range(2)]
    cells = [c for c in cells if len(c)]
    for _ in range(n_boot):
        ix = np.concatenate([rng.choice(c, size=len(c)) for c in cells])
        r = rng.integers(0, len(T), size=(len(ix), len(T)))
        da = np.take_along_axis(Fa[ix], r, 1).mean(1) - np.take_along_axis(Fb[ix], r, 1).mean(1)
        w = data.w_hid[ix] / data.w_hid[ix].sum()
        d = {"d_pop": float(w @ da)}
        for j, l in enumerate(LANGS):
            m = data.hid_lang[ix] == j
            d[f"d_{l}"] = float(w[m] @ da[m] / w[m].sum())
        draws.append(d)
    D = pd.DataFrame(draws)
    return {k: (v, D[k].quantile(0.025), D[k].quantile(0.975)) for k, v in est.items()}


def main():
    props, pols, steps_all, vrows = [], [], [], []
    for model in ("qwen3", "llama31"):
        vs, data, (ditems, dresp), (hitems, hresp) = load(model)
        steps = seqlib.simulate(data, n_rep=200, seed=4042)
        steps.insert(0, "model", model)
        # the same primary sequence with item-clustered tests
        data.clustered = True
        stc = seqlib.simulate(data, n_rep=200, seed=4042)
        data.clustered = False
        stc.insert(0, "model", model)
        pc = seqlib.summarise(stc)
        pc.insert(0, "model", model)
        pc.insert(1, "analysis", "all proposals, clustered tests")
        pols.append(pc)
        steps_all.append(stc.assign(analysis="all proposals, clustered tests"))
        # secondary (post hoc): only the proposals adopted on development data are released
        keep = [k for k, v in enumerate(vs) if v["parent"] is None or v.get("adopted")]
        sub = seqlib.SeqData([data.versions[k] for k in keep], data.hid[keep], data.dev[keep], data.hid_lang, data.hid_task,
                             data.dev_lang, data.dev_task, LANGS)
        st2 = seqlib.simulate(sub, n_rep=200, seed=4046)
        st2.insert(0, "model", model)
        p2 = seqlib.summarise(st2)
        p2.insert(0, "model", model)
        p2.insert(1, "analysis", "adopted only (secondary)")
        pols.append(p2)
        steps_all.append(st2.assign(analysis="adopted only (secondary)"))
        steps_all.append(steps.assign(analysis="all proposals (primary)"))
        pol = seqlib.summarise(steps)
        pol.insert(0, "model", model)
        pol.insert(1, "analysis", "all proposals (primary)")
        pols.append(pol)
        for k, v in enumerate(vs):     # hidden truth failure rate of every version (declared weights)
            tr = data.truth_rate[k]
            row = {"model": model, "version": v["name"], "adopted_dev": v.get("adopted", v["parent"] is None),
                   "hid_fail": float(data.w_hid @ tr)}
            for j, l in enumerate(LANGS):
                row[f"hid_fail_{l}"] = float(data.lang_w[j] @ tr[data.lang_items[j]])
            vrows.append(row)
        wd = r4lib.declared_weights(ditems)
        wh = data.w_hid
        rng = np.random.default_rng(4043)
        names = [v["name"] for v in vs]
        for k, v in enumerate(vs):
            if v["parent"] is None:
                continue
            p = names.index(v["parent"])
            cat = v["target_category"]
            row = {"model": model, "step": v["step"], "proposal": v["name"], "parent": v["parent"], "target_category": cat,
                   "change": json.dumps({kk: ([x["id"] for x in vv] if kk == "instruction_patches" else vv)
                                         for kk, vv in v["change"].items()}),
                   "note": v["note"], "adopted_dev": v["adopted"], "dev_fail_parent": v["dev_result"]["parent_fail"],
                   "dev_fail": v["dev_result"]["fail"],
                   "dev_target_parent": category_rate(ditems, dresp, p, r4lib.DEV_RUNS, cat, wd),
                   "dev_target": category_rate(ditems, dresp, k, r4lib.DEV_RUNS, cat, wd),
                   "hid_target_parent": category_rate(hitems, hresp, p, list(seqlib.TRUTH), cat, wh),
                   "hid_target": category_rate(hitems, hresp, k, list(seqlib.TRUTH), cat, wh)}
            for q, (e, lo, hi) in boot_delta(data, k, p, rng).items():
                row[q], row[q + "_lo"], row[q + "_hi"] = e, lo, hi
            gr = list(seqlib.GATE)       # what the gates observe: the change on the three gate-pool runs
            dg = data.hid[k][:, gr].mean(1) - data.hid[p][:, gr].mean(1)
            row["d_pop_gatepool"] = float(data.w_hid @ dg)
            for j, l in enumerate(LANGS):
                row[f"d_{l}_gatepool"] = float(data.lang_w[j] @ dg[data.lang_items[j]])
            row["regression_vs_parent"] = row["d_pop"] > seqlib.EPS or max(row[f"d_{l}"] for l in LANGS) > seqlib.EPS_LANG
            row["improvement_vs_parent"] = row["d_pop"] < -seqlib.EPS
            for policy, g in steps[steps.candidate == v["name"]].groupby("policy"):     # primary sequence
                row[f"block_{policy}"] = g.block.mean()
            for policy, g in stc[stc.candidate == v["name"]].groupby("policy"):       # clustered tests
                row[f"block_{policy}_clustered"] = g.block.mean()
            props.append(row)
    (ROOT / "results/sequential").mkdir(parents=True, exist_ok=True)
    pd.DataFrame(vrows).to_csv(ROOT / "results/sequential/R4_versions.csv", index=False)
    pd.DataFrame(props).to_csv(ROOT / "results/sequential/R4_proposals.csv", index=False)
    pd.concat(pols).to_csv(ROOT / "results/sequential/R4_policies.csv", index=False)
    pd.concat(steps_all).to_csv(ROOT / "results/sequential/R4_steps.csv", index=False)
    print(pd.DataFrame(props).round(3).to_string())
    print(pd.concat(pols).round(3).to_string())


if __name__ == "__main__":
    main()
