"""Figures (matplotlib only). Every rate is drawn with its interval."""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

GATE_ORDER = ["G0_raw_stale", "G1_stale_mcnemar", "G2_fresh_replay", "G3_representative",
              "G3L_per_language", "G4_stratified_fixed_alpha", "G4_stratified", "G4_stratified_anytime"]


def _label(gate, policy):
    return gate if policy in ("-", None) or (isinstance(policy, float) and np.isnan(policy)) else f"{gate}\n[{policy}]"


def _ordered(df):
    df = df.copy()
    df["_o"] = df["gate"].map({g: i for i, g in enumerate(GATE_ORDER)}).fillna(99)
    return df.sort_values(["_o", "policy"]).drop(columns="_o")


def rate_bars(df: pd.DataFrame, out: Path, title: str, ref: float | None = None, ylabel: str = "rate") -> None:
    if df.empty:
        return
    modes = sorted(df["mode"].unique())
    fig, axes = plt.subplots(1, len(modes), figsize=(max(9, 0.45 * len(df) / len(modes) + 4) * len(modes) / 1.6, 4.6),
                             squeeze=False)
    for ax, mode in zip(axes[0], modes):
        d = _ordered(df[df["mode"] == mode])
        x = np.arange(len(d))
        lo = (d["rate"] - d["ci_low"]).clip(lower=0).fillna(0)
        hi = (d["ci_high"] - d["rate"]).clip(lower=0).fillna(0)
        ax.bar(x, d["rate"], yerr=[lo, hi], capsize=2, color="#4C78A8")
        ax.set_xticks(x)
        ax.set_xticklabels([_label(g, p) for g, p in zip(d["gate"], d["policy"])], rotation=70, ha="right", fontsize=6.5)
        if ref is not None:
            ax.axhline(ref, color="crimson", ls="--", lw=0.9)
        ax.set_ylim(0, 1)
        ax.set_ylabel(ylabel)
        ax.set_title(f"{title} — mode {mode}", fontsize=10)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def heatmaps(mats: dict[str, pd.DataFrame], out: Path, title: str, xlabel: str, ylabel: str) -> None:
    if not mats:
        return
    keys = list(mats)
    cols = min(4, len(keys))
    rows = int(np.ceil(len(keys) / cols))
    n_r = max(m.shape[0] for m in mats.values())
    n_c = max(m.shape[1] for m in mats.values())
    label_w = max(len(str(i)) for m in mats.values() for i in m.index) * 0.07
    fig, axes = plt.subplots(rows, cols, figsize=(cols * (1.2 + label_w + 0.55 * n_c), rows * (1.6 + 0.32 * n_r)),
                             squeeze=False, layout="constrained")
    for ax in axes.flat[len(keys):]:
        ax.axis("off")
    im = None
    for ax, k in zip(axes.flat, keys):
        m = mats[k]
        im = ax.imshow(m.values.astype(float), vmin=0, vmax=1, cmap="viridis")
        ax.set_xticks(range(m.shape[1]))
        ax.set_xticklabels(m.columns, rotation=45, ha="right", fontsize=7)
        ax.set_yticks(range(m.shape[0]))
        ax.set_yticklabels(m.index, fontsize=7)
        ax.set_xlabel(xlabel, fontsize=8)
        ax.set_ylabel(ylabel, fontsize=8)
        ax.set_title(k, fontsize=9)
        for i in range(m.shape[0]):
            for j in range(m.shape[1]):
                v = float(m.values[i, j])
                if np.isfinite(v):
                    ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=6.5, color="white" if v < 0.6 else "black")
    fig.suptitle(title, fontsize=11)
    if im is not None:
        fig.colorbar(im, ax=axes.ravel().tolist(), shrink=0.6)
    fig.savefig(out, dpi=150)
    plt.close(fig)


def language_blind_heatmap(lb: pd.DataFrame, out: Path) -> None:
    if lb.empty:
        return
    mats = {}
    for mode, g in lb.groupby("mode"):
        g = g.copy()
        g["row"] = [_label(a, b).replace("\n", " ") for a, b in zip(g["gate"], g["policy"])]
        mats[f"mode {mode}"] = g.pivot_table(index="row", columns="language", values="rate")
    heatmaps(mats, out, "Language-blind miss rate (pass despite > eps_lang regression in that language)",
             "regressed language", "gate [suite policy]")


