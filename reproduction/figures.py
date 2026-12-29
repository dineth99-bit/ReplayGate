"""Figures of the benchmark paper. generate_tables.py calls draw() with the result tables."""
from __future__ import annotations

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

from replaygate.benchmark.world import load_world  # noqa: E402

INK, MUTED, GRID = "#222222", "#666666", "#ececec"
POOL = {"select": "#8f8f8f", "gate": "#2b2b2b", "truth": "#7a3db8"}
COL = {"replay x3": "#14519f", "replay": "#5aa7ee", "language+recurrence": "#d43d2a", "per-language": "#00a383", "balanced": "#e39a00",
       "representative": "#7a7a7a"}
MARK = {"replay x3": "o", "replay": "s", "language+recurrence": "^", "per-language": "D", "balanced": "v", "representative": "P"}
LEG = {"replay x3": "replay ×3", "replay": "replay", "language+recurrence": "language + recurrence", "balanced": "balanced test set",
       "per-language": "per language", "representative": "representative"}
ORDER = ("representative", "per-language", "balanced", "language+recurrence", "replay", "replay x3")       # drawn first to last
STYLE = {"font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"], "font.monospace": ["Liberation Mono", "DejaVu Sans Mono"],
         "font.size": 7.5, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.7, "axes.edgecolor": "#444444",
         "xtick.color": "#444444", "ytick.color": "#444444", "axes.labelcolor": INK, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
         "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.labelsize": 7, "ytick.labelsize": 7, "pdf.fonttype": 42,
         "svg.fonttype": "none", "legend.frameon": False}


def save(fig, out, name: str) -> str:
    fig.savefig(out / f"fig_{name}.pdf", metadata={"CreationDate": None})
    fig.savefig(out / f"fig_{name}.png", dpi=220)
    plt.close(fig)
    return f"fig_{name}"


def title(ax, text: str) -> None:
    ax.set_title(text, loc="left", x=0.0, fontsize=8, fontweight="bold", color=INK, pad=5)


def legend(fig, y: float) -> None:
    fig.legend(handles=[Line2D([], [], color=COL[g], marker=MARK[g], ms=4.6, mec="white", mew=0.6, lw=1.7, label=LEG[g]) for g in LEG],
               loc="upper center", bbox_to_anchor=(0.5, y), ncol=6, fontsize=7.4, handlelength=1.8, columnspacing=1.5, handletextpad=0.5)


def cost(out, scores, budgets) -> str:
    """The two kinds of error, and their mean, against the call budget."""
    H = 1.78                       # inches; the margins below are inches as well, so the type keeps its size
    fig = plt.figure(figsize=(7.0, H))
    parts = (("shipped_harm", "a  Harmful transitions shipped", 100), ("blocked_harmless", "b  Harmless transitions blocked", 30),
             ("decision_error", "c  Decision error (mean of a and b)", 50))
    for i, (sc, text, top) in enumerate(parts):
        ax = fig.add_axes([0.047 + i * 0.331, 0.363 / H, 0.282, (H - 0.363 - 0.429) / H])
        ax.set_xscale("log", base=2)
        ax.yaxis.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        for g in ORDER:
            ax.plot(budgets, [100 * scores.loc[(g, b), sc] for b in budgets], color=COL[g], lw=2.0 if g == "replay x3" else 1.5, marker=MARK[g],
                    ms=4.8 if g == "replay x3" else 4.2, mec="white", mew=0.6, solid_capstyle="round", zorder=4 if g.startswith("replay") else 3)
        ax.set_xticks(budgets, [f"{b}" if b < 1000 else f"{b // 1000}k" for b in budgets])
        ax.minorticks_off()
        ax.set_xlim(43, 9400)
        ax.set_ylim(0, top)
        ticks = [int(t) for t in np.linspace(0, top, 6 if top != 30 else 4)]
        ax.set_yticks(ticks, [f"{t}%" for t in ticks])
        title(ax, text)
        ax.set_xlabel("Model calls allowed per decision", labelpad=2)
    legend(fig, 1.015)
    return save(fig, out, "cost")


