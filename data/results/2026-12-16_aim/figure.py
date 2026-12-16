"""Draw the measured f57v alignment and the ten-degree offset in the drawn frame."""

import math
import argparse
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from diameter import ROW
from box.wheel import cut
from diameter import INNER
from matplotlib.patches import Wedge
from matplotlib.patches import Rectangle

INK = "#142e43"
PAPER = "#faf8ef"
TEAL = "#007869"
RUST = "#ba462a"
GREY = "#536678"
SOFT = "#d8dcd9"
SAND = "#e4d7b6"


def xy(angle: float, radius: float) -> tuple[float, float]:
    a = math.radians(angle)
    return math.sin(a) * radius, math.cos(a) * radius


def wheel(ax: mpl.axes.Axes) -> None:
    ax.set_aspect("equal")
    ax.set_xlim(-1.32, 1.32)
    ax.set_ylim(-1.24, 1.24)
    ax.axis("off")
    for radius in [1.01, 0.87, 0.69, 0.55]:
        ax.add_patch(plt.Circle((0, 0), radius, fill=False, color=SOFT, lw=0.8))

    start = ROW[31]
    other = ROW[65]
    opposite = cut.frame(start.middle, 0, cut.BACK)
    for p in ROW:
        color = RUST if p.place == 65 else (TEAL if p.place == 31 else (INK if p.text == "y" else "#adb8bc"))
        ax.add_patch(Wedge((0, 0), 1, 90 - p.end, 90 - p.start, width=0.12, color=color, lw=0))
        if p.text == "y":
            ax.text(
                *xy(p.middle, 1.12), f"y {p.place+1}", fontsize=12, weight="bold", ha="center", va="center", color=color
            )
    for item in INNER:
        for unit in item:
            color = TEAL if unit == INNER[0][0] else (SAND if unit.text == "o" else "#cdd4d6")
            ax.add_patch(Wedge((0, 0), 0.68, 90 - unit.end, 90 - unit.start, width=0.12, color=color, ec=PAPER, lw=0.6))
    ax.plot(*zip((0, 0), xy(other.middle, 0.88)), color=RUST, ls=(0, (3, 3)), lw=1.6)
    ax.plot(*zip(xy(start.middle, 0.88), xy(opposite, 0.87)), color=TEAL, lw=1.55)
    ax.scatter(*xy(opposite, 0.62), color=TEAL, s=65, edgecolor=PAPER, zorder=4)
    ax.scatter(*xy(other.middle, 0.62), color=PAPER, s=50, edgecolor=RUST, zorder=4, lw=1.6)
    ax.scatter(0, 0, color=INK, s=25, zorder=5)
    ax.text(*xy(opposite, 0.45), "o", ha="center", va="bottom", fontsize=17, color=TEAL, weight="bold")
    ax.text(0, 1.12, "0°", ha="center", va="center", fontsize=10, color=GREY)
    ax.text(0.05, -0.27, "180°", color=TEAL, fontsize=17, weight="bold", ha="center")
    for radius, name in [(0.94, "2"), (0.62, "4")]:
        ax.text(
            *xy(180, radius),
            name,
            color=INK,
            ha="center",
            va="center",
            fontsize=10,
            bbox=dict(boxstyle="circle,pad=0.24", facecolor=PAPER, edgecolor=GREY, lw=0.7),
        )


def detail(ax: mpl.axes.Axes) -> None:
    ax.set_xlim(285, 307)
    ax.set_ylim(-0.9, 4.35)
    ax.axis("off")
    p = ROW[31]
    other = ROW[65]
    o = INNER[0][0]
    x = p.middle + 180
    for v in range(286, 307, 2):
        ax.plot([v, v], [-0.12, 3.55], color=SOFT, lw=0.65, zorder=0)
        ax.text(v, -0.26, str(v) + "°", color=GREY, fontsize=8.5, ha="center", va="top")
    for y in [0.55, 1.95, 3.35]:
        ax.plot([285.5, 306.5], [y, y], color=SOFT, lw=1, zorder=0)
    for item in INNER:
        for a in item:
            if a.start < 306.5 and a.end > 285.5:
                ax.add_patch(Rectangle((a.start, 1.75), a.end - a.start, 0.4, color=TEAL if a == o else SAND, lw=0))
                ax.text(
                    a.middle,
                    1.95,
                    a.text,
                    color="white" if a == o else INK,
                    fontsize=11,
                    weight="bold",
                    ha="center",
                    va="center",
                )
    ax.add_patch(Rectangle((p.start + 180, 3.15), p.end - p.start, 0.4, color=TEAL, lw=0))
    ax.add_patch(Rectangle((other.start, 0.35), other.end - other.start, 0.4, color=RUST, lw=0))
    ax.plot([other.middle, other.middle], [0.75, 1.95], color=RUST, lw=1.6, ls=(0, (3, 2)))
    ax.plot([x, x], [2.15, 3.15], color=TEAL, lw=1.55)
    ax.scatter(other.middle, 1.95, s=55, facecolor=PAPER, edgecolor=RUST, lw=1.6, zorder=4)
    ax.text(285.5, 3.91, "Half-turn from y 32", color=TEAL, fontsize=12, weight="bold")
    ax.text(x, 3.91, f"{x:.2f}°", ha="center", color=TEAL, fontsize=11)
    ax.text(285.5, 2.52, "Ring 4", color=INK, fontsize=12, weight="bold")
    ax.text(other.middle + 0.65, 1.65, "gap", color=RUST, fontsize=10)
    ax.text(other.middle, 0.98, f"{other.middle:.2f}°", color=RUST, fontsize=11, ha="center")
    ax.text(305.8, 0.97, "34 places to y 66", color=RUST, fontsize=12, ha="right", weight="bold")
    ax.text(296, -0.78, "Angle clockwise from the top of the scan", ha="center", fontsize=10, color=GREY)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    root = parser.parse_args().out
    root.mkdir(exist_ok=True, parents=True)
    fig = plt.figure(figsize=(12.8, 6.65), facecolor=PAPER)
    fig.text(
        0.044,
        0.932,
        "F57V     /     RINGS 2 AND 4                                      I551",
        weight="bold",
        color=GREY,
        fontsize=10,
    )
    fig.text(0.043, 0.857, "From y 32, the two moves land 10° apart", color=INK, weight="bold", fontsize=23)
    wheel(fig.add_axes([0.015, 0.082, 0.475, 0.74]))
    detail(fig.add_axes([0.505, 0.30, 0.456, 0.50]))
    fig.text(0.512, 0.218, "The whole projected y fits within the o.", weight="bold", color=TEAL, fontsize=13.8)
    fig.text(0.512, 0.166, "Projected y     299.90° – 302.00°", color=INK, fontsize=11)
    fig.text(0.512, 0.126, "Standalone o   298.85° – 302.35°", color=INK, fontsize=11)
    fig.text(
        0.043,
        0.047,
        "Selected after looking at f57v. The fixed diameter did not predict word three on other signs. Ring spacing is schematic.",
        fontsize=9.6,
        color=GREY,
    )
    fig.savefig(root / "diameter.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
