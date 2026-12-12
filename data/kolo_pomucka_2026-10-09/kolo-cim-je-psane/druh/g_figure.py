"""
Two pictures of where the words of the wheel of f57v lie, for the page of RemoteFox (labels in English).

Question  The pictures of b_not_words.py and c_kind.py: (1) where every part of the wheel lies between the
          words of the book and what is no word of the book, (2) how far every class of the book lies behind
          the nearest one for every part, and which classes are shut out.
Measure   (1) Text as written. For every part pieces of the book of its size (PIECES of each learned
          class), pieces with the glyphs shuffled inside the words, pieces of foreign words in the glyphs of
          the manuscript and pieces of the chain of two glyphs, on two measures of b_not_words.py: the mean
          log2 chance of a glyph after the glyph before it, and the share of units that stand elsewhere
          in the book. (2) Read from the print of c_kind.py (reader all, forms as written and bucket): the
          lead of the told class over every class in bits a unit, and whether under LOW of the true pieces
          of the class lie this far (shut out).
Control   None of its own: the pictures draw what the two scripts measure, with their controls and nulls.
Merged    Nothing.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/g_figure.py > <this folder>/g_figure_run.txt
"""

from __future__ import annotations

import re
import matplotlib
import numpy as np
import wheel_kind as wk
import b_not_words as nw
from pathlib import Path

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).parent
SEED = 9102031
PIECES = 200
CONTROLS = 20
LOW = 0.025
PART_NAMES = {"wheel": "whole wheel", "ring 1": "ring 1", "ring 3": "ring 3", "ring 4": "ring 4", "centre": "centre"}
CLASS_NAMES = {
    "P1": "paragraphs, hand 1",
    "P2": "paragraphs, hand 2",
    "P3": "paragraphs, hand 3",
    "L1": "labels, hand 1",
    "L4": "labels, hand 4",
    "C4": "circles, hand 4",
    "R4": "rays, hand 4",
}
COLOURS = {"P1": "#1f4e9c", "P2": "#5b8fd6", "P3": "#9cc3ee", "L1": "#e08a1e", "L4": "#c0392b", "C4": "#2e8b57", "R4": "#8aa52b"}
CONTROL_NAMES = {"shuffled": "signs shuffled inside the word", "foreign": "words of other languages", "chain 2": "words drawn sign by sign"}
CONTROL_COLOURS = {"shuffled": "#888888", "foreign": "#222222", "chain 2": "#8e44ad"}
FORM_NAMES = {"written": "text as written", "bucket": "bucket corpus"}


def main() -> None:
    words_or_not()
    kinds()


def words_or_not() -> None:
    rng = np.random.default_rng(SEED)
    runs = wk.wheel_runs()
    shelf = wk.Shelf("written")
    foreign = nw.foreign_words(shelf.book)
    chain = nw.Chain([unit for row, units in zip(shelf.book.rows, shelf.book.units) if row.noise == "-" for unit in units], 2)
    figure, axes = plt.subplots(1, len(wk.PARTS), figsize=(22, 5.2), sharex=True, sharey=True)
    for axis, part in zip(axes, wk.PARTS):
        size = sum(map(len, runs[part]))
        shape = [len(run) for run in runs[part]]
        for name in wk.TRAINED:
            found = [nw.measured(shelf.rows_read(name, int(start), size, wk.SEVEN)) for start in shelf.streams[name].starts(size, PIECES, rng)]
            axis.scatter([piece["pairs"] for piece in found], [piece["elsewhere"] for piece in found], s=7, alpha=0.35, color=COLOURS[name], label=CLASS_NAMES[name], linewidths=0)
        controls = {
            "shuffled": [nw.measured(nw.read_words([wk.shuffled(word, rng) for word in words], shelf, shape, page)) for name in wk.TRAINED for words, page in nw.written_pieces(shelf, name, size, CONTROLS, rng)],
            "foreign": [nw.measured(nw.read_words(words[at : at + size], shelf, shape, None)) for words in foreign.values() for at in rng.integers(0, len(words) - size, CONTROLS)],
            "chain 2": [nw.measured(nw.read_words([chain.word(rng) for _ in range(size)], shelf, shape, None)) for _ in range(CONTROLS * len(wk.TRAINED))],
        }
        for name, found in controls.items():
            axis.scatter([piece["pairs"] for piece in found], [piece["elsewhere"] for piece in found], s=9, alpha=0.5, color=CONTROL_COLOURS[name], marker="x" if name != "chain 2" else "+", label=CONTROL_NAMES[name], linewidths=0.8)
        wheel = nw.measured(shelf.units_read(part, wk.in_form(runs[part], "written"), wk.SEVEN))
        axis.scatter([wheel["pairs"]], [wheel["elsewhere"]], s=330, marker="*", color="#ffd400", edgecolors="black", linewidths=1.4, zorder=5, label="wheel")
        axis.set_title(f"{PART_NAMES[part]} ({size} slov)", fontsize=13)
        axis.set_xlabel("how expected a sign is after the sign before it\n(bits; further right = construction of the words of the book)", fontsize=10)
        axis.grid(alpha=0.25)
        print(f"{part}: pairs {wheel['pairs']:.3f}, elsewhere {wheel['elsewhere']:.3f}")
    axes[0].set_ylabel("share of words that stand elsewhere in the book too", fontsize=11)
    handles = [plt.Line2D([], [], marker="o", linestyle="", markersize=8, color=COLOURS[name], label=CLASS_NAMES[name]) for name in wk.TRAINED]
    handles += [plt.Line2D([], [], marker="+" if name == "chain 2" else "x", linestyle="", markersize=8, color=CONTROL_COLOURS[name], label=label) for name, label in CONTROL_NAMES.items()]
    handles.append(plt.Line2D([], [], marker="*", linestyle="", markersize=17, markerfacecolor="#ffd400", markeredgecolor="black", label="wheel or its part"))
    figure.legend(handles=handles, loc="lower center", ncol=6, fontsize=10, frameon=False)
    figure.suptitle("Words of the wheel f57v among the words of the book and what is not words of the book (text as written; dot = a piece of the book with the same number of words)", fontsize=14)
    figure.tight_layout(rect=(0, 0.11, 1, 0.95))
    figure.savefig(HERE / "kolo_slovo_neslovo.png", dpi=130)
    print(f"written {HERE / 'kolo_slovo_neslovo.png'}")


