"""Simulated outcome bank with the same format as a real one.

Use it to test the analysis end to end and to plan sample sizes. It is not evidence.
Its knobs are the hypotheses the real bank will confirm or refute:
  * lang_offset            low-resource languages fail more at baseline
  * lang_multiplier        a change (e.g. quantization) hurts some languages more
  * cross_lingual_rho      whether the SAME cases are fragile in every language
                           (high -> cross-rendered replay should transfer; low -> it should not)
  * family_rho             how similar two model families' failures are
"""
from __future__ import annotations

import copy

import numpy as np
import pandas as pd
from scipy.special import expit

from .store import ITEM_FIELDS, Bank

DEFAULT_SIM = {
    "base_fail_rate": 0.25,
    "temperature": 0.7,
    "case_sd": 1.6, "case_lang_sd": 1.0, "item_sd": 0.6,
    "cross_lingual_rho": 0.6,
    "lang_offset": {"en": -0.6, "es": -0.3, "zh": 0.0, "hi": 0.5, "sw": 1.2},
    "task_offset": {"arithmetic": -0.3, "lookup": 0.3},
    "parse_fail": {"en": 0.005, "es": 0.008, "zh": 0.01, "hi": 0.02, "sw": 0.03},
    "churn_default": 0.25,
    "lang_multiplier": {
        "quantization": {"en": 0.4, "es": 0.7, "zh": 1.6, "hi": 2.0, "sw": 2.4},
        "model_size": {"en": 0.8, "es": 0.9, "zh": 1.1, "hi": 1.3, "sw": 1.5},
    },
    "families": [
        {"name": "simA", "prefix": "A", "family_rho": 1.0, "offset": 0.0},
        {"name": "simB", "prefix": "B", "family_rho": 0.6, "offset": 0.2},
    ],
    "candidates": [
        {"suffix": "q8", "mechanism": "quantization", "effect": 0.15},
        {"suffix": "q4", "mechanism": "quantization", "effect": 0.7},
        # quantization calibrated on English text: English recovers, other languages pay
        {"suffix": "q4en", "mechanism": "quantization", "effect": 0.7,
         "lang_mult": {"en": -0.6, "es": 0.3, "zh": 1.6, "hi": 2.0, "sw": 2.4}},
        {"suffix": "small", "mechanism": "model_size", "effect": 0.8},
        {"suffix": "cot", "mechanism": "prompt", "effect": -0.4, "churn": 0.7, "tasks": ["arithmetic"]},
        {"suffix": "k2", "mechanism": "retriever", "effect": 2.0, "tasks": ["lookup"]},
    ],
}
MECH_ORDER = ["quantization", "model_size", "model_swap", "prompt", "retriever"]


def simulate_bank(items: list[dict] | pd.DataFrame, spec: dict | None = None, runs: int = 24, t0_runs: int = 3,
                  seed: int = 0) -> Bank:
    spec = copy.deepcopy(spec or DEFAULT_SIM)
    df = pd.DataFrame(items) if not isinstance(items, pd.DataFrame) else items.copy()
    rng = np.random.default_rng(seed)
    n = len(df)
    T = spec["temperature"]
    case_codes, case_idx = np.unique(df["case_id"], return_inverse=True)
    cl_codes, cl_idx = np.unique(df["case_id"] + "|" + df["language"], return_inverse=True)
    lang = df["language"].to_numpy()
    task = df["task"].to_numpy()
    nm = len(MECH_ORDER)
    rho = spec["cross_lingual_rho"]

    def difficulty(r):
        return (spec["case_sd"] * r.standard_normal(len(case_codes))[case_idx]
                + spec["case_lang_sd"] * r.standard_normal(len(cl_codes))[cl_idx]
                + spec["item_sd"] * r.standard_normal(n))

    d_shared, d_alt = difficulty(rng), difficulty(rng)
    u_case = rng.standard_normal((len(case_codes), nm))[case_idx]
    u_cl = rng.standard_normal((len(cl_codes), nm))[cl_idx]
    sens = np.maximum(rho * u_case + np.sqrt(1 - rho**2) * u_cl, 0.0)  # which items a change hurts
    offset = (np.array([spec["lang_offset"].get(l, 0.0) for l in lang])
              + np.array([spec["task_offset"].get(t, 0.0) for t in task]))

    configs, logits = [], []
    for fam in spec["families"]:
        r = fam["family_rho"]
        base = r * d_shared + np.sqrt(1 - r**2) * d_alt + offset + fam["offset"]
        configs.append({"name": f"{fam['prefix']}-fp16", "family": fam["name"], "mechanism": None})
        logits.append(base.copy())
        for cand in spec["candidates"]:
            m = MECH_ORDER.index(cand["mechanism"])
            lm = cand.get("lang_mult") or spec["lang_multiplier"].get(cand["mechanism"], {})
            mult = np.array([lm.get(l, 1.0) for l in lang])
            applies = np.isin(task, cand.get("tasks", list(set(task)))).astype(float)
            churn = cand.get("churn", spec["churn_default"])
            x = base + cand["effect"] * mult * sens[:, m] * applies + churn * rng.standard_normal(n)
            configs.append({"name": f"{fam['prefix']}-{cand['suffix']}", "family": fam["name"],
                            "mechanism": cand["mechanism"]})
            logits.append(x)
    L = np.array(logits)

    # calibrate a global intercept so the first baseline hits base_fail_rate (uniform over items)
    lo, hi = -20.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if expit((L[0] + mid) / T).mean() > spec["base_fail_rate"]:
            hi = mid
        else:
            lo = mid
    L = L + (lo + hi) / 2

    pf = np.array([spec["parse_fail"].get(l, 0.0) for l in lang])
    fails, parsed = {}, {}
    p = expit(L / T)[:, :, None]
    unp = rng.random((len(configs), n, runs)) < pf[None, :, None]
    fails["t"] = ((rng.random((len(configs), n, runs)) < p) | unp).astype(np.uint8)
    parsed["t"] = (~unp).astype(np.uint8)
    if t0_runs > 0:
        det = (L > 0)[:, :, None].repeat(t0_runs, axis=2)
        unp0 = (rng.random((len(configs), n, 1)) < pf[None, :, None]).repeat(t0_runs, axis=2)
        fails["t0"] = (det | unp0).astype(np.uint8)
        parsed["t0"] = (~unp0).astype(np.uint8)

    groups = []
    prefixes = [f["prefix"] for f in spec["families"]]
    for fam in spec["families"]:
        cands = [f"{fam['prefix']}-{c['suffix']}" for c in spec["candidates"]]
        others = [f"{p}-fp16" for p in prefixes if p != fam["prefix"]]
        groups.append({"name": fam["name"], "baseline": f"{fam['prefix']}-fp16", "candidates": cands + others,
                       "mechanisms": {o: "model_swap" for o in others}})  # other family's baseline = model swap

    item_df = df.reindex(columns=ITEM_FIELDS)
    return Bank(items=item_df, configs=configs, groups=groups, fails=fails, parsed=parsed,
                temperatures={"t": T, "t0": 0.0} if t0_runs > 0 else {"t": T},
                manifest={"source": "simulator", "spec": spec, "seed": seed})
