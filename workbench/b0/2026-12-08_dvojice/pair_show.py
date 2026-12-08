"""
What a reader of pair_common.py writes, word by word: lines of the manuscript with the two halves of every word and
the two letters the found key gives them, and the Latin the battery's solver makes of the held-out pages, beside the
plant of the same axis and one draw of a null.

Question  none of its own: it shows the readings pair_run.py judges, with the same seeds.
Measure   none; per word `written  first half | second half  ->  L1 L2` (the letters after the battery's solver;
          `?` = unread: a class the learning pages did not have, or a word the split does not decompose), then the
          first SHOWN letters the solver writes from the held-out pages.
Null      one draw (the first) of the null given, read and solved the same way, shown beside.
Control   the plant of the same axis on the same text, shown beside with the share of letters read back.
Merged    what pair_common says.

A line of a LEARNING page was seen by the search of the key: its letters show what the key does, they are not a
reading held out. Only after the registration (pair_run.py register) is the manuscript looked at.

Run from data/:
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj:$W/2026-12-08_dvojice"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-08_dvojice/pair_show.py --unit f66r+f57r --pages 2 --split stem --loci f66r.54 f57r.3 f57r.4 f57r.5 f57r.6
"""

from __future__ import annotations

import argparse

import numpy as np

import pair_run
import pair_common as pair
import anchor_common as anchor
from box.battery import models
from box.battery import decrypt
from box.control import streams

SHOWN = 400


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--unit", default="f66r+f57r")
    parser.add_argument("--pages", type=int, default=2)
    parser.add_argument("--family", default="A")
    parser.add_argument("--split", default="stem")
    parser.add_argument("--order", default="12")
    parser.add_argument("--rule", default="")
    parser.add_argument("--merge", action="store_true")
    parser.add_argument("--cut", action="store_true")
    parser.add_argument("--search", type=int, default=1)
    parser.add_argument("--null", default="adjust")
    parser.add_argument("--loci", nargs="*", default=[])
    args = parser.parse_args()
    pair_run.registered()

    axis = pair.Axis(args.family, args.split, args.order, args.rule, args.merge, args.cut)
    cell = pair_run.Cell(args.unit, args.pages, axis, search=args.search)
    words = pair.manuscript(cell.unit, cell.pages, axis.cut, axis.merge)
    text, _ = pair_run.text_of(cell)
    model = pair_run.model_of(cell)
    found = pair.read(text, axis, model, streams.np_rng(pair.SEED, cell.name, "text"))
    latin, solved = solved_letters(found)
    print(f"== {cell.name}")
    print(f"   unread {found.unread:.3f}, not decomposed {found.undecomposed:.3f}, order {found.order:+.3f}")
    for locus in args.loci:
        show_line(words, text, found.every, latin, locus)
    print(f"\n-- held-out pages, the manuscript, as the solver writes them ({SHOWN} letters):")
    print("   " + solved[:SHOWN])

    planted = pair_run.Cell(args.unit, args.pages, axis, axis, search=args.search)
    plant_text, plant = pair_run.text_of(planted)
    read = pair.read(plant_text, axis, model, streams.np_rng(pair.SEED, planted.name, "text"))
    print(f"\n-- held-out pages, the plant of the same axis (letters back {pair.letters_back(read, plant.truth):.2f}):")
    print("   " + solved_letters(read)[1][:SHOWN])

    drawn = streams.np_rng(pair.SEED, cell.name, args.null, 0)
    search = streams.np_rng(pair.SEED, cell.name, args.null, 0, "search")
    null = pair.null_read(text, axis, args.null, model, drawn, search)
    print(f"\n-- held-out pages, the manuscript under the null `{args.null}`, its first draw:")
    print("   " + solved_letters(null)[1][:SHOWN])


def solved_letters(found: pair.Read) -> tuple[np.ndarray, str]:
    """Per letter of the reader (0..16) the Latin letter of the battery's solver, and the held-out pages as it writes them."""
    reading = anchor.reading_of(found.letters)
    if reading.letters() < 3:
        return np.array(["?"] * pair.LETTERS), ""

    solution = decrypt.solve(reading, shifts=False)
    latin = np.array([models.LATIN[int(letter)] for letter in solution.mapping])
    pages = ["".join(letter or "?" for letter in section) for section in solution.text(reading)]
    return latin, " / ".join(pages)


def show_line(words: pair.Text, text: pair.Halved, every: np.ndarray, latin: np.ndarray, locus: str) -> None:
    mine = [at for at, found in enumerate(words.loci) if found == locus]
    if not mine:
        print(f"\n{locus}: no such line in the text")
        return

    kind = "learning page" if text.learning()[mine[0]] else "held-out page"
    print(f"\n{locus} ({kind}):")
    for at in mine:
        letters = " ".join("?" if letter < 0 else str(latin[letter]) for letter in every[at])
        halves = (
            "not decomposed" if text.first[at] is None else f"{spelled(text.first[at])} | {spelled(text.second[at])}"
        )
        print(f"   {words.written[at]:<14} {halves:<34} -> {letters}")
    print("   read: " + "".join("?" if letter < 0 else str(latin[letter]) for at in mine for letter in every[at]))


def spelled(half: object) -> str:
    """A half of a word as text: a tuple of units run together (an empty one `-`), anything else as it prints."""
    if isinstance(half, tuple):
        return "".join(spelled(part) for part in half) or "-"
    return str(half)


if __name__ == "__main__":
    main()
