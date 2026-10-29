"""
Question: do the sign before a line of f66r and the first glyph of that line stand together in a mark group of
the wheel (the group read as 'after this sign write that glyph')?

NOT a blind held-out test: the pattern was seen by eye on all lines of the leaf before it was measured
(s + y at f66r.52, o + d at f66r.56 and f66r.78, y + p at f66r.50 and f66r.63). The split into design and
held-out lines is printed, but only the null shares on the whole leaf with the correction for the twelve
variants mean anything, and they are an observation for someone else to test, not a result.

Variants (12): groups of ring1, ring3 or both; the two glyphs neighbours in the group or anywhere in one group;
plain glyphs or p read as f and t as k. Order inside the pair is free.
Measure: number of lines whose (sign, first glyph) is such a pair. High if the claim is true.
Nulls: (b) the signs of the whole leaf dealt anew among the lines; (c) the marks of ring1 and ring3 dealt anew
among their mark places. (a) does not apply.

Run: python3 line_start.py
"""

from __future__ import annotations

import random
import common as c

DRAWS = 5000
SEED = 9963
FREE = {"p": "f", "t": "k"}


def variants() -> list[tuple]:
    return [("B3", rings, near, free) for rings in ((1,), (3,), (1, 3)) for near in ("neighbours", "group") for free in ("plain", "free")]


def pairs_of(wheel: c.Wheel, rings: tuple, near: str) -> set[frozenset]:
    found = set()
    for ring in rings:
        for group in wheel.groups(ring):
            signs = group["glyphs"]
            if near == "neighbours":
                found |= {frozenset((signs[at], signs[at + 1])) for at in range(len(signs) - 1)}
            else:
                found |= {frozenset((one, other)) for one in signs for other in signs if one != other}
    return {pair for pair in found if len(pair) == 2}


def hit(variant: tuple, pairs: set[frozenset], sign: str, word: tuple) -> bool:
    first, sign = word[0], c.canon(sign)
    if variant[3] == "free":
        first, sign = FREE.get(first, first), FREE.get(sign, sign)
    return frozenset((sign, first)) in pairs


def lines_of(blocks: list[dict]) -> list[tuple[str, str, tuple]]:
    return [(line["locus"], line["sign"], line["cols"][0]) for block in blocks for line in block["lines"] if line["cols"]]


def count(variant: tuple, wheel: c.Wheel, blocks: list[dict], loci: set[str] | None = None) -> int:
    pairs = pairs_of(wheel, variant[1], variant[2])
    return sum(hit(variant, pairs, sign, word) for locus, sign, word in lines_of(blocks) if loci is None or locus in loci)


def dealt_marks(rng: random.Random) -> c.Wheel:
    rings = dict(c.RINGS)
    for ring in (1, 3):
        marks = [item["text"] for item in c.RINGS[ring] if item["kind"] == "mark"]
        rng.shuffle(marks)
        left = iter(marks)
        rings[ring] = [{**item, "text": next(left)} if item["kind"] == "mark" else item for item in c.RINGS[ring]]
    return c.Wheel(rings, c.ROW)


def main() -> None:
    everything = c.leaf()
    wheel = c.Wheel()
    tested = variants()
    design = {line["locus"] for block in everything if block["word"] in c.DESIGN for line in block["lines"]}
    every = {locus for locus, _, _ in lines_of(everything)}
    for title, loci in (("WHOLE LEAF", every), ("design lines (rary, qor)", design), ("other lines (seen by eye before the test)", every - design)):
        rng = random.Random(SEED)
        result: dict = {"real": {variant: count(variant, wheel, everything, loci) for variant in tested}, "units": {variant: len(loci) for variant in tested}, "signs": {variant: [] for variant in tested}, "rings": {variant: [] for variant in tested}}
        for _ in range(DRAWS):
            dealt = c.dealt_signs(everything, rng)
            other = dealt_marks(rng)
            for variant in tested:
                result["signs"][variant].append(count(variant, wheel, dealt, loci))
                result["rings"][variant].append(count(variant, other, everything, loci))
        c.report(result, tested, f"{title}: {len(loci)} lines, {DRAWS} draws")
    for variant in (("B3", (1, 3), "neighbours", "free"), ("B3", (3,), "neighbours", "free")):
        pairs = pairs_of(wheel, variant[1], variant[2])
        print(c.name_of(variant), "pairs:", sorted(" ".join(sorted(pair)) for pair in pairs))
        print("  lines that hit:", [(locus, sign, "".join(word)) for locus, sign, word in lines_of(everything) if hit(variant, pairs, sign, word)])
    print("first glyph of the line equal to its sign:", [(locus, sign, "".join(word)) for locus, sign, word in lines_of(everything) if word[0] == c.canon(sign)])
    print("all lines:", [(locus.split(".")[1], sign, word[0]) for locus, sign, word in lines_of(everything)])


if __name__ == "__main__":
    main()
