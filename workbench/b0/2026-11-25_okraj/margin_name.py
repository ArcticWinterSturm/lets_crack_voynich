"""
A variant of the wheel agent (25 Nov 2026, after a look, not RemoteFox's words): the word on the margin of f66r is not
an output but the NAME OF A SETTING of the row against ring 1 of the wheel of f57v: an item of ring 1 (or its start)
and the sign of the row that is put under its cut.

Anchor    an item of ring 1 of two glyphs or more, or a run of two or three neighbouring one-sign marks of ring 1
          read as one (d o l).
Goes      form   the word is an anchor whole, or the first n >= 2 glyphs of an anchor and one more glyph c;
          sign   form, and c is one of the signs of the block (a whole anchor has no c and counts);
          under  form, and with the row as drawn a copy of one of the block's signs stands under the cut: its
                 middle within TOLERANCE degrees of the end of the n-th glyph, or anywhere under a whole anchor;
                 measured in degrees, the quarters of the row are not of one length;
          both   under, with c itself the sign under the cut (a whole anchor: any sign of the block).
Nulls     the same counts with (signs) the tuples of signs dealt among the blocks, (wheel) the wheel dealt matched
          (box.wheel.dealt_items: the anchors keep their texts on ring 1, so form and sign do not move and only
          under and both are tested), (book) fifteen words of the lines of f66r of the same lengths.
Seen      a count with nulls and no planted control; the anchors were named after a look at the same fifteen words.
Merged    195 is read as 172, 169 as 169v of the row.

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba:../workbench/b0/2026-11-25_okraj ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-25_okraj/margin_name.py [--draws N] [--dealt N]
"""

from __future__ import annotations

import random
import argparse
import functools
import statistics
from dataclasses import dataclass

import margin_test
import margin_common as margin
import ring_choice_common as choice
from box.wheel import thread

TOLERANCE = thread.CLICK / 2
COUNTS = ("form", "sign", "under", "both")


@dataclass(frozen=True, slots=True)
class Anchor:
    text: str
    letters: tuple[str, ...]
    ends: tuple[float, ...]
    start: float


@dataclass(frozen=True, slots=True)
class Fit:
    anchor: Anchor
    size: int
    added: str
    sign: bool
    under: tuple[str, ...]
    both: bool


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--draws", type=int, default=2000, help="dealings of the signs and draws of words of the book")
    parser.add_argument("--dealt", type=int, default=200, help="dealt wheels")
    args = parser.parse_args()

    wheel = margin.drawn()
    blocks = margin.blocks()
    words = tuple(block.letters for block in blocks)
    signs = tuple(block.signs for block in blocks)
    found = [fits(wheel, word, mine) for word, mine in zip(words, signs)]
    print(f"anchors of ring 1: {' '.join(anchor.text for anchor in anchors(wheel))}")
    print(f"tolerance under the cut: {TOLERANCE:.2f} degrees\n")
    for block, mine in zip(blocks, found):
        print(f"{block.word:<7} [{' '.join(block.signs)}]: {'; '.join(described(fit) for fit in mine) or 'no anchor'}")

    true = counted(found)
    print("\nwords of 15 that go: " + ", ".join(f"{name} {true[name]}" for name in COUNTS))
    rng = random.Random(1125)
    nulls = {
        "signs": [
            counted([fits(wheel, word, mine) for word, mine in zip(words, rng.sample(signs, len(signs)))])
            for _ in range(args.draws)
        ],
        "wheel": [
            counted([fits(other, word, mine) for word, mine in zip(words, signs)])
            for other in map(margin.dealt, range(args.dealt))
        ],
        "book": [
            counted([fits(wheel, word, mine) for word, mine in zip(margin_test.book_words(words, rng), signs)])
            for _ in range(args.draws)
        ],
    }
    for kind, draws in nulls.items():
        cells = []
        for name in COUNTS:
            values = [draw[name] for draw in draws]
            p = (1 + sum(value >= true[name] for value in values)) / (1 + len(values))
            cells.append(f"{name} {statistics.fmean(values):.2f} +- {statistics.pstdev(values):.2f} (p {p:.3f})")
        print(f"  null {kind} ({len(draws)}): " + ", ".join(cells))


def counted(found: list[list[Fit]]) -> dict[str, int]:
    return {
        "form": sum(bool(mine) for mine in found),
        "sign": sum(any(fit.sign for fit in mine) for mine in found),
        "under": sum(any(fit.under for fit in mine) for mine in found),
        "both": sum(any(fit.both for fit in mine) for mine in found),
    }


def fits(wheel: margin.MarginWheel, word: tuple[str, ...], signs: tuple[str, ...]) -> list[Fit]:
    """Every anchor the word is, or starts as with one more glyph (module)."""
    known = [sign for sign in (choice.on_wheel(sign, True) for sign in signs) if sign is not None]
    copies = {sign: [mark.middle for mark in wheel.value.marks(sign) if mark.ring == 2] for sign in known}
    out = []
    for anchor in anchors(wheel):
        whole = word == anchor.letters
        size = len(word) - 1
        if not whole and not (2 <= size <= len(anchor.letters) and word[:size] == anchor.letters[:size]):
            continue
        if whole:
            span = (anchor.ends[-1] - anchor.start) % 360
            under = tuple(sign for sign in known if any((copy - anchor.start) % 360 <= span for copy in copies[sign]))
            out.append(Fit(anchor, len(word), "", True, under, bool(under)))
            continue
        cut = anchor.ends[size - 1]
        under = tuple(
            sign for sign in known if any(abs(thread.signed(copy - cut)) <= TOLERANCE for copy in copies[sign])
        )
        out.append(Fit(anchor, size, word[-1], word[-1] in known, under, word[-1] in under))
    return out


@functools.lru_cache(maxsize=4)
def anchors(wheel: margin.MarginWheel) -> tuple[Anchor, ...]:
    items = wheel.items[1]
    out = [as_anchor([item]) for item in items if len(item.glyphs) >= 2]
    for size in (2, 3):
        for first in range(len(items)):
            run = [items[(first + k) % len(items)] for k in range(size)]
            if all(len(item.glyphs) == 1 for item in run):
                out.append(as_anchor(run))
    return tuple(out)


def as_anchor(run: list) -> Anchor:
    glyphs = [found for item in run for found in item.glyphs]
    return Anchor(
        " ".join(item.text for item in run),
        tuple(found.text for found in glyphs),
        tuple(found.end for found in glyphs),
        glyphs[0].start,
    )


def described(fit: Fit) -> str:
    under = f", under the cut {' '.join(fit.under)}" if fit.under else ""
    if not fit.added:
        return f"r1 {fit.anchor.text} whole{under}"
    return f"r1 {fit.anchor.text}: {''.join(fit.anchor.letters[: fit.size])} + {fit.added}{' (a sign of the block)' if fit.sign else ''}{under}"


if __name__ == "__main__":
    main()
