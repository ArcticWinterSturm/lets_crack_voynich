"""
What a reader of state_common.py writes, word by word: lines of the manuscript with the state every word is read in
and the letters the found key gives it, and the Latin the battery's solver makes of the held-out pages, beside the
plant of the same view and one draw of a null.

Question  none of its own: it shows the readings state_run.py judges, with the same seeds.
Measure   none; per word `written  stem | edit  in <state>  ->  letters` (the letters after the battery's solver;
          `?` = unread: a parameter or class the learning pages did not have, a setting, the rest of a broken walk),
          then the first SHOWN letters the solver writes from the held-out pages.
Null      one draw (the first) of the null given, read and solved the same way, shown beside.
Control   the plant of the same view on the same text, shown beside with the share of letters read back.
Merged    what state_common says.

A line of a LEARNING page was seen by the search of the key: its letters show what the key does, they are not a
reading held out. Only after the registration (state_run.py register) is the manuscript looked at.

Run from data/ (W, X as in state_run.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_stav/state_show.py --unit 'f57r+f88v>f66r' --pages 3 --family S1A --state end7 --loci f66r.54 f57r.3 f57r.4 f57r.5 f57r.6
"""

from __future__ import annotations

import argparse

import numpy as np

import state_run
import pair_common as pair
import state_common as st
import anchor_common as anchor
from box.battery import models
from box.battery import decrypt
from box.control import streams

SHOWN = 400


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--unit", default=state_run.SPECIAL)
    parser.add_argument("--pages", type=int, default=3)
    parser.add_argument("--family", default="S1A")
    parser.add_argument("--state", default="")
    parser.add_argument("--start", default="")
    parser.add_argument("--reset", default="line")
    parser.add_argument("--opening", default="read")
    parser.add_argument("--edit", default="whole")
    parser.add_argument("--bench", default="")
    parser.add_argument("--clean", default="raw")
    parser.add_argument("--search", type=int, default=1)
    parser.add_argument("--null", default="seam")
    parser.add_argument("--loci", nargs="*", default=[])
    args = parser.parse_args()
    state_run.registered(args.clean != "raw")

    view = st.View(args.family, args.state, args.start, args.reset, args.opening, edit=args.edit, bench=args.bench)
    cell = state_run.Cell(args.unit, args.pages, view, search=args.search, clean=args.clean)
    text, _ = state_run.text_of(cell)
    model = st.model_of(cell.language)
    cols = st.columns_of(text, view)
    found = st.read(cols, view, model, streams.np_rng(st.SEED, cell.name, "text"))
    latin, solved = solved_letters(found)
    print(f"== {cell.name}")
    print(f"   unread {found.unread:.3f}, order {found.order:+.3f}")
    for locus in args.loci:
        show_line(text, cols, found.every, latin, locus)
    print(f"\n-- held-out pages, the manuscript, as the solver writes them ({SHOWN} letters):")
    print("   " + solved[:SHOWN])

    planted = state_run.Cell(args.unit, args.pages, view, view, search=args.search, clean=args.clean)
    plant_text, plant = state_run.text_of(planted)
    read = st.text_read(plant_text, view, model, streams.np_rng(st.SEED, planted.name, "text"))
    print(f"\n-- held-out pages, the plant of the same view (letters back {pair.letters_back(read, plant.truth):.2f}):")
    print("   " + solved_letters(read)[1][:SHOWN])

    drawn = streams.np_rng(st.SEED, cell.name, args.null, 0)
    search = streams.np_rng(st.SEED, cell.name, args.null, 0, "search")
    null = st.null_read(text, view, args.null, model, drawn, search)
    print(f"\n-- held-out pages, the manuscript under the null `{args.null}`, its first draw:")
    print("   " + solved_letters(null)[1][:SHOWN])


def solved_letters(found: pair.Read) -> tuple[np.ndarray, str]:
    """Per letter of the reader (0..16) the Latin letter of the battery's solver, and the held-out pages as it writes them."""
    reading = anchor.reading_of(found.letters)
    if reading.letters() < 3:
        return np.array(["?"] * st.LETTERS), ""

    solution = decrypt.solve(reading, shifts=False)
    latin = np.array([models.LATIN[int(letter)] for letter in solution.mapping])
    pages = ["".join(letter or "?" for letter in section) for section in solution.text(reading)]
    return latin, " / ".join(pages)


def show_line(text: pair.Text, cols: st.Columns, every: np.ndarray, latin: np.ndarray, locus: str) -> None:
    mine = [at for at, found in enumerate(text.loci) if found == locus]
    if not mine:
        print(f"\n{locus}: no such line in the text")
        return

    kind = "learning page" if cols.learning()[mine[0]] else "held-out page"
    print(f"\n{locus} ({kind}):")
    for at in mine:
        letters = " ".join("?" if letter < 0 else str(latin[letter]) for letter in every[at])
        word = f"{spelled(cols.stem[at])} | {cols.edit[at]}"
        print(f"   {text.written[at]:<14} {word:<26} in {spelled(cols.state[at]) or '-':<8} -> {letters}")
    print("   read: " + "".join("?" if letter < 0 else str(latin[letter]) for at in mine for letter in every[at]))


def spelled(part: object) -> str:
    """A part of a word as text: a tuple of units run together, anything else as it prints."""
    if isinstance(part, tuple):
        return "".join(spelled(unit) for unit in part)
    return str(part)


if __name__ == "__main__":
    main()
