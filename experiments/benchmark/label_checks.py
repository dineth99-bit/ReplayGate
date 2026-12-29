"""How much do the scores depend on uncertain labels? Three checks, all with the stored decisions of the gates.

1. More runs. For the labels closest to a threshold, 24 later runs per item exist (data/banks/bank_validation.npz). Here they are
   added to the six or seven reference runs in every language where both versions have them, so most changes rest on 30 or 31
   runs per item. No gate has seen any of these runs.
2. Simultaneous intervals. A transition has up to six changes (overall and five languages), each with its own 95% interval. With
   Bonferroni intervals, all intervals of a transition hold together with 95% confidence, so fewer labels are certain.
3. Certain and uncertain labels apart, for three groups: harmful quantized versions, harmful switches to another model, and hidden harm.
   A hidden harm is certain if a non-English language certainly gets worse, and strictly certain if in addition the overall
   and the English change certainly stay below their thresholds.

  labels_30_runs.csv   per transition and change: estimates from the reference runs and from all runs, both kinds of interval
  label_checks.csv     scores of every gate under each set of labels
  certain_only.csv     the share of transitions that ship, per group, certainty of the label, gate and budget

Usage: python experiments/benchmark/label_checks.py"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.world import DATASETS, EPS, EPS_LANG, NEW_RUNS, ROOT, later_runs, load_world, releases, tag

OUT, BUDGETS, DRAWS = ROOT / "results/benchmark", (250, 500, 1000, 2000, 4000, 8000), 4000
GATES = ["replay", "replay x3", "representative", "balanced", "per-language", "language+recurrence", "stratified", "replay + check",
         "fixed questions"]
SCORES = ("decision_error", "shipped_harm", "blocked_harmless", "shipped_hidden")


def intervals(job: tuple[str, int]) -> list[dict]:
    """All changes of one transition. The bootstrap draws items within a language and task, and runs within an item."""
    dataset, index = job
    w, later = load_world(dataset), later_runs(dataset)
    names, T, r = [c["name"] for c in w.bank.configs], w.pools.truth, releases(load_world(dataset), "release")[index]
    versions, rng = (r.base, r.cand), np.random.default_rng([tag("label checks"), tag(dataset), index])
    est, ref, draws, runs = {}, {}, {}, {}
    for l, items in w.lang_items.items():
        x = [w.f[v][np.ix_(items, T)].astype(float) for v in versions]
        ref[l] = w.lang_w[l] @ (x[1].mean(axis=1) - x[0].mean(axis=1))
        if all(names[v] in later and l in later[names[v]][1] for v in versions):
            x = [np.concatenate([a, later[names[v]][0][items]], axis=1) for a, v in zip(x, versions)]
        n = runs[l] = x[0].shape[1]
        est[l] = w.lang_w[l] @ (x[1].mean(axis=1) - x[0].mean(axis=1))
        task, weight = np.asarray(w.task_of)[items], w.lang_w[l]
        cells, draws[l] = [np.flatnonzero(task == t) for t in np.unique(task)], np.empty(DRAWS)
        for k in range(DRAWS):
            i = np.concatenate([rng.choice(c, size=len(c)) for c in cells])
            old, new = (np.take_along_axis(a[i], rng.integers(0, n, (len(i), n)), 1).mean(axis=1) for a in x)
            draws[l][k] = weight[i] @ (new - old) / weight[i].sum()
    for d in (est, ref, draws):
        d["pop"] = sum(w.traffic[l] * d[l] for l in w.langs)
    runs["pop"], rows = min(runs.values()), []
    for q in ("pop", *w.langs):
        limit, tail = EPS if q == "pop" else EPS_LANG, 0.025 / len(est)
        row = {"dataset": dataset, "pair": r.name, "quantity": f"d_{q}", "runs": runs[q], "reference": ref[q], "all_runs": est[q]}
        for name, t in (("", 0.025), ("_simultaneous", tail)):
            lo, hi = np.quantile(draws[q], [t, 1 - t])
            row |= {f"lo{name}": lo, f"hi{name}": hi, f"class{name}": "regression" if lo > limit else "absence" if hi <= limit else "uncertain"}
        rows.append(row)
    return rows


def with_labels(lab: pd.DataFrame, new: pd.DataFrame, estimate: str, classes: str) -> pd.DataFrame:
    """The label table with other estimates and classes."""
    lab = lab.set_index(["dataset", "pair"]).copy()
    for q, x in new.groupby("quantity"):
        x = x.set_index(["dataset", "pair"])
        lab[q], lab["c" + q[1:]] = x[estimate].reindex(lab.index), x[classes].reindex(lab.index)
    return lab.reset_index()


if __name__ == "__main__":
    jobs = [(ds, i) for ds in DATASETS for i in range(len(releases(load_world(ds), "release")))]
    with ProcessPoolExecutor(48) as ex:
        N = pd.DataFrame([x for part in ex.map(intervals, jobs) for x in part])
    N.to_csv(OUT / "labels_30_runs.csv", index=False, float_format="%.6g")
    L = load_labels()
    files = [OUT / "decisions.csv", *(ROOT / f"results/gates/{g}/decisions.csv" for g in ("replay_check", "fixed_questions"))]
    D = pd.concat([pd.read_csv(f) for f in files]).query("traffic == 'english-80' and kind == 'release'")
    D = D[D["gate"].isin(GATES)]
    sets = {"released": L, "all runs": with_labels(L, N, "all_runs", "class"), "simultaneous": with_labels(L, N, "all_runs", "class_simultaneous")}
    rows, S = [], {k: Scorer(v) for k, v in sets.items()}
    for name, sc in S.items():
        m, m0 = sc.m, S["released"].m
        n = {"harmful": int(m["harmful"].sum()), "harmless": int((~m["harmful"]).sum()), "certain_harmful": int(m["harmful_certified"].sum()),
             "certain_harmless": int(m["harmless_certified"].sum()), "to_harmful": int((m["harmful"] & ~m0["harmful"]).sum()),
             "to_harmless": int((~m["harmful"] & m0["harmful"]).sum())}
        for (g, b), x in D[D["budget"].isin(BUDGETS)].groupby(["gate", "budget"]):
            d, row = sc.draws(sc.align(x)), {"labels": name, "gate": g, "budget": b, **n}
            for s in (*SCORES, "decision_error_certified"):
                row[s], (row[f"{s}_lo"], row[f"{s}_hi"]) = float(d[s][0]), interval(d[s])
            rows.append(row)
    C = pd.DataFrame(rows)
    C.to_csv(OUT / "label_checks.csv", index=False, float_format="%.6g")

    sc = S["released"]
    m, change = sc.m, sc.lab["change"].to_numpy()
    strict = m["hidden_certified"] & (sc.lab["c_pop"] == "absence").to_numpy() & (sc.lab["c_en"] == "absence").to_numpy()
    groups = {(name, part): mask & keep for name, mask in (("quantization", change == "quantization"), ("another model", change == "model_swap"))
              for part, keep in (("all", m["harmful"]), ("certain", m["harmful_certified"]), ("uncertain", m["harmful"] & ~m["harmful_certified"]))}
    groups |= {("hidden harm", "all"): m["hidden"], ("hidden harm", "certain"): m["hidden_certified"],
               ("hidden harm", "uncertain"): m["hidden"] & ~m["hidden_certified"], ("hidden harm", "strictly certain"): strict}
    rows = []
    for (g, b), x in D[D["budget"].isin(BUDGETS)].groupby(["gate", "budget"]):
        ship = 1 - sc.align(x)
        for (name, part), mask in groups.items():
            d = sc._rate(ship, mask)
            lo, hi = interval(d)
            rows.append({"group": name, "labels": part, "transitions": int(mask.sum()), "gate": g, "budget": b, "shipped": float(d[0]), "lo": lo, "hi": hi})
    Q = pd.DataFrame(rows)
    Q.to_csv(OUT / "certain_only.csv", index=False, float_format="%.6g")
    print(C.drop_duplicates("labels")[["labels", *n]].to_string(index=False))
    print(C[C["budget"].isin([250, 1000, 4000])].pivot_table(index=["budget", "gate"], columns="labels", values=["decision_error", "decision_error_certified"],
                                                             sort=False).mul(100).round(1).to_string())
    print(Q[Q["budget"] == 4000].pivot_table(index=["group", "labels", "transitions"], columns="gate", values="shipped", sort=False).mul(100).round(1).to_string())
