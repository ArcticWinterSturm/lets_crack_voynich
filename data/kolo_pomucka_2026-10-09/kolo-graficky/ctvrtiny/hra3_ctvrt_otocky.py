"""
Play 3: quarter turns of one text ring against another. For every turn of ring 3 (half a degree at a time)
the marks of ring 1 that stand right over the same letter of a word of ring 3 are counted; the same for the
other pairs of rings. The turns that put the beak of ring 3 under a y of the row are printed apart.
Nothing is measured against the book.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import kvlib
from hra1_soucastky import glyphs

STEP = 0.5
NEAR = 1.0


def letters(made, name: str, marks: bool) -> list[tuple[str, float, str]]:
    """
    Glyphs of a ring with the angle of their middle: of the marks (items of one glyph, or the pairs read as marks)
    or of the words; the item they belong to is kept.
    """
    out = []
    for item in made.standing(name):
        text = item.text
        found = glyphs(text)
        if text.rstrip("?").isdigit() or not found:
            continue
        is_mark = len(found) == 1 or text in ("vs", "ar", "yf", "vo")
        if is_mark != marks:
            continue
        span = (item.end - item.start) % 360
        for at, glyph in enumerate(found):
            out.append((glyph, (item.start + span * (at + 0.5) / len(found)) % 360, text))
    return out


def apart(one: float, other: float) -> float:
    return abs((one - other + 180) % 360 - 180)


def hits(upper: list, lower: list, turn: float) -> list[tuple[str, str, str]]:
    found = []
    for glyph, angle, text in upper:
        for other, where, word in lower:
            if glyph == other and apart(angle, where + turn) <= NEAR:
                found.append((glyph, text, word))
    return found


def scan(label: str, upper: list, lower: list, named: dict[str, float]) -> None:
    counts = []
    turn = -180.0
    while turn < 180:
        counts.append((len(hits(upper, lower, turn)), turn))
        turn += STEP
    best = sorted(counts, reverse=True)[:8]
    print(f"== {label}: marks {len(upper)} glyphs, words {len(lower)} glyphs")
    print("   best turns: " + ", ".join(f"{turn:+.1f} ({count})" for count, turn in best))
    drawn = len(hits(upper, lower, 0.0))
    print(f"   as drawn: {drawn}; turns with at least as many as drawn: {sum(1 for count, _ in counts if count >= drawn)} of {len(counts)}")
    for name, turn in named.items():
        found = hits(upper, lower, turn)
        more = sum(1 for count, _ in counts if count >= len(found))
        print(f"   {name} ({turn:+.1f}): {len(found)}  {['%s: %s over %s' % f for f in found]}  (turns with as many: {more} of {len(counts)})")


def main() -> None:
    made = kvlib.wheel()
    row = kvlib.row(made)
    beak = [item for item in made.standing("prstenec3") if item.text == "v"][0].middle
    named = {"as drawn": 0.0}
    for place in row:
        if place.sign == "y":
            named[f"beak of ring 3 under y of Q{place.quarter}"] = (place.middle - beak + 180) % 360 - 180
    marks1, words1 = letters(made, "prstenec1", True), letters(made, "prstenec1", False)
    marks3, words3 = letters(made, "prstenec3", True), letters(made, "prstenec3", False)
    marks4, words4 = letters(made, "prstenec4", True), letters(made, "prstenec4", False)
    scan("marks of ring 1 over letters of words of ring 3 (ring 3 turned)", marks1, words3, named)
    scan("marks of ring 3 under letters of words of ring 1 (ring 3 turned)", [(g, a, t) for g, a, t in words1], [(g, a, t) for g, a, t in marks3], named)
    scan("signs of ring 4 under letters of words of ring 3 (ring 3 turned)", marks4, words3, named)
    scan("marks of ring 1 over marks of ring 3 (ring 3 turned)", marks1, marks3, named)


if __name__ == "__main__":
    main()
