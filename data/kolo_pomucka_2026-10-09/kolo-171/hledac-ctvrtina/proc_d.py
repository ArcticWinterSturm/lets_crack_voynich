"""
Procedure (d): a word of the column of f66r joins the quarters its signs name. Is the word like the
inscription of the centre of the wheel of f57v that lies on the way between them?

The centre has four inscriptions written along the circle (arcs) and four written as rays. Each lies at one
of the four bounds between the quarters (PLACES: the bound, the angles the arc spans or the ray heads to).

Way       For every word of the column: the quarters its signs name (the hypothesis of trial 7), in the order
          of the signs. A step to the neighbouring quarter crosses one bound, and the arc and the ray of
          that bound lie on the way. A step to the quarter opposite goes across the centre, along the line
          from the 171 of one to the 171 of the other; on the way lie the arcs that line crosses.
Likeness  For every word and every inscription: the longest run of glyphs they share, read forward and with
          the inscription read backward (a ray is written from the centre outward, so from the row inward it
          reads backward), and how many glyphs are left over when the two are set against each other as
          heaps of glyphs (0 is an anagram).
Fits      A word fits when an inscription on its way shares with it a run of RUN glyphs or more, or is its
          anagram to within SPARE glyphs.

Against it the signs of the column dealt again among their places (DEALS times).

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/proc_d.py
"""

from __future__ import annotations

import random
import common
import statistics
import f66r_line_decoding as decoding
from collections import Counter

PLACES = {
    "otodaram": ("arc", (1, 2), 43, 72),
    "aralarar": ("ray", (1, 2), 57.2, 57.2),
    "oparairdly": ("arc", (2, 3), 124, 156),
    "okeely": ("ray", (2, 3), 134.6, 134.6),
    "olkeedal": ("arc", (3, 4), 196, 226),
    "ocfhor": ("ray", (3, 4), 225.5, 225.5),
    "okear": ("ray", (3, 4), 225.5, 225.5),
    "otardaly": ("arc", (4, 1), 255, 306),
    "arkaldy": ("ray", (4, 1), 327.2, 327.2),
}
RUN = 3
SPARE = 1
OPPOSITE = 2


def main() -> None:
    drawn = common.wheel()
    row = common.row_of(drawn)
    index = {quarter: row[(quarter - 1) * common.QUARTER + 13].middle for quarter in range(1, common.QUARTERS + 1)}
    print("the 171 of each quarter stands at " + ", ".join(f"q{quarter}: {angle:.0f}" for quarter, angle in index.items()) + "\n")

    blocks = [(block.word, block.signs) for block in decoding.blocks_of_leaf()]
    print("== every word of the column against every inscription of the centre: run forward / run backward / glyphs left over ==")
    print(f"  {'':<8} " + " ".join(f"{name:<11}" for name in PLACES))
    for word, signs in blocks:
        print(f"  {word:<8} " + " ".join(f"{run(word, name)}/{run(word, name, True)}/{left_over(word, name):<7}" for name in PLACES))
    print()

    print("== the way of every word and the inscriptions on it ==")
    for word, signs in blocks:
        quarters = named(signs)
        on_way = on_the_way(quarters, index)
        alike = [name for name in PLACES if is_like(word, name)]
        mark = "fits" if set(on_way) & set(alike) else "no" if on_way else "-"
        print(f"  {word:<8} {' '.join(signs):<10} quarters {' '.join(str(quarter) for quarter in quarters) or '-':<6} on the way: {' '.join(on_way) or '-':<28} like: {' '.join(alike) or '-':<28} {mark}")

    real = fitting(blocks, index)
    with_way = sum(bool(on_the_way(named(signs), index)) for _, signs in blocks)
    counts, ways = [], []
    for number in range(common.DEALS):
        again = dealt(blocks, random.Random(common.SEED + number))
        counts.append(fitting(again, index))
        ways.append(sum(bool(on_the_way(named(signs), index)) for _, signs in again))
    print(f"\n  words with a way: {with_way} of {len(blocks)} (signs dealt again usually {statistics.median(ways):g})")
    print(f"  fits at {real} of {with_way}; signs dealt again usually {statistics.median(counts):g} (as many or more in {sum(count >= real for count in counts)} of {common.DEALS})")

    print("\n== words like an inscription, wherever it lies: the bound of the inscription and the quarters the signs name ==")
    for word, signs in blocks:
        for name in PLACES:
            if is_like(word, name):
                kind, bound, start, end = PLACES[name]
                print(f"  {word:<8} {' '.join(signs):<10} {name:<11} {kind} at the bound {bound[0]}|{bound[1]} ({start:g} to {end:g})   signs name {named(signs) or '-'}")


def named(signs: list[str]) -> list[int]:
    """
    The quarters the signs name, in order, a quarter named twice running kept once.
    """
    quarters: list[int] = []
    for sign in signs:
        for quarter in common.QUARTER_OF_SIGN.get(sign, ()):
            if not quarters or quarters[-1] != quarter:
                quarters.append(quarter)
    return quarters


def on_the_way(quarters: list[int], index: dict[int, float]) -> list[str]:
    found = []
    for one, other in zip(quarters, quarters[1:]):
        if abs(one - other) == OPPOSITE:
            found += [name for name, (kind, _, start, end) in PLACES.items() if kind == "arc" and any((index[quarter] - start) % 360 <= (end - start) % 360 for quarter in (one, other))]
            continue

        bound = (one, other) if (other - one) % common.QUARTERS == 1 else (other, one)
        found += [name for name, (_, at, _, _) in PLACES.items() if at == bound]
    return list(dict.fromkeys(found))


def is_like(word: str, name: str) -> bool:
    return max(run(word, name), run(word, name, True)) >= RUN or left_over(word, name) <= SPARE


def run(word: str, name: str, backward: bool = False) -> int:
    left, right = common.glyphs(word), common.glyphs(name)
    if backward:
        right = right[::-1]

    return max((size for size in range(1, len(left) + 1) for at in range(len(left) - size + 1) if holds(right, left[at : at + size])), default=0)


def holds(longer: common.Glyphs, piece: common.Glyphs) -> bool:
    return any(longer[at : at + len(piece)] == piece for at in range(len(longer) - len(piece) + 1))


def left_over(word: str, name: str) -> int:
    left, right = Counter(common.glyphs(word)), Counter(common.glyphs(name))
    return sum(((left - right) + (right - left)).values())


def fitting(blocks: list[tuple[str, list[str]]], index: dict[int, float]) -> int:
    return sum(any(is_like(word, name) for name in on_the_way(named(signs), index)) for word, signs in blocks)


def dealt(blocks: list[tuple[str, list[str]]], rng: random.Random) -> list[tuple[str, list[str]]]:
    signs = [sign for _, group in blocks for sign in group]
    rng.shuffle(signs)
    again, at = [], 0
    for word, group in blocks:
        again.append((word, signs[at : at + len(group)]))
        at += len(group)
    return again


if __name__ == "__main__":
    main()
