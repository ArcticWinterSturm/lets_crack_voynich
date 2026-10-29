"""
Reading R: along one ray across the rings. A sign of the row is the end of what stands already; the word of ring 1
(above it) or ring 3 (below it) whose FIRST GLYPH stands on the ray of that sign is what comes after such an end.

For every sign of the row that the text has as the last glyph of words (o l d r m y, and k t p as rare ends) in
each of the four copies: the word of ring 1 and of ring 3 whose first glyph lies within TOLERANCE degrees of the
middle of the sign. Judged two ways: (a) the model: the word has the commonest start of the text after that end and
before the first glyph of its rest; (b) first glyph against first glyph: how many times more often than by the
shares of both the first glyph of the word follows that end in the text (lift; OFTEN and more counts as a fit).
Beside it the same count with the rings turned against the row by every whole degree (359 other positions): how
many positions give at least as many fits.

Run: python3 ray_reading.py
"""

from __future__ import annotations

from collections import Counter

import seamlib as s

TOLERANCE = 2.6
OFTEN = 1.5
ENDS = {"o", "l", "d", "r", "m", "y"}


def gap(one: float, other: float) -> float:
    return (one - other + 180) % 360 - 180


def first_glyph_angle(item: dict) -> float:
    width = (item["end"] - item["start"]) % 360
    return (item["start"] + width / (2 * len(s.glyphs(item["text"], merged=False)))) % 360


def main() -> None:
    lines = s.text_lines()
    starts = s.starts_table(lines, "123")
    pairs = Counter()
    for before, word, _, _ in s.seam_pairs(lines, "123"):
        pairs[before[-1], word[0]] += 1
    total = sum(pairs.values())
    ends, firsts = Counter(), Counter()
    for (end, first), times in pairs.items():
        ends[end] += times
        firsts[first] += times

    def lift(end: str, first: str) -> float | None:
        if not ends[end] or not firsts[first]:
            return None
        return pairs[end, first] * total / (ends[end] * firsts[first])

    pack = s.wheel()
    row = [sign for sign in pack["row"] if sign["sign"] in ENDS]

    def count(turn1: float, turn3: float, show: bool):
        fits_a = judged_a = fits_b = judged_b = 0
        rows = []
        for sign in row:
            for ring, turn in (("ring1", turn1), ("ring3", turn3)):
                for item in pack[ring]:
                    if item["kind"] != "word":
                        continue
                    if abs(gap(first_glyph_angle(item) + turn, sign["middle"])) > TOLERANCE:
                        continue
                    word = s.glyphs(item["text"])
                    ok, share, best, pairs_here = s.fits(starts, sign["sign"], word)
                    value = lift(sign["sign"], word[0])
                    if ok is not None:
                        judged_a += 1
                        fits_a += ok
                    if value is not None:
                        judged_b += 1
                        fits_b += value >= OFTEN
                    rows.append((sign, ring, item, ok, share, best, pairs_here, value))
        if show:
            for sign, ring, item, ok, share, best, pairs_here, value in rows:
                start, first = s.shape(s.glyphs(item["text"]))
                mark_a = "ANO" if ok else "-- " if ok is None else "ne "
                mark_b = "-- " if value is None else "ANO" if value >= OFTEN else "ne "
                print(f"   row {sign['sign']:2} q{sign['quarter'] + 1} {sign['middle']:6.1f}°  {ring} {item['text']:9} first glyph at {first_glyph_angle(item):6.1f}°  start {start:3} before {first:3}: model {mark_a} {share:4.0%} (text gives {best}, {pairs_here} pairs) | first glyph {s.glyphs(item['text'])[0]:2} after -{sign['sign']}: {mark_b} {value if value is not None else 0:.2f}x")
        return fits_a, judged_a, fits_b, judged_b

    print("as drawn")
    real = count(0, 0, True)
    print(f"model fits {real[0]} of {real[1]}; first-glyph seam (lift >= {OFTEN}) fits {real[2]} of {real[3]}")

    better_a = better_b = positions = 0
    spread_a, spread_b = Counter(), Counter()
    for turn in range(1, 360):
        got = count(turn, turn, False)
        positions += 1
        spread_a[got[0]] += 1
        spread_b[got[2]] += 1
        better_a += got[0] >= real[0]
        better_b += got[2] >= real[2]
    print(f"both rings turned together against the row by 1 to 359 degrees: model fits at least {real[0]} in {better_a} of {positions} positions; first-glyph seam at least {real[2]} in {better_b} of {positions}")
    print("   spread of the model count:", sorted(spread_a.items()))
    print("   spread of the first-glyph count:", sorted(spread_b.items()))


if __name__ == "__main__":
    main()
