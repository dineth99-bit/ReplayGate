"""How much do the main comparisons depend on models that many transitions share?

The intervals of the benchmark resample candidate configurations. Transitions also share the deployed version, the
checkpoint behind several quantized versions, and the model family. Two checks of six main comparisons, with the stored decisions:

  clusters.csv   the interval of each comparison when other units are resampled: candidate configurations (as in the paper), the
                 eight checkpoints of the candidates, and pairs of deployed and candidate checkpoint
  leave_out.csv  each comparison without one deployed model, one model family (as deployed model or candidate), one candidate
                 checkpoint, or one dataset

Both keep the four deployed models, three families and five datasets of the benchmark. They do not show what other models would do.
Usage: python experiments/benchmark/dependence.py"""
import re

import numpy as np
import pandas as pd

from replaygate.benchmark.metrics import Scorer, interval, load_labels
from replaygate.benchmark.world import ROOT

OUT = ROOT / "results/benchmark"
CLAIMS = [("replay", "language+recurrence", 250, "decision_error"), ("replay", "stratified", 4000, "decision_error"),
          ("replay", "stratified", 4000, "blocked_harmless"), ("representative", "stratified", 4000, "shipped_hidden"),
          ("replay + check", "stratified", 4000, "decision_error"), ("fixed questions", "replay + check", 4000, "decision_error")]


def checkpoint(config: str) -> str:
    """qwen3-8b-q4 -> qwen3-8b: the checkpoint without precision, retriever or prompt. The model trained for 4-bit weights
    (gemma3-12b-qat) is a checkpoint of its own."""
    return config if config.endswith("-qat") else re.sub(r"-(bf16|q8|q4|k2)(-fix)?$", "", config)


def family(config: str) -> str:
    return re.match(r"qwen3|gemma3|llama3", config).group()


if __name__ == "__main__":
    L = load_labels()
    L["base_ck"], L["cand_ck"] = L["baseline"].map(checkpoint), L["candidate"].map(checkpoint)
    files = [OUT / "decisions.csv", *(ROOT / f"results/gates/{g}/decisions.csv" for g in ("replay_check", "fixed_questions"))]
    D = pd.concat([pd.read_csv(f) for f in files]).query("traffic == 'english-80' and kind == 'release'")

    def compare(sc: Scorer, claim: tuple) -> np.ndarray:
        first, second, budget, score = claim
        a, b = (sc.draws(sc.align(D[(D["gate"] == g) & (D["budget"] == budget)]))[score] for g in (first, second))
        return a - b

    head = lambda c: dict(zip(("first", "second", "budget", "score"), c))  # noqa: E731
    rows = []
    for unit, key in (("candidate configuration", L["candidate"]), ("candidate checkpoint", L["cand_ck"]), ("pair of checkpoints", L["base_ck"] + ">" + L["cand_ck"])):
        sc = Scorer(L.assign(candidate=key), n_boot=5000)
        for c in CLAIMS:
            v = compare(sc, c)
            lo, hi = interval(v)
            rows.append({"resampled": unit, "units": key.nunique(), **head(c), "diff": float(v[0]), "lo": lo, "hi": hi})
    B = pd.DataFrame(rows)
    B.to_csv(OUT / "clusters.csv", index=False, float_format="%.6g")
    fam = [L["baseline"].map(family), L["candidate"].map(family)]
    without = [("deployed model", k, L["group"] != k) for k in sorted(L["group"].unique())]
    without += [("model family", k, (fam[0] != k) & (fam[1] != k)) for k in sorted(set(fam[0]))]
    without += [("candidate checkpoint", k, L["cand_ck"] != k) for k in sorted(L["cand_ck"].unique())]
    without += [("dataset", k, L["dataset"] != k) for k in L["dataset"].unique()]
    rows = []
    for by, k, keep in without:
        sc = Scorer(L[keep], n_boot=0)
        for c in CLAIMS:
            rows.append({"left_out": by, "part": k, "transitions": int(keep.sum()), "harmless": int((~sc.m["harmful"]).sum()), "hidden": int(sc.m["hidden"].sum()),
                         **head(c), "diff": float(compare(sc, c)[0])})
    O = pd.DataFrame(rows)
    O.to_csv(OUT / "leave_out.csv", index=False, float_format="%.6g")
    name = lambda x: x["first"] + " - " + x["second"] + " " + x["budget"].astype(str) + " " + x["score"]  # noqa: E731
    print(B.assign(claim=name(B), v=[f"{100 * d:.1f} [{100 * a:.1f}, {100 * b:.1f}]" for d, a, b in zip(B["diff"], B["lo"], B["hi"])])
          .pivot(index="claim", columns="resampled", values="v").to_string())
    print(O.assign(claim=name(O)).groupby(["claim", "left_out"], sort=False)["diff"].agg(["min", "max"]).mul(100).round(1).unstack().to_string())
