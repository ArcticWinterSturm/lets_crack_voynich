"""
What a reader of unit_common.py writes, on words: chosen lines of a stretch word by word (the units of every word or
its anchor, and the letters of the found key), and what the battery's solver writes from the held-out part of the
manuscript beside the plant of the same view and one draw of a null.

Question  none of its own: the showing of one cell of unit_run.py (the same seeds, so the letters are those of the
          row in the result file).
Measure   none. Null: draw 0 of the null named. Control: the plant of the view.
Merged    what unit_common says.

Run from data/ (X = the path of unit_pool.py's docstring):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_jednotky/unit_show.py --unit 'f57r+f88v>f66r' --pages 3 \
        --axis '{"family": "U", "split": "fewest", "maps": "one", "key": "text"}' --lines f66r.54 f57r.3 f57r.4 f57r.5 f57r.6
"""

from __future__ import annotations

import json
import argparse

import unit_run
import unit_common as unit
import spoj_common as spoj
from box.control import streams
from box.plaintext import folded17

SHOWN = 160


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--unit", required=True)
    parser.add_argument("--pages", type=int, required=True)
    parser.add_argument("--axis", required=True, help="the fields of unit_common.Axis as JSON")
    parser.add_argument("--lines", nargs="*", default=[])
    parser.add_argument("--null", default="line")
    parser.add_argument("--search", type=int, default=1)
    args = parser.parse_args()
    axis = unit.Axis(**json.loads(args.axis))
    cell = unit_run.Cell(args.unit, args.pages, axis, search=args.search)
    text = unit_run.text_of(cell.unit, cell.pages, None, "", 1, axis.text)[0]
    found = unit_run.reading(cell, text, "text", None, streams.np_rng(unit.SEED, cell.name, "text"))
    print(f"{cell.name}")
    print(f"learning pages: {', '.join(name for name, held in zip(text.pages, unit.held_pages(text)) if not held)}")
    for line in args.lines:
        show_line(text, axis, found, line)

    print(f"\nwhat the solver writes from the held-out part (the first {SHOWN} letters)")
    print(f"  manuscript  {spoj.judged(found).latin[:SHOWN]}")
    plant = unit_run.Cell(args.unit, args.pages, axis, axis, search=args.search)
    planted = unit_run.text_of(plant.unit, plant.pages, axis, "", 1, axis.text)[0]
    read = unit_run.reading(plant, planted, "text", None, streams.np_rng(unit.SEED, plant.name, "text"))
    print(f"  plant       {spoj.judged(read).latin[:SHOWN]}")
    drawn = streams.np_rng(unit.SEED, cell.name, args.null, 0)
    search = streams.np_rng(unit.SEED, cell.name, args.null, 0, "search")
    null = unit_run.reading(cell, text, args.null, drawn, search)
    print(f"  {args.null:<11} {spoj.judged(null).latin[:SHOWN]}")


def show_line(text: unit.pair.Text, axis: unit.Axis, found: unit.Read, line: str) -> None:
    """A line word by word: the written word, its units (U) or the place of its anchor (K), the letters of the key."""
    words = [at for at, locus in enumerate(text.loci) if locus == line or locus.startswith(line + ".")]
    if not words:
        print(f"\n{line}: not in the stretch")
        return

    held = unit.held_pages(text)[text.page[words[0]]]
    print(f"\n{line} ({'held-out' if held else 'learning'} page, paragraph {int(text.paragraph[words[0]])})")
    if axis.family == "K":
        own = unit.steps_of(text, axis, unit.learning_words(text, False)).own
        for at in words:
            place = "bare" if own[at] > unit.PLACES else "-" if own[at] < 0 else str(int(own[at]) + 1)
            print(f"   {text.written[at]:<12} place {place:<5} -> {letter_of(found.every[at])}")
        print("   reads: " + "".join(letter_of(found.every[at]) for at in words))
        return

    units = unit.flat(unit.cut(text, axis.split), axis.maps)
    for at in words:
        mine = units.word == at
        pieces = " | ".join(
            " ".join(label[1]) if isinstance(label[1], tuple) else str(label[1])
            for label, keep in zip(units.label, mine)
            if keep
        )
        print(f"   {text.written[at]:<12} {pieces:<28} -> {''.join(letter_of(letter) for letter in found.every[mine])}")
    print(
        "   reads: " + " ".join("".join(letter_of(letter) for letter in found.every[units.word == at]) for at in words)
    )


def letter_of(letter: int) -> str:
    return "?" if letter < 0 else folded17.unfold([int(letter)])


if __name__ == "__main__":
    main()
