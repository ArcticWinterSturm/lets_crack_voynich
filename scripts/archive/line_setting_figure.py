"""
The picture to line_setting.py: does a word agree with its own line more than with the line next to it?

One panel for a feature of the word and a group of hands, the bucket form of the text. Across is the distance
of the two places in the line, up is the agreement inside the line minus the agreement with the same place of
the line above or below, in points of a per cent. The band holds 95 % of the texts with the words of every
place dealt anew among the lines of the page; the two broken lines are the dealt text with a setting planted
for every line in half of its words (the wheel of 17 set at random, and the weak device that keeps its
default in half of the lines). A setting of the line lifts the whole curve; the manuscript stays in the band.

The numbers drawn are printed; the panels are cut at LOWEST and HIGHEST points, the band of hand 1 runs out of
them at the two longest distances. Measures, null and planted devices are those of line_setting.py.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/line_setting_figure.py > line_setting_figure_run.txt
"""

from __future__ import annotations

import random
import statistics
import line_setting
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter

TARGET = Path("../images/teorie/nastaveni_radku.png")
STACK = "bucket"
HANDS = {"23": "ruce 2 a 3", "1": "ruka 1"}
SHOWN = {
    "beginning": "začátek slova",
    "core": "jádro",
    "ending": "koncovka",
    "beginning, after the same last glyph": "šev: začátek po stejném konci",
}
SHARE = 0.5
DEALT = 200
DRAWS = 5
WIDTH = 10.0
DPI = 150
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
SECOND = "#52514e"
BAND = "#e6e4dd"
GRID = "#e1e0d9"
BLUE = "#2a78d6"
ORANGE = "#eb6834"
AQUA = "#1baf7a"
DEVICES = {"wheel of 17 set at random": ("kolo o 17 polohách, pro každý řádek jiná", ORANGE), "weak device (default in half of the lines)": ("slabá pomůcka: půlka řádků ve výchozí poloze", AQUA)}
DISTANCES = range(1, line_setting.REACH + 1)
LOWEST, HIGHEST = -9, 14


def main() -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    figure, axes = plt.subplots(len(HANDS), len(SHOWN), figsize=(WIDTH, 5.6), sharex=True, sharey=True, facecolor=SURFACE)
    for row, (hands, hand_name) in zip(axes, HANDS.items()):
        rng = random.Random(f"{STACK} {hands} figure")
        text = line_setting.lines_by_page(STACK, hands)
        for panel, (name, czech) in zip(row, SHOWN.items()):
            pages = [[line_setting.units_of(line, line_setting.FEATURES[name]) for line in page] for page in text]
            print(f"\n##### {STACK}, hands {hands}, {name}: same line minus next line by distance, points of a per cent")
            draw(panel, pages, rng)
            panel.set_title(czech, fontsize=8.5, loc="left", color=INK)

        row[0].set_ylabel(f"{hand_name}\nvlastní řádek minus sousední\n(procentní body)", fontsize=8, color=SECOND)

    for panel in axes[-1]:
        panel.set_xlabel("o kolik míst dál v řádku", fontsize=8, color=SECOND)

    handles, labels = axes[0][0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="upper left", bbox_to_anchor=(0.005, 0.925), ncols=4, fontsize=8, frameon=False)
    figure.suptitle("Shoduje se slovo s vlastním řádkem víc než s řádkem vedle?", fontsize=12, fontweight="bold", x=0.01, ha="left", color=INK)
    figure.text(0.01, 0.012, "Nastavení, které se mění s každým řádkem, zvedne celou křivku (přerušované čáry: nastavení zasazené do poloviny slov).\nPás: texty, kde jsou slova každého místa rozdaná mezi řádky stránky znovu. Bucket korpus; první a poslední slovo řádku se nepočítá.", fontsize=7.5, color=SECOND, linespacing=1.5)
    axes[0][0].set_ylim(LOWEST, HIGHEST)
    figure.subplots_adjust(left=0.085, right=0.99, top=0.83, bottom=0.14, wspace=0.08, hspace=0.3)
    figure.savefig(TARGET, dpi=DPI)
    plt.close(figure)


def draw(panel, pages: list[line_setting.Page], rng: random.Random) -> None:
    dealt = [by_distance(line_setting.coincidences(line_setting.dealt(pages, rng))) for _ in range(DEALT)]
    low = [sorted(text[n] for text in dealt)[int(0.025 * DEALT)] for n in range(len(DISTANCES))]
    high = [sorted(text[n] for text in dealt)[int(0.975 * DEALT) - 1] for n in range(len(DISTANCES))]
    panel.fill_between(DISTANCES, low, high, color=BAND, linewidth=0, label="95 % textů se slovy rozdanými znovu")
    panel.axhline(0, color=SECOND, linewidth=0.6)
    report("dealt, 2.5 %", low)
    report("dealt, 97.5 %", high)

    ring = [value for value, _ in Counter(unit[1] for page in pages for line in page for unit in line).most_common()]
    for device, (czech, colour) in DEVICES.items():
        drawn = [by_distance(line_setting.coincidences(line_setting.with_setting(pages, ring, line_setting.DEVICES[device], SHARE, rng))) for _ in range(DRAWS)]
        planted = [statistics.mean(text[n] for text in drawn) for n in range(len(DISTANCES))]
        panel.plot(DISTANCES, planted, color=colour, linewidth=1.6, linestyle=(0, (4, 2)), label=czech)
        report(f"planted {device}, {SHARE:.0%}", planted)

    seen = by_distance(line_setting.coincidences(pages))
    panel.plot(DISTANCES, seen, color=BLUE, linewidth=2, marker="o", markersize=4, label="rukopis")
    report("manuscript", seen)
    tidy(panel)


def by_distance(tally: dict[str, dict[int, list[int]]]) -> list[float]:
    return [100 * line_setting.difference(tally, "same line", "next line", distance, distance) for distance in DISTANCES]


def report(name: str, values: list[float]) -> None:
    print(f"  {name:55}" + "".join(f"{value:+7.2f}" for value in values))


def tidy(panel) -> None:
    panel.set_facecolor(SURFACE)
    panel.grid(axis="y", color=GRID, linewidth=0.6)
    panel.set_axisbelow(True)
    panel.tick_params(labelsize=7.5, colors=SECOND, length=0)
    panel.set_xticks(list(DISTANCES))
    for side in ("top", "right", "left", "bottom"):
        panel.spines[side].set_visible(False)


if __name__ == "__main__":
    main()
