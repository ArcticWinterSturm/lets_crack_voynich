"""
Do the marks with y of rings 1 and 3 and the one word with y before a tall sign stand in one quarter of the row?

Groups: runs of marks of rings 1 and 3 (the project's reading). For every group the quarter of the row in which
its middle stands. Counted: the largest number of groups containing the glyph that fall into one quarter, for y and
for every other glyph that stands in at least two groups; and the same after the groups are dealt anew over the
places of groups inside their ring (DEALS times). With the word yty: whether it stands in that same quarter, words
dealt anew over the word places of ring 1.

Run: python3 y_quarter.py
"""

from __future__ import annotations

import random
from collections import Counter

import seamlib as s

DEALS = 20000
SEED = 20261010


def main() -> None:
    pack = s.wheel()
    cuts = pack["row_quarter_starts"]

    def quarter(angle: float) -> int:
        offset = (angle - cuts[0]) % 360
        bounds = [(cut - cuts[0]) % 360 for cut in cuts] + [360]
        return next(number for number in range(4) if bounds[number] <= offset < bounds[number + 1]) + 1

    groups: dict[str, list[tuple[list[str], int]]] = {}
    for name in ("ring1", "ring3"):
        run: list[dict] = []
        found = []
        for item in pack[name] + [{"kind": "word"}]:
            if item["kind"] == "mark":
                run.append(item)
                continue
            if run:
                start, end = run[0]["start"], run[-1]["end"]
                middle = (start + ((end - start) % 360) / 2) % 360
                glyphs = [glyph for mark in run for glyph in s.glyphs(mark["text"].replace("?", ""), merged=False)]
                found.append((glyphs, quarter(middle)))
                run = []
        groups[name] = found
        print(name, [(" ".join(glyphs), f"Q{q}") for glyphs, q in found])

    def most(found: dict[str, list[tuple[list[str], int]]], glyph: str) -> tuple[int, int, int]:
        quarters = Counter(q for ring in found.values() for glyphs, q in ring if glyph in glyphs)
        best = max(quarters.values()) if quarters else 0
        return best, sum(quarters.values()), max(quarters, key=quarters.get) if quarters else 0

    rng = random.Random(SEED)
    counts = Counter(glyph for ring in groups.values() for glyphs, _ in ring for glyph in set(glyphs))
    for glyph, times in counts.most_common():
        if times < 2:
            continue
        real = most(groups, glyph)
        hits = 0
        for _ in range(DEALS):
            dealt = {}
            for name, ring in groups.items():
                texts = [glyphs for glyphs, _ in ring]
                rng.shuffle(texts)
                dealt[name] = [(glyphs, q) for glyphs, (_, q) in zip(texts, ring)]
            hits += most(dealt, glyph)[0] >= real[0]
        print(f"   groups with {glyph:3}: {real[1]}, most in one quarter {real[0]} (Q{real[2]}); groups dealt anew: at least {real[0]} in one quarter in {hits} of {DEALS}")

    words = [item for item in pack["ring1"] if item["kind"] == "word" and len(s.glyphs(item["text"])) > 1]
    slots = [quarter((item["start"] + ((item["end"] - item["start"]) % 360) / (2 * len(s.glyphs(item["text"])))) % 360) for item in words]
    print(f"\nyty stands in Q{slots[[item['text'] for item in words].index('yty')]}; word places of ring 1 by quarter: {sorted(Counter(slots).items())}")


if __name__ == "__main__":
    main()
