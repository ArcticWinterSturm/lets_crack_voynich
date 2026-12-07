"""
What the readers of spoj_common.py write on the words of f66r.54 and f57r.3-4 and on a held-out page of hand 2, and
how the lines fall into runs on one anchor (family A, described only).

Question  none of its own: the key found for a cell of spoj_run.py, shown word by word.
Measure   per line the words, the place of every anchor (1..17, `-` a bare stem), what the reader takes from the
          edit (B: the digit; C: the ring and the sign under the ray), the letter of the reader's key, the letter the
          battery's solver gives it, and the letter under the key of one draw of the null `line`. Letters are
          classes, not a claim that `a` is a.
Null      one draw of `line` (draw 0 of the cell), searched anew.
Control   --plant shows the planted text of the cell instead, with the letter it wrote.
Merged    what spoj_common says. f66r and f57r are not pages of hand 2: they are read with its key.

Run from data/ (after the manuscript was run by the registration):
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_show.py --family B --view k2s4 --reset line --anchors first
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_show.py --family C --part prefix
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_show.py --family A
"""

from __future__ import annotations

import argparse

import numpy as np

import spoj_run
import spoj_text
import spoj_common as spoj
from box import sources
from box.wheel import rays
from box.battery import models
from box.battery import decrypt
from box.battery import stem_runs
from box.control import streams
from box.plaintext import folded17

SHOWN = ("f66r.54", "f57r.3", "f57r.4")
SHOWN_PAGES = ("f66r", "f57r")
HELD_OUT = "f75v"
HELD_LINES = 3
LATIN_SHOWN = 240


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--family", choices=("A", "B", "C"), required=True)
    parser.add_argument("--unit", default="hand 2")
    parser.add_argument("--rule", default="tall", choices=stem_runs.RULES)
    parser.add_argument("--view", default="k2s4")
    parser.add_argument("--reset", default="line")
    parser.add_argument("--anchors", default="first")
    parser.add_argument("--part", default="prefix")
    parser.add_argument("--plant", action="store_true")
    args = parser.parse_args()
    print(sources.banner(sources.pages(language="B")))
    if args.family == "A":
        show_runs()
        return

    if args.family == "B":
        axis = spoj.Axis("B", args.rule, args.view, args.reset, args.anchors)
    else:
        axis = spoj.Axis("C", args.rule, part=args.part)
    cell = spoj_run.Cell(args.unit, 12, axis, args.plant)
    text, plant = spoj_run.text_of(cell)
    views = spoj_run.views_of(cell.unit)
    model = spoj_run.model_of(cell)
    found = spoj.read(text, axis, views, model, streams.np_rng(spoj.SEED, cell.name, "text"))
    null = spoj.null_read(
        text, axis, "line", views, model,
        streams.np_rng(spoj.SEED, cell.name, "line", 0), streams.np_rng(spoj.SEED, cell.name, "line", 0, "search"),
    )  # fmt: skip
    judged = spoj.judged(found)
    latin = decrypt.solve(spoj.anchor.reading_of(found.letters), shifts=False).mapping
    print(f"cell: {cell.name}")
    print(
        f"held-out units unread {found.unread:.3f}, words that carry nothing {found.idle:.3f}; C {judged.c:.3f} E {judged.e:.3f}"
    )
    if axis.family == "B":
        print(f"view: {views[axis.view].rule()}")
    else:
        print(f"found: ring by {axis.part} {found.found['table']}, quarter {found.found['quarter'] + 1}")
    print("the solver's letter for each letter of the reader: " + " ".join(
        f"{mine}>{models.LATIN[int(latin[at])]}" for at, mine in enumerate(folded17.LETTERS)
    ))  # fmt: skip
    print(
        f"\nwhat the solver writes from the held-out pages (first {LATIN_SHOWN} letters): {judged.latin[:LATIN_SHOWN]}"
    )

    if plant is not None:
        print("\nthe planted text, first lines of its first held-out page:")
        shown(text, axis, views, found, null, latin, lines_of(text, None, text.pages[1], HELD_LINES))
        return

    other = spoj_text.text_of("shown", SHOWN_PAGES)
    print("\nf66r.54 and f57r.3-4, read with the key of the cell:")
    shown(other, axis, views, found, null, latin, lines_of(other, SHOWN, None, 0))
    print(f"\n{HELD_OUT}, a held-out page of the cell (the key was not searched on it), its first lines:")
    shown(text, axis, views, found, null, latin, lines_of(text, None, HELD_OUT, HELD_LINES))


