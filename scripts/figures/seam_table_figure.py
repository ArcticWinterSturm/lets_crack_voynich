"""
The seam drawn as a table: what the last glyph of a word says of the beginning, the first glyph and the ending of
the next word.

RemoteFox, 10 Oct 2026: "the way the last sign bears on the ending of the next word should literally be seen as
a table, or not?" The measurements stand in remotefox_analyza_kola_pokusy.md (FAKTA I47, I55, I56, I43); this is the table itself for
the page of the wheel, on the bucket form of the text.

Measure   Neighbouring words inside a line, both longer than one glyph. A row is the last glyph of the first
          word (rows with at least FLOOR pairs), a column a value of the second word: its beginning and its
          ending by word_parts, and its first glyph (the SHOWN commonest values). A cell is how many times
          more often the value comes after that last glyph than after any: 1 is no bearing. The colour is the
          logarithm of that, cut at four times and a quarter.
Bits      What the row tells of the column in bits, over all rows and values, minus the same with the second
          words dealt anew among the pairs (DEALS times): what a table of this size shows by chance.
Text      Bucket form; hands 2 and 3 together, and hand 1. Free variants merged.

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/seam_table_figure.py > seam_table_figure_run.txt
"""

from __future__ import annotations

import math
import random
import corpus
import metrics
import statistics
import word_parts
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter
from matplotlib.colors import LinearSegmentedColormap

TARGET = Path("../images/teorie/sev_jako_tabulka.png")
STACK = "bucket"
HANDS = {"23": "ruce 2 a 3", "1": "ruka 1"}
FLOOR = 250
SHOWN = 9
DEALS = 20
CUT = 2.0
WIDTH = 10.0
DPI = 150
SURFACE = "#fcfcfb"
INK = "#0b0b0b"
SECOND = "#52514e"
RARER = "#2a78d6"
EVEN = "#f0efec"
OFTENER = "#e34948"
NOTHING = "nic"
TABLES = {
    "začátek dalšího slova": lambda word: word_parts.parts(word)[0],
    "první znak dalšího slova": lambda word: word[0],
    "koncovka dalšího slova": lambda word: word_parts.parts(word)[2],
}

Word = tuple[str, ...]


def main() -> None:
    plt.rcParams["font.family"] = "DejaVu Sans"
    rng = random.Random(1)
    scale = LinearSegmentedColormap.from_list("rarer to oftener", [RARER, EVEN, OFTENER])
    figure, axes = plt.subplots(len(HANDS), len(TABLES), figsize=(WIDTH, 6.4), facecolor=SURFACE, width_ratios=(7, SHOWN, SHOWN))
    for row, (hands, hand_name) in zip(axes, HANDS.items()):
        pairs = pairs_of(hands)
        print(f"\n##### {STACK}, hands {hands}: {len(pairs)} pairs")
        for panel, (name, value_of) in zip(row, TABLES.items()):
            table = Counter((first[-1], value_of(second)) for first, second in pairs)
            chance = statistics.mean(bits(Counter((first[-1], value_of(second)) for (first, _), (_, second) in zip(pairs, rng.sample(pairs, len(pairs))))) for _ in range(DEALS))
            told = bits(table) - chance
            print(f"\n  == {name}: {bits(table):.3f} bits, dealt anew {chance:.3f}, above it {told:.3f}")
            image = draw(panel, table, scale)
            panel.set_title(f"{name}: {czech(told, 2)} bitu", fontsize=9, loc="left", color=INK, pad=8)

        row[0].set_ylabel(f"{hand_name}\npo slově, které končí na", fontsize=8.5, color=SECOND)

    figure.subplots_adjust(left=0.09, right=0.99, top=0.82, bottom=0.12, wspace=0.13, hspace=0.42)
    bar = figure.colorbar(image, cax=figure.add_axes((0.2, 0.055, 0.6, 0.016)), orientation="horizontal", ticks=[-2, -1, 0, 1, 2])
    bar.ax.set_xticklabels(["čtyřikrát řidčeji", "dvakrát řidčeji", "jako kdekoli", "dvakrát častěji", "čtyřikrát častěji"], fontsize=7.5, color=SECOND)
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0)
    figure.suptitle("Šev jako tabulka: co říká poslední znak slova o slově za ním", fontsize=12, fontweight="bold", x=0.01, y=0.985, ha="left", color=INK)
    figure.text(0.01, 0.925, "Číslo v políčku: kolikrát častěji než jinde stojí ta věc po slově s tím koncem. O začátku a prvním znaku dalšího slova konec říká hodně, o jeho koncovce skoro nic.", fontsize=7.5, color=SECOND)
    figure.savefig(TARGET, dpi=DPI)
    plt.close(figure)


def pairs_of(hands: str) -> list[tuple[Word, Word]]:
    text = corpus.paragraphs(metrics.LAYERS[STACK] + ("merged",), hands=hands)
    return [(first, second) for paragraph in text for line in paragraph for first, second in zip(line, line[1:]) if len(first) > 1 and len(second) > 1]


def draw(panel, table: Counter, scale: LinearSegmentedColormap):
    ends, values = Counter(), Counter()
    for (end, value), times in table.items():
        ends[end] += times
        values[value] += times

    total = sum(table.values())
    rows = [end for end, times in ends.most_common() if times >= FLOOR]
    columns = [value for value, _ in values.most_common(SHOWN)]
    lifts = [[table[end, value] * total / (ends[end] * values[value]) for value in columns] for end in rows]
    print("        " + "".join(f"{value:>7}" for value in columns) + "   pairs")
    for end, lifted in zip(rows, lifts):
        print(f"    -{end:3}" + "".join(f"{lift:7.2f}" for lift in lifted) + f"{ends[end]:8}")

    shades = [[max(-CUT, min(CUT, math.log2(lift))) if lift else -CUT for lift in lifted] for lifted in lifts]
    image = panel.imshow(shades, cmap=scale, vmin=-CUT, vmax=CUT, aspect="auto")
    for y, lifted in enumerate(lifts):
        for x, lift in enumerate(lifted):
            panel.text(x, y, czech(lift, 1), ha="center", va="center", fontsize=7.5, color=SURFACE if abs(shades[y][x]) > 1.4 else INK)

    panel.set_xticks(range(len(columns)), [NOTHING if value == "-" else value for value in columns], fontsize=8.5, color=INK, family="DejaVu Sans Mono")
    panel.set_yticks(range(len(rows)), [f"-{end}" for end in rows], fontsize=8.5, color=INK, family="DejaVu Sans Mono")
    panel.xaxis.tick_top()
    panel.tick_params(length=0)
    panel.set_xticks([x - 0.5 for x in range(1, len(columns))], minor=True)
    panel.set_yticks([y - 0.5 for y in range(1, len(rows))], minor=True)
    panel.grid(which="minor", color=SURFACE, linewidth=2)
    panel.tick_params(which="minor", length=0)
    for side in panel.spines.values():
        side.set_visible(False)
    return image


def bits(table: Counter) -> float:
    ends, values = Counter(), Counter()
    for (end, value), times in table.items():
        ends[end] += times
        values[value] += times

    total = sum(table.values())
    return sum(times / total * math.log2(times * total / (ends[end] * values[value])) for (end, value), times in table.items())


def czech(value: float, places: int) -> str:
    return f"{value:.{places}f}".replace(".", ",")


if __name__ == "__main__":
    main()
