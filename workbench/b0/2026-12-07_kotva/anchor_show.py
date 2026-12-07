"""
What the additive reader of anchor_common.py writes on actual words: the lines f66r.50 to .55, f57r.1 to .6 and the
first lines of a held-out page (f75v) and of a learning page (f76r) of hand 2, word by word (stem, adjustment, place
on the row, letter), read with the key of one cell of the manuscript run, and beside it with the key of one draw of
the null `line` of the same cell.

Question  what does a word look like under the key the run found, and does the key of a null look any different?
Measure   none; a listing. The letters are the reader's own classes (the battery's solver relabels them, its letter
          is in the column `solver`), not a claim that `a` is a.
Null      the key searched on draw 0 of the null `line` of the same cell, by the same code.
Control   none here (anchor_run.py).
Merged    what the axis says (anchor_common, Word).

The key is searched again with the seeds of anchor_run.py, so it is the key of the run. With --unit f57r+f66r
--pages 2 the key is the one searched on f66r (f57r is its held-out page). f66r is not a page of the hands the keys
were searched on: a word is read when its stem and its adjustment were both seen on the learning
pages of the hand, else it is unread (`.`).

Run from data/:
    X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva"
    env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_show.py --unit "hand 2" --delta sum --reach near --anchor tall
"""

from __future__ import annotations

import argparse

import numpy as np

import anchor_run
import anchor_common as anchor
import homofon_common as homofon
from box import sources
from box.battery import models
from box.battery import decrypt
from box.control import streams
from box.plaintext import folded17

PAGE_LINES = 5
SHIFTS_SHOWN = 40
F66R_LOCI = tuple(f"f66r.{line}" for line in range(50, 56))
F57R_LOCI = tuple(f"f57r.{line}" for line in range(1, 7))


def key_of(cell: anchor_run.Cell, null: bool) -> anchor.Read:
    text, _ = anchor_run.text_of(cell)
    if not null:
        return anchor.read(text, cell.axis, anchor_run.model_of(cell), streams.np_rng(anchor.SEED, cell.name, "text"))
    drawn = anchor.null_text(text, "line", streams.np_rng(anchor.SEED, cell.name, "line", 0))
    return anchor.read(
        drawn, cell.axis, anchor_run.model_of(cell), streams.np_rng(anchor.SEED, cell.name, "line", 0, "search")
    )


def solver_letters(found: anchor.Read) -> np.ndarray:
    """Per letter of the reader the Latin letter the battery's solver gives it on the held-out pages."""
    return decrypt.solve(anchor.reading_of(found.letters), shifts=False).mapping


def lines_of(page: str, loci: tuple[str, ...] | None, count: int) -> list[list[homofon.Token]]:
    """The lines of a page as tokens: those whose locus is among `loci`, or the first `count`."""
    out = []
    for line in sources.page(page)[0].lines():
        tokens = [
            homofon.Token(tuple(word.readings()[0]), word.written, word.locus) for word in line if word.readings()[0]
        ]
        if tokens and (loci is None or tokens[0].locus in loci):
            out.append(tokens)
    return out if loci is not None else out[:count]


def shown(
    tokens: list[homofon.Token], cell: anchor_run.Cell, found: anchor.Read, null: anchor.Read, latin: np.ndarray
) -> None:
    labels = [anchor.label_of(token.units, cell.axis.merge) for token in tokens]
    rows = found.numbering.rows(labels, cell.axis)
    places, letters = found.key.places(rows), found.key.letters(rows)
    other = null.key.letters(null.numbering.rows(labels, cell.axis))
    print(f"{tokens[0].locus}")
    print(f"  {'word':<12}{'stem':<10}{'adjustment':<14}{'place':>5}  key  solver  null")
    for token, label, place, letter, drawn in zip(tokens, labels, places, letters, other):
        mine = folded17.LETTERS[letter] if letter >= 0 else "."
        solved = models.LATIN[int(latin[letter])] if letter >= 0 else "."
        theirs = folded17.LETTERS[drawn] if drawn >= 0 else "."
        where = str(place + 1) if place >= 0 else "."
        print(
            f"  {token.written:<12}{''.join(label[0]):<10}{label[1]!s:<14}{where:>5}  {mine:<3}  {solved:<6}  {theirs}"
        )
    print("  key:    " + "".join(folded17.LETTERS[letter] if letter >= 0 else "." for letter in letters))
    print("  solver: " + "".join(models.LATIN[int(latin[letter])] if letter >= 0 else "." for letter in letters))
    print("  null:   " + "".join(folded17.LETTERS[letter] if letter >= 0 else "." for letter in other))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--unit", default="hand 2")
    parser.add_argument("--pages", type=int, default=12)
    parser.add_argument("--delta", default="whole", choices=anchor.DELTA_AXIS)
    parser.add_argument("--reach", default="free", choices=anchor.REACH_AXIS)
    parser.add_argument("--merge", action="store_true")
    parser.add_argument("--anchor", default="free", choices=("free", *anchor.ANCHOR_AXIS))
    parser.add_argument("--bare", default="common", choices=anchor.BARE_AXIS)
    parser.add_argument("--language", default="latin")
    args = parser.parse_args()
    axis = anchor.Axis(args.delta, args.reach, args.merge, args.anchor, args.bare)
    cell = anchor_run.Cell(args.unit, args.pages, axis, args.language)
    print(sources.banner(sources.pages(language="B")))
    print(f"cell: {cell.name}")
    found, null = key_of(cell, False), key_of(cell, True)
    latin = solver_letters(found)
    print(
        f"learned on {found.learned_letters} words, {len(found.numbering.number)} parameters; held-out words unread {found.unread:.3f}"
    )
    print(
        "alphabet on the row (place 1..17, the reader's letters): "
        + " ".join(folded17.LETTERS[letter] for letter in found.key.sigma)
    )
    print(
        "solver's letter for each reader's letter: "
        + " ".join(f"{mine}>{models.LATIN[int(latin[k])]}" for k, mine in enumerate(folded17.LETTERS))
    )
    shifts = sorted(
        (part, int(found.key.theta[number]))
        for part, number in found.numbering.number.items()
        if part[0] not in ("stem", "anchor")
    )
    print(
        "shifts (value on the row, 0..16), the most used first by name: "
        + " ".join(f"{part[1]!s}={value}" for part, value in shifts[:SHIFTS_SHOWN])
    )
    print("\nf66r, lines 50 to 55:")
    for tokens in lines_of("f66r", F66R_LOCI, 0):
        shown(tokens, cell, found, null, latin)
    print("\nf57r, lines 1 to 6:")
    for tokens in lines_of("f57r", F57R_LOCI, 0):
        shown(tokens, cell, found, null, latin)
    print("\nf75v, a HELD-OUT page of hand 2 (the key was not searched on it); its first lines:")
    for tokens in lines_of("f75v", None, PAGE_LINES):
        shown(tokens, cell, found, null, latin)
    print("\nf76r, a learning page of hand 2 (the key was searched on it); its first lines:")
    for tokens in lines_of("f76r", None, PAGE_LINES):
        shown(tokens, cell, found, null, latin)


if __name__ == "__main__":
    main()
