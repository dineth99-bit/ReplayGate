"""Main-text figure (Figure 2): cost vs non-English miss, pooled over datasets, with 95% configuration-bootstrap
intervals, from the item-clustered gate comparisons (results/calibration/CL_metrics.csv). Same palette
and style as make_figures_r3.py.

    .venv/bin/python paper/make_figure_cost_miss.py          (from the repository root)

Points (single decision; G4's components at alpha_1 = 0.025 split as in G4 and renormalised; floor allocation):
  corrected language tests / language + recurrence / full G4 at 300, 500, 1,000 and 2,000 paired units
  fixed replay (G2) at alpha and alpha_1; G3 at 2,000 and 2,050 units
  reference: G4 with the pre-specified unit-level tests (hollow marker)
Writes figures/fig_cost_miss.{pdf,png}."""
from __future__ import annotations

import numpy as np
import pandas as pd

from make_figures import COL, G3, G4, INK2, MUTED, REPLAY, ROOT, plt, save, style

LANG, LANGREC = "#9cc3f0", "#5b9be0"


def fig_cost_miss():
    m = pd.read_csv(ROOT / "results/calibration/CL_metrics.csv").set_index("gate")
    fig, ax = plt.subplots(figsize=(COL, 2.05))

    def series(prefix):
        rows = [f"{prefix}_n{n}" for n in (300, 500, 1000)] + [prefix]
        return m.loc[rows, ["mean_cost", "nonen_miss", "nonen_lo", "nonen_hi"]].to_numpy()

    def errs(p):
        return np.vstack([p[:, 1] - p[:, 2], p[:, 3] - p[:, 1]])
    for prefix, col, mk, lab, dx in (("G3L-corrected_clustered", LANG, "s", "corrected language tests", 0.94),
                                     ("lang+rec_clustered", LANGREC, "^", "language + recurrence", 1.0),
                                     ("G4_clustered", G4, "o", "G4 (+ population test)", 1.06)):
        p = series(prefix)
        ax.errorbar(p[:, 0] * dx, p[:, 1], yerr=errs(p), color=col, marker=mk, ms=3, lw=1.2, elinewidth=0.7, capsize=0,
                    label=lab, zorder=3)
    for g, mk, lab, dx in (("G2_fixed", "D", "fixed replay ($\\alpha$)", 1.07), ("G2_fixed_a025", "d", "fixed replay ($\\alpha_1$)", 0.93)):
        r = m.loc[g]
        ax.errorbar([r.mean_cost * dx], [r.nonen_miss], yerr=[[r.nonen_miss - r.nonen_lo], [r.nonen_hi - r.nonen_miss]],
                    color=REPLAY, marker=mk, ms=3.4, ls="none", elinewidth=0.7, label=lab, zorder=4)
    r = m.loc[["G3_clustered", "G3_clustered_n2050"]]
    ax.errorbar(r.mean_cost * np.array([0.97, 1.03]), r.nonen_miss, yerr=[r.nonen_miss - r.nonen_lo, r.nonen_hi - r.nonen_miss],
                color=G3, marker="*", ms=4.5, ls="none", elinewidth=0.7, label="G3 representative", zorder=4)
    r = m.loc["G4_naive"]
    ax.plot([r.mean_cost * 1.12], [r.nonen_miss], marker="o", ms=3.6, mfc="none", mec=MUTED, ls="none",
            label="G4, unit-level tests", zorder=4)
    ax.axhline(m.loc["G2_fixed", "nonen_miss"], color=REPLAY, lw=0.6, ls=(0, (2, 2)), alpha=0.6, zorder=1)
    ax.set_xscale("log")
    ax.set_xticks([200, 500, 1000, 2000, 4000])
    ax.set_xticklabels(["200", "500", "1,000", "2,000", "4,000"])
    ax.minorticks_off()
    ax.set_ylim(0, None)
    ax.set_xlabel("model calls per release decision", color=INK2)
    ax.set_ylabel("non-English miss rate")
    ax.legend(loc="upper center", bbox_to_anchor=(0.47, -0.26), ncol=2, handlelength=1.8, columnspacing=0.9, fontsize=5.8)
    save(fig, "fig_cost_miss")


if __name__ == "__main__":
    style()
    fig_cost_miss()