def skew_plot(sk: pd.DataFrame, out: Path) -> None:
    if sk.empty:
        return
    modes = sorted(sk["mode"].unique())
    fig, axes = plt.subplots(1, len(modes), figsize=(6 * len(modes), 4.2), squeeze=False)
    for ax, mode in zip(axes[0], modes):
        d = sk[sk["mode"] == mode]
        for (gate, lang), g in d.groupby(["gate", "language"]):
            g = g.sort_values("en_share")
            ax.errorbar(g["en_share"], g["rate"], yerr=[(g["rate"] - g["ci_low"]).fillna(0), (g["ci_high"] - g["rate"]).fillna(0)],
                        marker="o", capsize=2, label=f"{gate} / {lang}", ls="-" if "G2" in gate else "--")
        ax.set_xlabel("English share of production traffic")
        ax.set_ylabel("miss rate on that language's regressions")
        ax.set_ylim(0, 1)
        ax.set_title(f"Traffic skew — mode {mode}", fontsize=10)
        ax.legend(fontsize=6.5)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def suite_size_plot(ss: pd.DataFrame, out: Path) -> None:
    if ss.empty:
        return
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for (mode, pol), g in ss.groupby(["mode", "policy"]):
        g = g.sort_values("size")
        axes[0].plot(g["size"], g["est_sd_within_pair"], marker="o", label=f"{pol}, mode {mode}")
        axes[1].plot(g["size"], g["disagreement_population"], marker="o", label=f"{pol}, mode {mode}: disagreement")
        axes[1].plot(g["size"], g["mean_abs_gap_est_vs_pop"], marker="s", ls="--", label=f"{pol}, mode {mode}: |est - d_pop|")
    axes[0].set_title("Replay estimate gets more precise...", fontsize=10)
    axes[0].set_ylabel("SD of replay estimate (within pair)")
    axes[1].set_title("...but not closer to the population answer", fontsize=10)
    for ax in axes:
        ax.set_xscale("log")
        ax.set_xlabel("replay suite size")
        ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def pair_deltas(truth: pd.DataFrame, out: Path) -> None:
    if truth.empty:
        return
    lang_cols = [c for c in truth.columns if c.startswith("d_") and c != "d_pop"]
    mats = {}
    for (mode, group), g in truth.groupby(["mode", "group"]):
        m = g.set_index("pair")[["d_pop"] + lang_cols]
        m.columns = ["traffic-weighted"] + [c[2:] for c in lang_cols]
        mats[f"{group} ({mode})"] = m
    keys = list(mats)
    fig, axes = plt.subplots(1, len(keys), figsize=(5.2 * len(keys), 0.5 * max(len(m) for m in mats.values()) + 2), squeeze=False)
    for ax, k in zip(axes[0], keys):
        m = mats[k]
        v = np.nanmax(np.abs(m.values)) or 0.01
        im = ax.imshow(m.values, cmap="RdBu_r", vmin=-v, vmax=v)
        ax.set_xticks(range(m.shape[1]))
        ax.set_xticklabels(m.columns, rotation=45, ha="right", fontsize=7)
        ax.set_yticks(range(m.shape[0]))
        ax.set_yticklabels(m.index, fontsize=7)
        ax.set_title(k, fontsize=9)
        for i in range(m.shape[0]):
            for j in range(m.shape[1]):
                ax.text(j, i, f"{100 * m.values[i, j]:+.1f}", ha="center", va="center", fontsize=6.5)
        fig.colorbar(im, ax=ax, shrink=0.7)
    fig.suptitle("True change in failure rate, percentage points (positive = worse)", fontsize=10)
    fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(fig)


def budget_plot(bd: pd.DataFrame, out: Path) -> None:
    if bd.empty:
        return
    d = bd[bd["mode"] == sorted(bd["mode"].unique())[0]]
    langs = sorted(d["language"].unique())
    fig, axes = plt.subplots(1, len(langs), figsize=(4.2 * len(langs), 3.8), squeeze=False)
    for ax, l in zip(axes[0], langs):
        g = d[d["language"] == l]
        for key, h in g.groupby(["gate", "floor"], dropna=False):
            gate, floor = key
            h = h.sort_values("budget")
            lab = gate if (isinstance(floor, float) and np.isnan(floor)) else f"{gate}, floor {floor}"
            ax.errorbar(h["budget"], h["rate"], yerr=[(h["rate"] - h["ci_low"]).fillna(0), (h["ci_high"] - h["rate"]).fillna(0)],
                        marker="o", capsize=2, label=lab, ls="--" if gate.startswith("G3") else "-")
        ax.set_xscale("log")
        ax.set_ylim(0, 1)
        ax.set_title(f"regressions in {l}", fontsize=10)
        ax.set_xlabel("paired units per release")
        ax.set_ylabel("miss rate")
        ax.legend(fontsize=6)
    fig.suptitle("Cost of language coverage", fontsize=11)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)


def cross_dataset_plot(cd: pd.DataFrame, out: Path) -> None:
    if cd.empty:
        return
    metrics = [m for m in dict.fromkeys(cd["metric"]) if not m.startswith("RTM")]
    datasets = list(dict.fromkeys(cd["dataset"]))
    modes = sorted(cd["mode"].unique())
    fig, axes = plt.subplots(len(modes), 1, figsize=(max(12, 1.1 * len(metrics) * len(datasets) / 2), 5 * len(modes)),
                             squeeze=False)
    width = 0.8 / len(datasets)
    for ax, mode in zip(axes[:, 0], modes):
        d = cd[cd["mode"] == mode]
        x = np.arange(len(metrics))
        for j, name in enumerate(datasets):
            g = d[d["dataset"] == name].set_index("metric").reindex(metrics)
            lo = (g["value"] - g["ci_low"]).clip(lower=0).fillna(0)
            hi = (g["ci_high"] - g["value"]).clip(lower=0).fillna(0)
            ax.bar(x + j * width, g["value"], width, yerr=[lo, hi], capsize=1.5, label=name)
        ax.set_xticks(x + width * (len(datasets) - 1) / 2)
        ax.set_xticklabels(metrics, rotation=40, ha="right", fontsize=7)
        ax.set_ylim(0, 1)
        ax.axhline(0.05, color="crimson", ls="--", lw=0.8)
        ax.set_title(f"Do the effects replicate across datasets? (mode {mode})", fontsize=10)
        ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)