def tradeoff(out, curve, info, labels) -> str:
    """Both kinds of error at every error level, and what the replay suite shows against the reference estimate."""
    H = 1.92
    low, high = 0.364 / H, (H - 0.364 - 0.4465) / H
    fig = plt.figure(figsize=(7.0, H))
    for i, b in enumerate((250, 4000)):
        ax = fig.add_axes([0.058 + i * 0.325, low, 0.262, high])
        ax.plot([0, 100], [100, 0], color="#9a9a9a", lw=1.0, ls=(0, (5, 3)), zorder=1)
        ax.grid(True, color=GRID, lw=0.6)
        ax.set_axisbelow(True)
        for g in ORDER:
            x = curve[(curve["gate"] == g) & (curve["budget"] == b)].sort_values("alpha")
            h, s = 100 * x["blocked_harmless"].to_numpy(), 100 * x["shipped_harm"].to_numpy()
            ax.plot([0, *h], [100, *s], color=COL[g], lw=1.5, zorder=3, solid_capstyle="round")
            five = x["alpha"].to_numpy() == 0.05
            ax.plot(h[five], s[five], color=COL[g], marker=MARK[g], ms=6.2, mec="white", mew=0.9, ls="", zorder=5)
        ax.set_xlim(-1.2, 60)
        ax.set_ylim(0, 100)
        ax.set_xticks(range(0, 61, 20))
        ax.set_yticks(range(0, 101, 20))
        a, b2 = ax.transData.transform((0, 100)), ax.transData.transform((60, 40))
        ax.text(44, 59, "coin flip", fontsize=6.6, color=MUTED, rotation=np.degrees(np.arctan2(b2[1] - a[1], b2[0] - a[0])), ha="center",
                va="bottom", rotation_mode="anchor")
        title(ax, f"{'ab'[i]}  {b:,} calls, every error level")
        ax.set_xlabel("Harmless transitions blocked (%)", labelpad=2)
        if i == 0:
            ax.set_ylabel("Harmful transitions shipped (%)", labelpad=2)
    ax = fig.add_axes([0.735, low, 0.255, high])
    s = info[info["source"] == "replay suite"].merge(labels[["dataset", "pair"]], on=["dataset", "pair"])
    x, y = 100 * s["true_change"].to_numpy(), 100 * s["change"].to_numpy()
    odd = (x < -1) & (y > 0)
    lo, hi = -20, 44
    ax.add_patch(Rectangle((lo, 0), -1 - lo, 90, color="#f1e9f8", lw=0, zorder=0))
    ax.plot([lo, hi], [lo, hi], color="#9a9a9a", lw=1.0, ls=(0, (5, 3)), zorder=1)
    ax.axhline(0, color="#bdbdbd", lw=0.7, zorder=1)
    ax.axvline(0, color="#bdbdbd", lw=0.7, zorder=1)
    ax.scatter(x[~odd], y[~odd], s=13, color="#a9a9a9", lw=0.5, ec="white", zorder=3)
    ax.scatter(x[odd], y[odd], s=17, color=POOL["truth"], lw=0.5, ec="white", zorder=4)
    ax.set_xlim(lo, hi)
    ax.set_ylim(-32, 82)
    ax.set_yticks(range(-20, 81, 20))
    ax.set_xticks((-20, 0, 20, 40))
    ax.text(lo + 0.9, 80, f"better\nfor users,\nworse on\nthe suite:\n{int(odd.sum())} of {int((x < -1).sum())}", fontsize=6.8, color=INK, va="top", ha="left", linespacing=1.15)
    ax.text(38, 29, "equal", fontsize=6.6, color=MUTED, ha="center", va="top")
    title(ax, "c  The suite against the reference")
    ax.set_xlabel("Reference change for users (points)", labelpad=2)
    ax.set_ylabel("Change on the suite (points)", labelpad=1)
    legend(fig, 1.012)
    assert x.min() >= lo and x.max() <= hi and y.min() >= -32 and y.max() <= 82, (x.min(), x.max(), y.min(), y.max())
    return save(fig, out, "tradeoff")


def _box(ax, x, y, w, h, fc="white", ec="#c8c8c8", lw=0.7, r=0.04):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw))