def lines_of(text: spoj_text.Text, loci: tuple[str, ...] | None, page: str | None, count: int) -> list[np.ndarray]:
    """The lines whose locus is among `loci`, or the first `count` lines of a page."""
    lines = [line for mine in text.segments("line") for line in mine]
    if loci is not None:
        return [line for line in lines if text.loci[line[0]] in loci]
    number = text.pages.index(page)
    return [line for line in lines if text.page[line[0]] == number][:count]


def shown(
    text: spoj_text.Text,
    axis: spoj.Axis,
    views: dict,
    found: spoj.Read,
    null: spoj.Read,
    latin: np.ndarray,
    lines: list[np.ndarray],
) -> None:
    """The lines word by word under the key of the cell and the key of the null."""
    mine, taken = letters_under(text, axis, views, found.found)
    theirs, _ = letters_under(text, axis, views, null.found)
    places = spoj.anchors_of(text, axis.rule)
    for line in lines:
        print(f"{text.loci[line[0]]}")
        print(f"  {'word':<12}{'stem':<12}{'edit':<12}{'place':>5}  {'takes':<34}key  solver  null")
        for at in line:
            where = "-" if places[at] == spoj.BARE_PARAM else str(places[at] + 1)
            print(
                f"  {text.written[at]:<12}{''.join(text.stems[at]):<12}{text.edits[at]!s:<12}{where:>5}  {taken[at]:<34}"
                f"{letter(mine[at]):<3}  {solved(mine[at], latin):<6}  {letter(theirs[at])}"
            )
        print("  key:    " + "".join(letter(mine[at]) for at in line if mine[at] != IDLE))
        print("  solver: " + "".join(solved(mine[at], latin) for at in line if mine[at] != IDLE))
        print("  null:   " + "".join(letter(theirs[at]) for at in line if theirs[at] != IDLE))


IDLE = -2


def letter(number: int) -> str:
    return " " if number == IDLE else "." if number < 0 else folded17.LETTERS[number]


def solved(number: int, latin: np.ndarray) -> str:
    return " " if number == IDLE else "." if number < 0 else models.LATIN[int(latin[number])]


def letters_under(text: spoj_text.Text, axis: spoj.Axis, views: dict, key: dict) -> tuple[np.ndarray, list[str]]:
    """
    Per word the letter a found key reads at it (at the first word of a group; IDLE for the other words of a group
    and for words that carry nothing, -1 unread) and what the reader takes from the word, in words.
    """
    letters = np.full(len(text), IDLE, dtype=np.int64)
    taken = [""] * len(text)
    if axis.family == "B":
        view = views[axis.view]
        rows, words = spoj.grouped_rows(text, axis, view)
        theta, sigma = np.array(key["theta"]), np.array(key["sigma"])
        digits = view.digits(text.edits)
        for at, digit in enumerate(digits):
            taken[at] = f"digit {digit}"
        place = theta[rows].sum(1) % spoj.PLACES
        for row, group, where in zip(rows, words, place):
            letters[group[0]] = sigma[where]
            shift = int(theta[row[-1]])
            taken[group[0]] += f", {row[0] + 1} + shift {shift} -> {where + 1}"
        return letters, taken

    signs, names = spoj.sign_table()
    ring_of = [rays.RINGS.index(key["table"][str(value)]) for value in spoj.RING_VALUES[axis.part]]
    values = spoj.ring_values(text, axis.part)
    symbols = signs[key["quarter"], spoj.anchors_of(text, axis.rule), np.array(ring_of)[values]]
    for at, symbol in enumerate(symbols):
        letters[at] = key["key"].get(names[symbol], -1)
        taken[at] = f"ring {rays.RINGS[ring_of[values[at]]]} sign {names[symbol]}"
    return letters, taken


def show_runs() -> None:
    """Family A, described: the lines shown as runs of neighbouring words on one anchor under the three rules."""
    text = spoj_text.text_of("shown", SHOWN_PAGES)
    for line in lines_of(text, SHOWN, None, 0):
        print(f"{text.loci[line[0]]}  " + " ".join(text.written[at] for at in line))
        for rule in stem_runs.RULES:
            anchors = [stem_runs.anchor(text.stems[at], rule) for at in line]
            runs = stem_runs.runs(anchors)
            places = " ".join("-" if place == stem_runs.BARE else str(place + 1) for place in anchors)
            print(f"  anchor {rule:<5} places {places}   runs of {' '.join(str(end - start) for start, end in runs)}")


if __name__ == "__main__":
    main()
