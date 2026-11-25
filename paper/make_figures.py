"""Data figures of the paper, drawn from the result files in one consistent style.

    .venv/bin/python paper/make_figures.py          (from the repository root)

Figures (vector PDF + 300 dpi PNG previews in paper/figures/):
  fig_prediction  Equation 4: (a) in sample, every dataset and configuration; (b) residuals in sample vs out of
                  sample (stored-pool predictions against reruns drawn from fresh runs, our benchmark)
  fig_skew_all    non-English miss rate vs English traffic share, fixed replay vs G4, per dataset
  fig_cost        non-English miss rate vs paired items per decision on our benchmark (G3, G4 floors, G4-prop)
Style: one palette for the whole paper, each gate keeps its colour in every figure (G4 blue, fixed replay orange,
G3 aqua, G4-prop violet; validated with the dataviz palette checker: CVD and normal-vision separation pass; aqua
is below 3:1 contrast, so it always carries a second encoding: dashed line and a legend label). Ranges across the
non-English languages are drawn as thin range bars, never as overlapping bands.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "paper" / "figures"
R = ROOT / "results/main"
DATASETS = [("ours", "Ours"), ("belebele", "Belebele"), ("mgsm", "MGSM-Rev2"), ("global_mmlu", "Global-MMLU"), ("xquad", "XQuAD")]
# palette (validated): gate identity is fixed across figures
G4, REPLAY, G3, G4P = "#2a78d6", "#eb6834", "#1baf7a", "#6250d6"
UNFIXED, FIXED = "#6250d6", "#eb6834"          # suite types in the Equation 4 figure
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8984", "#e4e3df"
FLOOR_BLUES = {0.05: "#9cc3f0", 0.15: "#2a78d6", 0.25: "#12407a"}   # sequential: one hue, light -> dark
COL, FULL = 3.03, 6.3                           # inches: one ACL column, full text width


def style():
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "Nimbus Sans", "Liberation Sans", "DejaVu Sans"],
        "font.size": 7, "axes.titlesize": 7.5, "axes.titleweight": "bold", "axes.labelsize": 7,
        "legend.fontsize": 6.5, "xtick.labelsize": 6.5, "ytick.labelsize": 6.5,
        "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
        "text.color": INK, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5, "lines.linewidth": 1.4,
        "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y",
        "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True, "legend.frameon": False,
        "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
    })


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.pdf")
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print("wrote", OUT / f"{name}.pdf")


def nonen(d: pd.DataFrame, by: list[str]) -> pd.DataFrame:
    d = d[d["language"] != "en"]
    g = d.groupby(by)["rate"]
    return pd.DataFrame({"mean": g.mean(), "lo": g.min(), "hi": g.max()}).reset_index()


def rangebar(ax, x, m, color, dx=0.0, **kw):
    ax.vlines(np.asarray(x) * (1 + dx), m["lo"], m["hi"], color=color, lw=0.8, alpha=0.55, zorder=2)


# ----------------------------------------------------------------------------- Equation 4
def fig_prediction():
    fig, (a, b) = plt.subplots(1, 2, figsize=(FULL, 3.6), gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.45})
    traffic = []
    for key, _ in DATASETS:
        d = pd.read_csv(R / key / "rtm.csv").query("mode == 't'")
        a.scatter(d.predicted_rerun_fail_rate_on_replay, d.observed_rerun_fail_rate_on_replay, s=11, marker="o",
                  color=UNFIXED, edgecolor="white", linewidth=0.35, zorder=3)
        a.scatter(d.predicted_rerun_fail_rate_on_fixed, d.observed_rerun_fail_rate_on_fixed, s=13, marker="^",
                  color=FIXED, edgecolor="white", linewidth=0.35, zorder=3)
        traffic += list(d.traffic_fail_rate)
    a.plot([0, 1], [0, 1], color=MUTED, lw=0.7, ls=(0, (3, 2)), zorder=1)
    a.vlines(traffic, 0, 0.035, color=INK2, lw=0.5, zorder=2)
    a.set(xlim=(0, 1), ylim=(0, 1), xlabel="predicted rerun failure rate (Equation 4)", ylabel="observed rerun failure rate")
    a.set_aspect("equal")
    a.grid(False)
    a.set_title("(a) In sample: all datasets", loc="left")
    a.text(0.97, 0.06, "ticks: traffic failure rate\n(no selection)", ha="right", va="bottom", fontsize=6, color=INK2)
    # (b) residuals, our benchmark, stored (in sample) vs fresh (out of sample)
    o = pd.read_csv(ROOT / "results/fresh_runs/rtm_oos.csv")
    o["label"] = o.config.str.replace("qwen3-30b-a3b", "Q30").str.replace("qwen3-8b", "Q8B").str.replace("qwen3-4b", "Q4B") \
        .str.replace("gemma3-12b", "G12B").str.replace("gemma3-4b", "G4B").str.replace("llama31-8b", "L8B").str.replace("llama32-3b", "L3B") \
        .str.replace("-bf16", "").str.replace("-q8", " 8-bit").str.replace("-q4", " 4-bit").str.replace("-qat", " QAT") \
        .str.replace("-k2", " k2").str.replace("-fix", " fix")
    o = o.drop_duplicates(["config", "policy"]).sort_values(["policy", "pred"])
    o["y"] = np.arange(len(o))[::-1]
    for pol, mk, col in (("replay", "o", UNFIXED), ("replay_fixed", "^", FIXED)):
        s = o[o.policy == pol]
        b.hlines(s.y, s.obs_stored - s.pred, s.obs_fresh - s.pred, color=col, lw=0.8, alpha=0.6, zorder=2)
        b.scatter(s.obs_stored - s.pred, s.y, s=14, marker=mk, facecolor="white", edgecolor=col, linewidth=0.8, zorder=3)
        b.scatter(s.obs_fresh - s.pred, s.y, s=14, marker=mk, color=col, edgecolor="white", linewidth=0.35, zorder=4)
    b.axvline(0, color=MUTED, lw=0.7, ls=(0, (3, 2)), zorder=1)
    b.set_yticks(o.y)
    b.set_yticklabels([f"{l}, {'unfixed' if p == 'replay' else 'fixed'}" for l, p in zip(o.label, o.policy)], fontsize=5.3)
    b.tick_params(axis="y", length=0)
    b.grid(axis="x", color=GRID, lw=0.5)
    b.grid(axis="y", visible=False)
    b.set_xlabel("observed minus predicted rerun failure rate")
    b.set_title("(b) Out of sample: fresh runs, our benchmark", loc="left")
    handles = [Line2D([], [], ls="", marker="o", color=UNFIXED, ms=4, label="unfixed suite (selected on failing)"),
               Line2D([], [], ls="", marker="^", color=FIXED, ms=4, label="fixed suite (selected on passing)"),
               Line2D([], [], ls="", marker="o", markerfacecolor="white", markeredgecolor=INK2, ms=4, label="observed on stored runs (in sample)"),
               Line2D([], [], ls="", marker="o", color=INK2, ms=4, label="observed on fresh runs (out of sample)")]
    fig.legend(handles=handles, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 1.0), handletextpad=0.3, columnspacing=1.4)
    save(fig, "fig_prediction")


# ----------------------------------------------------------------------------- language skew
def fig_skew():
    fig, axes = plt.subplots(1, 5, figsize=(FULL, 1.85), sharey=True)
    top = 0
    for ax, (key, label) in zip(axes, DATASETS):
        d = pd.read_csv(R / key / "skew__replay_fixed.csv").query("mode == 't'")
        for names, color, mk, dx in (({"G2_fresh_replay"}, REPLAY, "o", -0.012), ({"G4_stratified_fixed_alpha", "G4_stratified"}, G4, "s", 0.012)):
            m = nonen(d[d.gate.isin(names)], ["en_share"]).sort_values("en_share")
            rangebar(ax, m.en_share, m, color, dx)
            ax.plot(m.en_share * (1 + dx), m["mean"], "-", marker=mk, ms=3, color=color, zorder=3)
            top = max(top, m.hi.max())
        ax.set_title(label, pad=3)
        ax.set_xlim(0.45, 1.0)
        ax.set_xticks([0.5, 0.7, 0.9])
        ax.set_xticklabels(["50%", "70%", "90%"])
    axes[0].set_ylim(0, min(1, np.ceil((top + 0.02) * 10) / 10))
    axes[0].set_ylabel("non-English miss rate")
    fig.supxlabel("English share of traffic", fontsize=7, y=-0.04)
    handles = [Line2D([], [], color=REPLAY, marker="o", ms=3, label="G2 fixed replay"),
               Line2D([], [], color=G4, marker="s", ms=3, label="G4 stratified (fixed per-release $\\alpha$)"),
               Line2D([], [], color=MUTED, lw=0.8, label="range over non-English languages")]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 0.98), columnspacing=1.6)
    fig.subplots_adjust(wspace=0.12)
    save(fig, "fig_skew_all")


# ----------------------------------------------------------------------------- budget
def fig_cost():
    d = pd.read_csv(R / "ours" / "budget.csv").query("mode == 't'")
    p = pd.read_csv(ROOT / "results/matched/ours/budget_prop_summary.csv").query("mode == 't'")
    p = p[p.gate.str.startswith("G4") & np.isclose(p.floor.astype(float), 0.0)]
    fig, ax = plt.subplots(figsize=(COL, 1.9))
    g3 = nonen(d[d.gate.str.startswith("G3")], ["budget"]).sort_values("budget")
    rangebar(ax, g3.budget, g3, G3, -0.03)
    ax.plot(g3.budget * 0.97, g3["mean"], ls=(0, (4, 2)), marker="D", ms=2.6, color=G3, label="G3 representative")
    m = nonen(p, ["budget"]).sort_values("budget")
    ax.plot(m.budget, m["mean"], ls=(0, (1, 1.2)), marker="v", ms=3, color=G4P, label="G4 without floor (G4-prop)")
    g4 = d[d.gate.str.startswith("G4")]
    for fl, col in FLOOR_BLUES.items():
        m = nonen(g4[np.isclose(g4.floor.astype(float), fl)], ["budget"]).sort_values("budget")
        if fl == 0.15:
            rangebar(ax, m.budget, m, col, 0.03)
        ax.plot(m.budget * (1.03 if fl == 0.15 else 1), m["mean"], "-o", ms=2.6, color=col,
                label=f"G4, floor {fl:.2f}" + (" (as specified)" if fl == 0.15 else ""))
    ax.set_xscale("log", base=2)
    ax.set_xticks([1000, 2000, 4000, 8000])
    ax.set_xticklabels(["1,000", "2,000", "4,000", "8,000"])
    ax.minorticks_off()
    ax.set_ylim(0, None)
    ax.set_xlabel("paired items per release decision")
    ax.set_ylabel("non-English miss rate")
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.28), ncol=2, handlelength=2.2, columnspacing=1.0, fontsize=6)
    save(fig, "fig_cost")


if __name__ == "__main__":
    style()
    fig_prediction()
    fig_skew()
    fig_cost()
