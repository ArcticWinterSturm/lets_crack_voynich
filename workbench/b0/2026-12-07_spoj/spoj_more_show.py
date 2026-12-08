"""
What the readers of spoj_more.py (families A, S, Q) write on the words of f66r.54 and f57r.3-4 and on a held-out
page of hand 2: the show of spoj_show.py for the addition.

Question  none of its own: the key found for a cell of spoj_more_run.py, shown word by word.
Measure   per line the words, the place of every anchor, what the reader takes (A: the run the word starts, its
          length, its place and the place it comes to; S: the pair; Q: ring, quarter and sign), the letter of the
          reader's key (at the first word of a unit), the solver's letter for it and the letter under the key of
          one draw of the null `line`. Letters are classes, not a claim that `a` is a.
Null      one draw of `line` (draw 0 of the cell), searched anew.
Control   none.
Merged    what spoj_common says. f66r and f57r are not pages of hand 2: they are read with its key. With two
          streams the letters of a line are shown in the order of the words, not stream by stream.

Run from data/ (after the manuscript was run by the registration of the addition):
    W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_show.py --family A --symbol digits_e --segment line
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_show.py --family A --symbol first --segment line --streams 2
    env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_show.py --family Q --part prefix --quarter e
"""

from __future__ import annotations

import argparse

import numpy as np

import spoj_run
import spoj_show
import spoj_text
import spoj_more as more
import spoj_common as spoj
from box import sources
from box.wheel import rays
from box.battery import models
from box.battery import decrypt
from box.battery import stem_runs
from box.control import streams
from box.plaintext import folded17


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--family", choices=("A", "S", "Q"), required=True)
    parser.add_argument("--unit", default="hand 2")
    parser.add_argument("--rule", default="tall", choices=stem_runs.RULES)
    parser.add_argument("--symbol", default="first")
    parser.add_argument("--segment", default="line")
    parser.add_argument("--streams", type=int, default=1)
    parser.add_argument("--keys", default="shared")
    parser.add_argument("--view", default="k2s4")
    parser.add_argument("--anchors", default="first")
    parser.add_argument("--part", default="prefix")
    parser.add_argument("--quarter", default="e")
    args = parser.parse_args()
    if args.family == "A":
        axis = more.Axis("A", args.rule, args.symbol, args.segment, args.streams, args.keys)
    elif args.family == "S":
        axis = more.Axis(
            "S", args.rule, segment=args.segment, streams=2, keys=args.keys, view=args.view, anchors=args.anchors
        )
    else:
        axis = more.Axis("Q", args.rule, part=args.part, quarter=args.quarter)

    print(sources.banner(sources.pages(language="B")))
    cell = spoj_run.Cell(args.unit, 12, axis)
    text = spoj_text.manuscript(cell.unit, cell.pages)
    views = spoj_run.views_of(cell.unit)
    model = spoj_run.model_of(cell)
    found = more.read(text, axis, views, model, streams.np_rng(spoj.SEED, cell.name, "text"))
    null = more.null_read(
        text, axis, "line", views, model,
        streams.np_rng(spoj.SEED, cell.name, "line", 0), streams.np_rng(spoj.SEED, cell.name, "line", 0, "search"),
    )  # fmt: skip
    judged = spoj.judged(found)
    latin = decrypt.solve(spoj.anchor.reading_of(found.letters), shifts=False).mapping
    print(f"cell: {cell.name}")
    print(
        f"held-out units unread {found.unread:.3f}, words that carry nothing {found.idle:.3f}; C {judged.c:.3f} E {judged.e:.3f}"
    )
    if axis.family == "Q":
        print(f"found: ring by {axis.part} {found.found['ring']}, quarter by {axis.quarter} {found.found['quarter']}")
    print("the solver's letter for each letter of the reader: " + " ".join(
        f"{mine}>{models.LATIN[int(latin[at])]}" for at, mine in enumerate(folded17.LETTERS)
    ))  # fmt: skip
    shown_latin = judged.latin[: spoj_show.LATIN_SHOWN]
    print(f"\nwhat the solver writes from the held-out pages (first {spoj_show.LATIN_SHOWN} letters): {shown_latin}")

    other = spoj_text.text_of("shown", spoj_show.SHOWN_PAGES)
    print("\nf66r.54 and f57r.3-4, read with the key of the cell:")
    shown(other, axis, views, found, null, latin, spoj_show.lines_of(other, spoj_show.SHOWN, None, 0))
    print(f"\n{spoj_show.HELD_OUT}, a held-out page of the cell (the key was not searched on it), its first lines:")
    lines = spoj_show.lines_of(text, None, spoj_show.HELD_OUT, spoj_show.HELD_LINES)
    shown(text, axis, views, found, null, latin, lines)