def kinds() -> None:
    read = told_in_print((HERE / "c_kind_run.txt").read_text())
    figure, axes = plt.subplots(1, len(FORM_NAMES), figsize=(17, 5.6), sharey=True)
    for axis, form in zip(axes, FORM_NAMES):
        for row, part in enumerate(wk.PARTS):
            told, behind = read[form, part]
            axis.axhline(row, color="#dddddd", linewidth=0.8, zorder=0)
            ranked = sorted(wk.TRAINED, key=lambda name: behind.get(name, (0.0, 1.0))[0])
            for rank, name in enumerate(ranked):
                gap, far = behind.get(name, (0.0, 1.0))
                out = far < LOW
                axis.scatter([-gap], [row], s=170, color="white" if out else COLOURS[name], edgecolors=COLOURS[name], linewidths=2.2, zorder=3)
                axis.annotate(name, (-gap, row), textcoords="offset points", xytext=(0, 12 if rank % 2 else -19), ha="center", fontsize=8.5, color=COLOURS[name])
            print(f"{form} {part}: told {told}; " + ", ".join(f"{name} {-gap:+.3f}{' out' if far < LOW else ''}" for name, (gap, far) in behind.items()))
        axis.set_yticks(range(len(wk.PARTS)))
        axis.set_yticklabels([PART_NAMES[part] for part in wk.PARTS], fontsize=12)
        axis.set_ylim(len(wk.PARTS) - 0.5, -0.5)
        axis.set_xscale("symlog", linthresh=0.5)
        axis.set_xlim(-10, 0.25)
        axis.set_xticks([-8, -4, -2, -1, -0.5, -0.25, 0])
        axis.set_xticklabels(["−8", "−4", "−2", "−1", "−0.5", "−0.25", "0"])
        axis.set_xlabel("by how many bits per word the class lies behind the nearest class (0 = nearest)", fontsize=11)
        axis.set_title(FORM_NAMES[form], fontsize=13)
        axis.grid(axis="x", alpha=0.25)
    handles = [plt.Line2D([], [], marker="o", linestyle="", markersize=11, markerfacecolor=COLOURS[name], markeredgecolor=COLOURS[name], label=f"{name} = {CLASS_NAMES[name]}") for name in wk.TRAINED]
    handles.append(plt.Line2D([], [], marker="o", linestyle="", markersize=11, markerfacecolor="white", markeredgecolor="#555555", markeredgewidth=2, label="empty circle = shut out (less than 2.5% of the true pieces of that class lie this far)"))
    figure.legend(handles=handles, loc="lower center", ncol=4, fontsize=10, frameon=False, bbox_to_anchor=(0.5, 0.035))
    figure.text(0.5, 0.012, "Labels of hand 1 and rays of hand 4 have at 65 words only 4 and 5 pieces that do not overlap: their shutting out is weak. The shutting out of paragraphs stands on 160 or more pieces.", ha="center", fontsize=9.5, color="#444444")
    figure.suptitle("Which kind of text of the book the words of the wheel f57v are nearest to (reader over all features of the word)", fontsize=14)
    figure.tight_layout(rect=(0, 0.17, 1, 0.94))
    figure.savefig(HERE / "kolo_druh.png", dpi=130)
    print(f"written {HERE / 'kolo_druh.png'}")


def told_in_print(text: str) -> dict[tuple[str, str], tuple[str, dict[str, tuple[float, float]]]]:
    """
    From the print of c_kind.py, for every form and part: the class the reader all tells, and for every
    other class how far it lies behind (bits a unit) and the share of its true pieces that lie this far.
    """
    out = {}
    for block in re.split(r"\n--- size ", text)[1:]:
        part, form = re.match(r"\d+ written words \(the ([^)]*)\), form (\w+) ---", block).groups()
        reader = re.search(r"reader all {8}: told (\w+), lead.*?(?=\n    reader shape)", block, re.S)
        behind = {name: (float(gap), float(far) / 100) for name, gap, far in re.findall(r"ahead of (\w+) by ([\d.]+) bits a unit; true \w+ pieces this far towards \w+ or farther ([\d.]+)%", reader.group(0))}
        out[form, part] = (reader.group(1), behind)
    return out


if __name__ == "__main__":
    main()
