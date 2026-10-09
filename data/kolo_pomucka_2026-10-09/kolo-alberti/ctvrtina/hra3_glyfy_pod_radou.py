"""
Play, nothing measured: does a ring of f57v click into place when the glyphs inside its words are looked at?

Every item of rings 1, 3 and 4 is cut into its glyphs, each given an equal share of the ink of the item (a
gallows and a bench 1.5 shares, a run of i half a share for every stroke). A glyph "stands under its own
sign" when its middle falls inside the ink of a sign of the row that is the same glyph (p and f count as
one, the doubted r as r). The ring is turned the whole way round by half a degree and the turns with the
most such glyphs are printed, with the glyphs. The wheel as drawn is turn 0.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import kolo
from lines import GLYPHS

WIDE = {"k": 1.5, "t": 1.5, "p": 1.5, "f": 1.5, "ch": 1.5, "sh": 1.5, "ckh": 2.5, "cth": 2.5, "cph": 2.5, "cfh": 2.5, "m": 1.3}
SAME = {"p": "f"}
STEP = 0.5
SHOWN = 6
SLACK = 0.6


def shares(text: str) -> list[tuple[str, float]]:
    out = []
    for glyph in GLYPHS.findall(text):
        out.append((glyph, 0.5 * len(glyph) if set(glyph) == {"i"} else WIDE.get(glyph, 1.0)))
    return out


def glyph_places(wheel, ring: str) -> list[tuple[str, str, float]]:
    """
    Every glyph of every item of a ring: the item, the glyph, the angle of its middle.
    """
    out = []
    for item in wheel.standing(ring):
        text = item.text
        if text.rstrip("v").isdigit():
            out.append((text, text.rstrip("v"), item.middle))
            continue

        found = shares(text)
        whole = sum(share for _, share in found) or 1.0
        span = (item.end - item.start) % 360
        at = item.start
        for glyph, share in found:
            width = span * share / whole
            out.append((text, glyph, (at + width / 2) % 360))
            at += width
    return out


def main() -> None:
    wheel = kolo.build()
    row = [(SAME.get(item.text.rstrip("v"), item.text.rstrip("v")), item.start, item.end) for item in wheel.standing(kolo.ROW)]
    for ring in (kolo.OUTER, kolo.THIRD, kolo.INNER):
        glyphs = glyph_places(wheel, ring)
        in_row = [found for found in glyphs if SAME.get(found[1], found[1]) in {sign for sign, _, _ in row}]
        print(f"## {ring}: {len(glyphs)} glyphs, {len(in_row)} of them are signs of the row")
        tried = []
        for count in range(int(360 / STEP)):
            by = count * STEP
            hits = []
            for text, glyph, angle in in_row:
                now = (angle + by) % 360
                for sign, start, end in row:
                    if sign == SAME.get(glyph, glyph) and (now - start + SLACK) % 360 <= (end - start) % 360 + 2 * SLACK:
                        hits.append(f"{glyph}({text})")
                        break
            tried.append((len(hits), by, hits))
        drawn = tried[0]
        print(f"  as drawn: {drawn[0]}  {' '.join(drawn[2])}")
        shown: list[float] = []
        for hits, by, which in sorted(tried, key=lambda found: (-found[0], found[1])):
            if all(min(abs(by - other), 360 - abs(by - other)) > 3 for other in shown):
                shown.append(by)
                print(f"  turned by {by:>5.1f}: {hits}  {' '.join(which)}")
            if len(shown) == SHOWN:
                break
        middle = sorted(hits for hits, _, _ in tried)[len(tried) // 2]
        print(f"  the middle turn of all {len(tried)} has {middle}\n")


if __name__ == "__main__":
    main()