def shown(
    text: spoj_text.Text,
    axis: more.Axis,
    views: dict,
    found: spoj.Read,
    null: spoj.Read,
    latin: np.ndarray,
    lines: list,
) -> None:
    """The lines word by word under the key of the cell and the key of the null."""
    mine, taken = letters_under(text, axis, views, found.found)
    theirs, _ = letters_under(text, axis, views, null.found)
    places = spoj.anchors_of(text, axis.rule)
    for line in lines:
        print(f"{text.loci[line[0]]}")
        print(f"  {'word':<12}{'edit':<12}{'place':>5}  {'takes':<40}key  solver  null")
        for at in line:
            where = "-" if places[at] == spoj.BARE_PARAM else str(places[at] + 1)
            print(
                f"  {text.written[at]:<12}{text.edits[at]!s:<12}{where:>5}  {taken[at]:<40}"
                f"{spoj_show.letter(mine[at]):<3}  {spoj_show.solved(mine[at], latin):<6}  {spoj_show.letter(theirs[at])}"
            )
        print("  key:    " + "".join(spoj_show.letter(mine[at]) for at in line if mine[at] != spoj_show.IDLE))
        print("  solver: " + "".join(spoj_show.solved(mine[at], latin) for at in line if mine[at] != spoj_show.IDLE))
        print("  null:   " + "".join(spoj_show.letter(theirs[at]) for at in line if theirs[at] != spoj_show.IDLE))


def letters_under(text: spoj_text.Text, axis: more.Axis, views: dict, key: dict) -> tuple[np.ndarray, list[str]]:
    """Per word the letter a found key reads at it (at the first word of its unit, IDLE elsewhere) and what it takes."""
    letters = np.full(len(text), spoj_show.IDLE, dtype=np.int64)
    taken = [""] * len(text)
    if axis.family in ("A", "S"):
        rows, units = more.unit_rows(text, axis, views)
        for row, unit, stream in zip(rows, units.members, units.stream):
            mine = key["keys"][stream if len(key["keys"]) > 1 else 0]
            theta, sigma = np.array(mine["theta"]), np.array(mine["sigma"])
            where = int(theta[row].sum() % spoj.PLACES)
            letters[unit[0]] = sigma[where]
            what = f"run of {len(unit)}" if axis.family == "A" else "pair"
            stream_note = f" stream {stream + 1}" if axis.streams > 1 else ""
            taken[unit[0]] = f"{what}{stream_note}, {row[0] + 1} + shift {int(theta[row[-1]])} -> {where + 1}"
        return letters, taken

    signs, names = spoj.sign_table()
    ring_of = [rays.RINGS.index(key["ring"][str(value)]) for value in spoj.RING_VALUES[axis.part]]
    quarter_of = [key["quarter"][str(value)] - 1 for value in spoj.RING_VALUES[axis.quarter]]
    rings, quarters = spoj.ring_values(text, axis.part), spoj.ring_values(text, axis.quarter)
    symbols = signs[np.array(quarter_of)[quarters], spoj.anchors_of(text, axis.rule), np.array(ring_of)[rings]]
    for at, symbol in enumerate(symbols):
        letters[at] = key["key"].get(names[symbol], -1)
        taken[at] = f"ring {rays.RINGS[ring_of[rings[at]]]} quarter {quarter_of[quarters[at]] + 1} sign {names[symbol]}"
    return letters, taken


if __name__ == "__main__":
    main()
