"""
Do the items with f and with p lie in the half of the wheel where the row has that sign at its place 9 (f in
quarters 1 and 2, p in 3 and 4) more than chance, and what does the centre (ocfhor, oparairdly) do?

Given      the 4 quarters of the row (box.sources.wheel.geometry().quarters, the drawn position); the items of rings
           1 and 3 that hold f (6) or p (2), and with ring 4 (one more f: 7 f, 2 p); an item's place is the middle of
           the arc of its measured glyphs (box.sources.wheel.glyphs). A match: an f item in quarters 1-2, a p item
           in 3-4. Control of the cut: the halves turned by a quarter (f in 2-3, p in 4-1).
Nulls      DRAWS draws each: (1) matched across rings (box.wheel.dealt_items.dealt_rings pooled, matched: an item
           only onto the place of an item with as many signs, on any of the rings dealt; items with a mark stay);
           (2) the items of each ring permuted over its own places (dealt_rings, not matched, not pooled); (3) each
           ring turned by a random angle (the order kept, so items that stand together stay together).
           Reported: the distribution of the number of matches and p = share of draws with all matching.
Centre     the nine inscriptions with two angles each: the one angle box.sources.wheel.centre() gives, and the
           glyphs measured (box.sources.wheel.glyphs of the centre: an inscription along an arc spans its glyphs, an
           inscription along a ray has its glyphs at nearly one angle). The two readings of the anomaly turned
           into maps of the angle: a mirror (the centre is the back of the disc) and reading against the row both
           send an angle t to 2 * zero - t (zero = the start of the row); a turn by half (t + 180) is a third map
           for comparison. For each map: the half the f and p inscriptions land in, and for every inscription the
           items of rings 1 and 3 within WINDOW degrees of its angle that share a pair of letters with it
           (identity against the map), against random turns of the centre.

Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/fp_halves.py --part halves|centre
"""

from __future__ import annotations

import random
import argparse
import functools
import itertools
import dataclasses
from collections import Counter

from box.wheel import envelope
from box.wheel import dealt_items
from box.sources import wheel

DRAWS = 4000
TURNS = 2000
WINDOW = 10.0
HALVES = {"row halves (f q1-2, p q3-4)": ({1, 2}, {3, 4}), "halves turned a quarter (f q2-3, p q4-1)": ({2, 3}, {4, 1})}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--part", choices=("halves", "centre"), required=True)
    args = parser.parse_args()
    quarters = wheel.geometry().quarters
    if args.part == "centre":
        centre(quarters)
        return

    print(f"quarters start at {quarters}; zero of the row {quarters[0]}")
    for rings in ((1, 3), (1, 3, 4)):
        drawn = {ring: tuple(wheel.glyphs(ring)) for ring in rings}
        items = [(ring, item) for ring in rings for item in drawn[ring] if letter_of(item)]
        print(
            f"\n######## rings {rings}: {len(items)} items, {sum(letter_of(i) == 'f' for _, i in items)} with f, {sum(letter_of(i) == 'p' for _, i in items)} with p"
        )
        print(
            "   "
            + ", ".join(
                f"r{ring}:{item.text}@{middle(item):.0f} q{envelope.quarter_of(middle(item), quarters)}"
                for ring, item in items
            )
        )
        observed = {name: matches(drawn, quarters, *halves) for name, halves in HALVES.items()}
        for name in HALVES:
            print(f"   {name}: drawn wheel {observed[name]} of {len(items)}")
        for null_name, draw in nulls(drawn):
            counts = {name: Counter() for name in HALVES}
            for seed in range(DRAWS):
                dealt = draw(random.Random(seed))
                for name, halves in HALVES.items():
                    counts[name][matches(dealt, quarters, *halves)] += 1
            for name in HALVES:
                every = counts[name].get(len(items), 0)
                at_least = sum(c for k, c in counts[name].items() if k >= observed[name])
                print(
                    f"   {null_name:<28} {name:<42} all {len(items)}: {every / DRAWS:.4f}; >= drawn ({observed[name]}): {at_least / DRAWS:.4f}; {dict(sorted(counts[name].items()))}",
                    flush=True,
                )


def letter_of(item) -> str:
    text = item.text.replace("@", "")
    if "f" in text:
        return "f"
    return "p" if "p" in text else ""


def middle(item) -> float:
    return (item.start + ((item.end - item.start) % 360) / 2) % 360


