"""
Lines of a stretch as the syllable reader reads them, to be looked at: the manuscript, the plant of the same view on
its shape, and one draw of a null of the manuscript, side by side; per line the written words, the syllable of
every word (`·` a word the key does not read) and the syllables run together.

Question  none of its own: what the reading of a cell of syll_run.py looks like.
Measure   the key searched as syll_run.part_row searches it (the same seeds, so the key of the row of the result
          file); `--elsewhere` reads the lines of ANOTHER stretch by the key found on the learning pages of the
          first: the same key in another hand is an assumption of its own, and what is shown so is no verdict.
Null      one draw of `--null` (the draw 0 of syll_run).
Control   the plant of the view, shown the same way with what was written there.
Merged    what syll_common says.

Run from data/ (X as in syll_run.py):
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_show.py --stretch "hand 2 all" --form K --share 0.9 --top 128 --lines f26v.2 f26v.3
    env $X ~/voynich_venv/bin/python3 $W/2026-12-09_slabiky/syll_show.py --stretch "hand 2 all" --form K --share 0.9 --top 128 --elsewhere "f57r+f88v>f66r" --lines f66r.50 f57r.3
"""

from __future__ import annotations

import argparse

import numpy as np

import syll_run
import syll_text
import syll_common as syll
from box.control import streams

UNREAD = "·"
MOST = 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--stretch", required=True)
    parser.add_argument("--form", choices=("K", "S"), required=True)
    parser.add_argument("--language", default="latin")
    parser.add_argument("--words", action="store_true", help="syllables cut word by word, not across the spaces")
    parser.add_argument("--model", default="pairs")
    parser.add_argument("--share", type=float, default=0.99)
    parser.add_argument("--top", type=int, default=0)
    parser.add_argument("--raw", action="store_true", help="the text as it is, not cleaned")
    parser.add_argument("--seed", type=int, default=syll_run.SEEDS[0])
    parser.add_argument("--null", default="seam")
    parser.add_argument("--elsewhere", default="", help="read the lines of this stretch by the key of --stretch")
    parser.add_argument("--lines", nargs="*", default=[], help="loci, or prefixes of loci (a page)")
    parser.add_argument("--held", type=int, default=0, help="this many held-out pages: the first, ..., the last")
    parser.add_argument(
        "--most", type=int, default=0, help="of every page asked for, whole lines up to about this many words"
    )
    args = parser.parse_args()
    clean = "" if args.raw else syll_text.CLEAN
    view = syll.View(args.form, args.language, not args.words, args.model, args.share, args.top, clean)
    shape = syll_text.manuscript(args.stretch, clean)
    other = syll_text.manuscript(args.elsewhere, clean) if args.elsewhere else None
    plant = syll.planted(shape, view, args.seed)
    if args.held and other is None:
        held = [shape.pages[number] for number in np.unique(shape.page[~syll_text.learning(shape)])]
        args.lines += [held[at] for at in np.linspace(0, len(held) - 1, args.held).round().astype(int)]
    global MOST
    MOST = args.most
    cells = {
        "manuscript": (syll_run.Cell(args.stretch, view, "manuscript", args.seed), shape, None),
        "plant": (syll_run.Cell(args.stretch, view, "plant", args.seed), plant.text, plant.truth),
    }
    print(f"{args.stretch} | {view} | seed {args.seed}" + f" | read elsewhere: {args.elsewhere}" * bool(other))
    for name, (cell, text, truth) in cells.items():
        found = syll.columns(text, view)
        read = syll.read(found, view, streams.np_rng(syll.SEED, "search", cell.name))
        if other is not None and name == "manuscript":
            show(
                f"{name}, the key of {args.stretch} on {args.elsewhere}",
                other,
                syll.read_elsewhere(found, read.key, other, view),
                None,
                view,
                args.lines,
            )
        elif other is None:
            show(name, text, read.every, truth, view, args.lines)
        if name == "manuscript":
            null = syll.null_text(shape, args.null, streams.np_rng(syll.SEED, "null", cell.name, args.null, 0))
            columns = syll.columns(null, view)
            again = syll.read(columns, view, streams.np_rng(syll.SEED, "search", cell.name, args.null, 0))
            if other is None:
                show(f"null {args.null}, draw 0", null, again.every, None, view, args.lines)
            else:
                elsewhere = syll.read_elsewhere(columns, again.key, other, view)
                show(f"null {args.null}, draw 0: its key on {args.elsewhere}", other, elsewhere, None, view, args.lines)


def show(title: str, text, ids: np.ndarray, truth, view: syll.View, wanted: list[str]) -> None:
    """The lines of a text whose locus is one of `wanted` or begins with one followed by a dot."""
    names = [*syll.models(view)[0].syllables, UNREAD]
    print(f"\n== {title}")
    shown = dict.fromkeys(wanted, 0)
    for locus in dict.fromkeys(text.loci):
        want = next((want for want in wanted if locus == want or locus.startswith(want + ".")), None)
        if want is None or (MOST and shown[want] >= MOST):
            continue

        shown[want] += sum(found == locus for found in text.loci)

        at = [k for k, found in enumerate(text.loci) if found == locus]
        syllables = [names[ids[k]] for k in at]
        print(f"{locus}  {' '.join(text.written[k] for k in at)}")
        print(f"{'':{len(locus)}}  {' '.join(syllables)}")
        print(f"{'':{len(locus)}}  {''.join(syllable if syllable != UNREAD else '?' for syllable in syllables)}")
        if truth is not None:
            print(f"{'':{len(locus)}}  written: {' '.join(truth[k] for k in at)}")


if __name__ == "__main__":
    main()