def _arrow(ax, a, b, lw=1.2, scale=8.5, color="#555555"):
    ax.annotate("", b, a, arrowprops={"arrowstyle": "-|>", "lw": lw, "color": color, "mutation_scale": scale, "shrinkA": 0, "shrinkB": 0})


def overview(out, labels, decisions, example, bank) -> str:
    """Figure 1: one update that hides harm, how the benchmark replays the decision, and how four gates decide.
    bank: {"responses": ..., "configurations": ..., "datasets": ..., "languages": ...}."""
    dataset, pair = example
    w = load_world(dataset)
    W, H = 7.0, 2.36
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")
    cards = ((0.03, 2.12), (2.33, 2.56), (5.07, 1.90))
    heads = ("a  An update can hide harm", "b  ReplayGate replays the decision", "c  Gates decide differently")
    texts = []                                                           # (text object, card) for the layout check below

    def put(card, x, y, s, size=7.0, color=INK, **kw):
        texts.append((ax.text(cards[card][0] + x, y, s, fontsize=size, color=color, va=kw.pop("va", "center"), **kw), card))

    for k, ((x, wd), text) in enumerate(zip(cards, heads)):
        _box(ax, x, 0.03, wd, H - 0.06, fc="#fafafa", ec="#d4d4d4", lw=0.8, r=0.05)
        put(k, 0.10, H - 0.19, text, 8.5, fontweight="bold")
    for x in (2.15, 4.89):
        _arrow(ax, (x + 0.015, 1.16), (x + 0.165, 1.16), lw=1.4, scale=10)

    # a: the update and what it does to users, by the reference runs
    x = cards[0][0]
    for k, text in enumerate(("deployed: 16-bit", "candidate: 4-bit")):
        _box(ax, x + 0.10 + k * 1.02, 1.74, 0.90, 0.25)
        put(0, 0.55 + k * 1.02, 1.865, text, 7.0, ha="center")
    _arrow(ax, (x + 1.015, 1.865), (x + 1.105, 1.865), lw=1.0, scale=6.5)
    put(0, 0.10, 1.545, "Change in failure rate (points)", 7.0)
    r = labels.set_index(["dataset", "pair"]).loc[(dataset, pair)]
    names = (("pop", "All users"), ("en", "English"), ("es", "Spanish"), ("zh", "Chinese"), ("hi", "Hindi"), ("sw", "Swahili"))
    zero, scale = x + 1.04, 0.040
    ax.plot([zero, zero], [0.50, 1.445], color="#9a9a9a", lw=0.7)
    for k, (q, n) in enumerate(names):
        y, v = 1.37 - k * 0.158, 100 * r[f"d_{q}"]
        bad = v > (1 if q == "pop" else 2)
        ax.add_patch(Rectangle((zero, y - 0.048), v * scale, 0.096, fc=POOL["truth"], alpha=1.0 if bad else 0.32, lw=0))
        put(0, 0.10, y, n, 7.0, fontweight="bold" if q == "pop" else "normal")
        put(0, zero - x + v * scale + (0.035 if v > 0 else -0.035), y, f"{v:+.1f}".replace("-", "−"), 6.9, ha="left" if v > 0 else "right",
            fontweight="bold" if bad else "normal")
    worst = max((q for q, _ in names[1:]), key=lambda q: r[f"d_{q}"])
    assert r["d_pop"] < 0 < r[f"d_{worst}"], "the example has to improve the average and harm one language"
    put(0, 0.10, 0.235, f"Better on average,\nmuch worse in {dict(names)[worst]}.", 7.3, fontweight="bold", linespacing=1.25)

    # b: the bank, the three pools of runs, the gate and its score
    x = cards[1][0]
    _box(ax, x + 0.10, 1.67, 2.36, 0.37)
    put(1, 0.19, 1.925, f"{bank['responses']:,}", 9.5, fontweight="bold")
    fig.canvas.draw()
    end = texts[-1][0].get_window_extent().transformed(ax.transData.inverted()).x1
    put(1, end - x + 0.05, 1.918, "graded responses", 7.4)
    put(1, 0.19, 1.765, f"{bank['configurations']} configurations · {bank['datasets']} datasets · {bank['languages']} languages", 6.8, color=MUTED)
    put(1, 0.10, 1.555, "Runs of every item, in three disjoint pools", 6.8, color=MUTED)
    pools = (("select", "suite runs", "build the suites", 0.10, 0.70), ("gate", "gate runs", "answer the gate", 0.86, 0.70),
             ("truth", "reference runs", "hidden from the gate", 1.64, 0.82))
    side, step = 0.078, 0.089
    for pool, name, use, x0, wd in pools:
        for k in range(len(getattr(w.pools, pool))):
            ax.add_patch(Rectangle((x + x0 + k * step, 1.37), side, side, lw=0, fc=POOL[pool]))
        put(1, x0, 1.255, name, 7.1, fontweight="bold")
        put(1, x0, 1.125, use, 6.7, color=MUTED)
    _box(ax, x + 0.10, 0.36, 1.38, 0.58, ec=POOL["gate"], lw=1.0)
    _box(ax, x + 1.64, 0.36, 0.82, 0.58, ec=POOL["truth"], lw=1.0)
    for x0 in (0.40, 1.16, 2.05):
        _arrow(ax, (x + x0, 1.055), (x + x0, 0.955), lw=1.0, scale=6.5)
    _arrow(ax, (x + 1.49, 0.65), (x + 1.63, 0.65), lw=1.0, scale=6.5)
    put(1, 0.19, 0.80, "Release gate", 7.6, fontweight="bold")
    put(1, 0.19, 0.645, "a fixed budget of model calls", 6.7, color=MUTED)
    put(1, 0.19, 0.50, "decides: ship or block", 6.9)
    put(1, 1.72, 0.80, "Score", 7.6, fontweight="bold")
    put(1, 1.72, 0.645, "was the decision", 6.7, color=MUTED)
    put(1, 1.72, 0.50, "right?", 6.7, color=MUTED)
    put(1, 0.10, 0.19, "The same transitions and budgets for every gate.", 6.8, color=MUTED)

    # c: how often four gates block the update of panel a
    x = cards[2][0]
    d = decisions[(decisions["dataset"] == dataset) & (decisions["pair"] == pair) & (decisions["kind"] == "release") & (decisions["budget"] == 1000)].set_index("gate")
    reps = int(d["n"].iloc[0])
    put(2, 0.10, 1.90, f"Share of {reps} replays in which a gate\nblocks this update (1,000 calls each)", 6.8, color=MUTED, linespacing=1.25)
    start, scale = x + 0.99, 0.0073
    rates = {}
    for k, g in enumerate(("representative", "replay x3", "balanced", "per-language")):
        y, v = 1.49 - k * 0.255, 100 * d.loc[g, "blocks"] / d.loc[g, "n"]
        rates[g] = v
        ax.add_patch(Rectangle((start, y - 0.06), max(v, 0.8) * scale, 0.12, fc=COL[g], lw=0))
        put(2, 0.10, y, LEG[g], 7.0)
        put(2, 0.99 + max(v, 0.8) * scale + 0.035, y, f"{v:.0f}%", 7.0, fontweight="bold")
    ax.plot([start, start], [0.60, 1.60], color="#9a9a9a", lw=0.7)
    low = min(rates, key=rates.get)
    put(2, 0.10, 0.235, ("A sample of average traffic\nnever blocks it." if rates[low] == 0 and low == "representative"
                         else f"The {LEG[low]} gate blocks it\nin {rates[low]:.0f}% of the replays."), 7.3, fontweight="bold", linespacing=1.25)

    fig.canvas.draw()                                                    # no text may leave its card
    for t, k in texts:
        b = t.get_window_extent().transformed(ax.transData.inverted())
        assert cards[k][0] + 0.04 <= b.x0 and b.x1 <= cards[k][0] + cards[k][1] - 0.04, (t.get_text(), round(b.x0, 2), round(b.x1, 2), cards[k])
    return save(fig, out, "overview")


def draw(out, scores, budgets, curve, info, labels, decisions, example, bank) -> list[str]:
    with plt.rc_context(STYLE):
        return [cost(out, scores, budgets), tradeoff(out, curve, info, labels), overview(out, labels, decisions, example, bank)]