def matches(rings: dict, quarters: tuple[float, ...], f_half: set[int], p_half: set[int]) -> int:
    found = 0
    for items in rings.values():
        for item in items:
            letter = letter_of(item)
            if letter:
                found += envelope.quarter_of(middle(item), quarters) in (f_half if letter == "f" else p_half)
    return found


def nulls(drawn: dict) -> list:
    return [
        ("matched across rings", lambda rng: dealt_items.dealt_rings(drawn, rng, pooled=True, matched=True)),
        ("permuted within each ring", lambda rng: dealt_items.dealt_rings(drawn, rng)),
        ("each ring turned at random", lambda rng: turned(drawn, rng)),
    ]


def turned(drawn: dict, rng: random.Random) -> dict:
    out = {}
    for ring, items in drawn.items():
        turn = rng.uniform(0, 360)
        out[ring] = tuple(Placed(item.text, (item.start + turn) % 360, (item.end + turn) % 360) for item in items)
    return out


@dataclasses.dataclass(frozen=True, slots=True)
class Placed:
    """An item turned with its ring: its text and arc."""

    text: str
    start: float
    end: float


def centre(quarters: tuple[float, ...]) -> None:
    zero = quarters[0]
    single = {item.text: item.start for item in wheel.centre()}
    glyphs = {item.text: item for item in wheel.glyphs(wheel.CENTRE_RING)}
    angles = {}
    for text, item in glyphs.items():
        starts = [g.start for g in item.glyphs]
        angle = middle(item) if item.layout != "ray" else sum(starts) / len(starts)
        angles[text] = (single[text], angle)
    maps = {
        "as drawn": lambda t: t % 360,
        "mirror / against the row (2 zero - t)": lambda t: (2 * zero - t) % 360,
        "half turn (t + 180)": lambda t: (t + 180) % 360,
    }
    print("inscription   layout  one angle (quarter)   glyphs (quarter)   glyph order along the arc")
    for text, item in glyphs.items():
        a, b = angles[text]
        order = (
            "clockwise"
            if item.layout != "ray" and item.glyphs[-1].start > item.glyphs[0].start
            else "-" if item.layout == "ray" else "counter-clockwise"
        )
        print(
            f"  {text:<12} {item.layout:<6}  {a:6.1f} (q{envelope.quarter_of(a, quarters)})        {b:6.1f} (q{envelope.quarter_of(b, quarters)})       {order}"
        )
    for name, move in maps.items():
        print(f"\n-- map {name}")
        for text in ("ocfhor", "oparairdly"):
            letter = "f" if "f" in text else "p"
            want = {1, 2} if letter == "f" else {3, 4}
            got = [envelope.quarter_of(move(angle), quarters) for angle in angles[text]]
            print(
                f"   {text} ({letter}): one angle -> q{got[0]} {'in' if got[0] in want else 'NOT in'} its half; glyphs -> q{got[1]} {'in' if got[1] in want else 'NOT in'} its half"
            )
        shared = {text: neighbours_sharing(text, move(angles[text][1])) for text in glyphs}
        total = sum(len(v) for v in shared.values())
        null = []
        rng = random.Random(1124)
        for _ in range(TURNS):
            turn = rng.uniform(0, 360)
            null.append(sum(len(neighbours_sharing(text, move(angles[text][1]) + turn)) for text in glyphs))
        print(
            f"   items of rings 1, 3 within {WINDOW:.0f} degrees sharing a pair of letters with the inscription: {total} ({'; '.join(f'{t}: {' '.join(v) or '-'}' for t, v in shared.items())})"
        )
        print(
            f"   random turns of the centre: mean {sum(null) / TURNS:.2f}, share >= {total}: {sum(n >= total for n in null) / TURNS:.3f}"
        )


def neighbours_sharing(text: str, angle: float) -> list[str]:
    pairs = set(itertools.pairwise(text))
    found = []
    for name, at, item_pairs in ring_items():
        off = abs((at - angle + 180) % 360 - 180)
        if off <= WINDOW and pairs & item_pairs:
            found.append(name)
    return found


@functools.cache
def ring_items() -> tuple[tuple[str, float, frozenset], ...]:
    """The items of rings 1 and 3: name, middle angle, pairs of letters."""
    return tuple(
        (f"r{ring}:{item.text}", middle(item), frozenset(itertools.pairwise(item.text)))
        for ring in (1, 3)
        for item in wheel.glyphs(ring)
    )


if __name__ == "__main__":
    main()
