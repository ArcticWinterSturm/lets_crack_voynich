"""
Picture to scripts/state_tagged_words.py: what the neighbouring word says, as written and after deciphering.

Reads data/state_tagged_words_run.txt and draws two strips of points on a logarithmic axis of bits per word,
one point per sample (the manuscript: six forms of the corpus times hands 1, 2, 3 and 2+3; the control: twelve
texts). Left: the gain of the word before over the seam in the text as it is written. Right: what the word
before adds once it is tagged with the state it was written in. Values under FLOOR are drawn at FLOOR.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/figures/state_tagged_words_figure.py > state_tagged_words_figure_run.txt
"""

from __future__ import annotations

import re
from pathlib import Path
from collections import defaultdict
from matplotlib import pyplot

RUN = Path("state_tagged_words_run.txt")
PICTURE = Path("../images/teorie/slova_po_desifrovani_stavem.png")
ROW = re.compile(r"^(.+?)\s+(\d{4,6})\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)$")
FLOOR = 0.0003
LANGUAGE = "#1f6fb4"
MANUSCRIPT = "#c0392b"
DEALT = "#8a8a8a"
KINDS = {
    "open": "jazyk, otevřený text",
    "beginnings": "jazyk, šifrovaný jen začátek slova",
    "whole words": "jazyk, šifrované celé slovo",
    "whole, dealt": "totéž, slova rozdaná znovu",
    "manuscript": "rukopis",
    "manuscript, dealt": "rukopis, slova rozdaná znovu",
}
PANELS = (
    ("Co říká sousední slovo v textu, jak je zapsán\n(nad to, co říká jeho poslední znak)", "word", ("open", "beginnings", "whole words", "manuscript", "manuscript, dealt")),
    ("Co sousední slovo přidá po dešifrování\n(slovo označené stavem, ve kterém bylo zapsáno)", "tagged", ("whole words", "whole, dealt", "open", "manuscript", "manuscript, dealt")),
)


def main() -> None:
    gains = gains_by_kind()
    figure, axes = pyplot.subplots(1, 2, figsize=(13, 4.2), sharex=True)
    for axis, (title, gain, kinds) in zip(axes, PANELS):
        for height, kind in enumerate(reversed(kinds)):
            values = [max(value, FLOOR) for value in gains[kind][gain]]
            spread = [height + 0.5 * (i / (len(values) - 1) - 0.5) for i in range(len(values))]
            axis.scatter(sorted(values), spread, s=26, color=colour_of(kind), alpha=0.85, linewidths=0)
            print(f"{gain:<7}{kind:<20}{min(gains[kind][gain]):7.3f} to {max(gains[kind][gain]):.3f}   ({len(values)} samples)")

        axis.set_xscale("log")
        axis.set_xlim(FLOOR * 0.8, 1.2)
        axis.set_yticks(range(len(kinds)), [KINDS[kind] for kind in reversed(kinds)])
        axis.set_xticks([FLOOR, 0.001, 0.01, 0.1, 1], ["0", "0,001", "0,01", "0,1", "1"])
        axis.set_xlabel("bitů na slovo")
        axis.set_title(title, fontsize=11)
        axis.grid(axis="x", color="#dddddd", linewidth=0.6)
        axis.set_axisbelow(True)

    figure.tight_layout()
    figure.savefig(PICTURE, dpi=150)
    print(f"wrote {PICTURE}")


def gains_by_kind() -> dict[str, dict[str, list[float]]]:
    gains: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    control = False
    for line in RUN.read_text().splitlines():
        control = control or line.startswith("Control")
        found = ROW.match(line)
        if not found:
            continue

        gains[kind_of(found[1], control)]["word"].append(float(found[9]))
        gains[kind_of(found[1], control)]["tagged"].append(float(found[10]))

    return gains


def kind_of(name: str, control: bool) -> str:
    if control:
        return name.split(", ", 1)[1]

    return "manuscript, dealt" if name.endswith("dealt again") else "manuscript"


def colour_of(kind: str) -> str:
    if kind.endswith("dealt"):
        return DEALT

    return MANUSCRIPT if kind == "manuscript" else LANGUAGE


if __name__ == "__main__":
    main()
