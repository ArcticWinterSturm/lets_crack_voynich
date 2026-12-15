"""Plot the inferred and observed positions. No fit uses this plot."""

import csv, sys
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

root = Path(sys.argv[1])
with (root / "target_locations.tsv").open() as f:
    data = [r for r in csv.DictReader(f, delimiter="\t") if r["name"] == "real"]
bg = "#fcfbf7"
navy = "#142936"
teal = "#00726c"
red = "#c44829"
fig = plt.figure(figsize=(13, 10), facecolor=bg)
fig.text(
    0.056,
    0.95,
    "f57v   /   BLIND RECONSTRUCTION                                         I533     •     CURRIER B",
    color=teal,
    fontsize=11,
    weight="bold",
)
fig.text(0.055, 0.898, "Five of 51 words land within one place", fontsize=25, weight="bold", color=navy)
fig.text(
    0.056,
    0.859,
    "The median of 199 matched layouts is also five. The best common rotation is applied to all three rings.",
    color=navy,
    fontsize=12,
)
legend = [
    Line2D([], [], marker=m, linestyle="none", color=c, label=s, markersize=7)
    for m, c, s in [
        ("o", navy, "Drawn midpoint"),
        ("^", red, "Inferred midpoint"),
        ("D", teal, "Within one place"),
    ]
]
fig.legend(
    handles=legend, frameon=False, bbox_to_anchor=(0.045, 0.844), loc="upper left", ncol=3, fontsize=11
)
for k, left, top in [(1, 0.135, 0.751), (3, 0.61, 0.751), (4, 0.61, 0.295)]:
    group = sorted([r for r in data if int(r["ring"]) == k], key=lambda r: float(r["target"]))
    n = len(group)
    h = n * 0.023
    ax = fig.add_axes([left, top - h, 0.347, h], facecolor=bg)
    ax.set(xlim=(-1, 69), ylim=(n - 0.5, -0.5), xticks=[0, 17, 34, 51, 68], yticks=range(n))
    ax.set_yticklabels([r["text"] for r in group], fontsize=10, family="monospace")
    ax.tick_params(axis="both", length=0, pad=5, labelcolor=navy)
    ax.grid(axis="x", color="#d6dcda", linewidth=0.75, zorder=0)
    ax.spines[:].set_visible(False)
    hits = sum(int(r["within"]) for r in group)
    fig.text(
        left - 0.078, top + 0.011, f"Ring {k}     /     {hits} of {n}", fontsize=12, color=teal, weight="bold"
    )
    for j, r in enumerate(group):
        a, b = float(r["target"]), float(r["aligned"])
        if r["within"] == "1":
            ax.axhspan(j - 0.44, j + 0.44, color="#d9efea", zorder=0)
            ax.plot(a, j, "D", color=teal, ms=6)
        else:
            lo, hi = sorted([a, b])
            for p, q in [(lo, hi)] if hi - lo <= 34 else [(0, lo), (hi, 68)]:
                ax.plot([p, q], [j, j], color="#bac5c7", lw=1.5)
            ax.plot(a, j, "o", color=navy, ms=5.5)
            ax.plot(b, j, "^", color=red, ms=6)
fig.text(
    0.056,
    0.041,
    "Positions run around a circle of 68 places. Lines follow the shorter arc. Repeated labels are excluded from scoring.",
    color=navy,
    fontsize=10,
)
fig.savefig(root / "positions.png", dpi=132, facecolor=bg)
