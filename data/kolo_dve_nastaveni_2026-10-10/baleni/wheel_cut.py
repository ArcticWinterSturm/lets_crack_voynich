"""
How is the wheel of f57v cut so that its quarters are equal, and what does the leaf write of its signs?

1. Every band cut into four quarters by count (its items plus the start bar as one cell) and the
   width of those quarters in degrees of the drawing, beside the quarters of the row; how many items
   fall into another quarter by count than by the angle of the row's quarters.
2. The bucket model used by the decoders G1 to G4 (ring4 36 cells, the row 68, one cell of ring4 =
   17/9 cells of the row) against the drawing: degrees per item.
3. Which signs of the row and of ring4 the text of f66r writes, glyph by glyph, in the project's
   reading of all 32 lines.
4. Which shifts between two lines the gallows could carry at all.

Run from anywhere: python3 wheel_cut.py > wheel_cut_run.txt
"""

from __future__ import annotations

import re
import json
from pathlib import Path
from collections import Counter

HERE = Path(__file__).parent
PACK = json.loads((HERE.parent / "pack.json").read_text())
GLYPH = re.compile(r"169v|170|171|172|195|r\?|c[ktpf]h|ch|sh|i+|.")
GALLOWS = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}


def main() -> None:
    quarters_by_count()
    bucket_model_against_drawing()
    signs_written()
    shifts_of_gallows()


def quarters_by_count() -> None:
    starts = PACK["row_quarter_starts"]
    print("1. quarters")
    print(f"   row: 68 signs = 4 x 17, no start bar; quarters start at {starts} degrees and are {widths(starts)} degrees wide")
    for name in ("ring1", "ring3", "ring4"):
        ring = PACK[name]
        per_quarter = (len(ring) + 1) // 4
        first_items = [ring[quarter * per_quarter] for quarter in range(4)]
        angles = [item["start"] for item in first_items]
        moved = sum(item["quarter_by_count"] != item["quarter_by_row_angle"] for item in ring)
        by_angle = Counter(item["quarter_by_row_angle"] for item in ring)
        print(f"   {name}: {len(ring)} items + start bar = {len(ring) + 1} cells = 4 x {per_quarter}; the bar is the last cell of the last quarter")
        print(f"      quarters by count begin with {[item['text'] for item in first_items]} at {angles} degrees and are {widths(angles)} degrees wide")
        print(f"      by the angle of the row's quarters the items fall {[by_angle[quarter] for quarter in range(4)]}; {moved} of {len(ring)} items lie in another quarter by count than by angle")


def widths(starts: list[float]) -> list[float]:
    return [round((starts[(at + 1) % 4] - starts[at]) % 360, 1) for at in range(4)]


def bucket_model_against_drawing() -> None:
    ring4 = PACK["ring4"]
    signs = ring4[:27]
    span = (signs[-1]["end"] - signs[0]["start"]) % 360
    words = ring4[27:32]
    words_span = (words[-1]["end"] - words[0]["start"]) % 360
    row_cell = 360 / 68
    print("\n2. the bucket model against the drawing")
    print(f"   row: {row_cell:.2f} degrees per sign on average; quarter 1 has {widths(PACK['row_quarter_starts'])[0] / 17:.2f}, quarter 3 {widths(PACK['row_quarter_starts'])[2] / 17:.2f}")
    print(f"   ring4: its first 27 items (single signs, aiin, ar) take {span:.1f} degrees = {span / 27:.2f} per item = {span / 27 / row_cell:.2f} signs of the row per item")
    print(f"   ring4: its five long words take {words_span:.1f} degrees = {words_span / 5:.1f} per word = {words_span / 5 / row_cell:.1f} signs of the row per word")
    print(f"   bucket model: 360/36 = 10 degrees per cell of ring4 = {17 / 9:.2f} signs of the row per cell, for signs and words alike")


def signs_written() -> None:
    written = Counter()
    for block in PACK["leaf_project"]:
        for line in block["lines"]:
            for word in line["words"]:
                written.update(GALLOWS.get(glyph, glyph) for glyph in GLYPH.findall(word))

    written["f"] += written.pop("p", 0)
    total = sum(written.values())
    row = [item["sign"] for item in PACK["row"][:17]]
    ring4 = list(dict.fromkeys(item["text"] for item in PACK["ring4"] if len(GLYPH.findall(item["text"])) == 1))
    print(f"\n3. signs written on f66r (project reading, 32 lines, {total} glyphs; p counted with f, a gallows in a bench as the gallows)")
    for name, signs in (("row", row), ("ring4 single signs", ring4)):
        counts = {sign: written.get(sign, 0) for sign in signs}
        print(f"   {name}: {counts}")
        print(f"      never written: {sum(count == 0 for count in counts.values())} of {len(signs)}; written fewer than 5 times: {sum(count < 5 for count in counts.values())}; share of all glyphs that are signs of it: {sum(counts.values()) / total:.3f}")

    print(f"   commonest glyphs that stand on neither: {[(glyph, count) for glyph, count in written.most_common() if glyph not in row and glyph not in ring4][:8]}")


def shifts_of_gallows() -> None:
    row = [item["sign"] for item in PACK["row"][:17]]
    ring4 = [item["text"] for item in PACK["ring4"]]
    print("\n4. the gallows as the carrier: k, t and f (p) are the only values")
    alphabets = {
        "row (17)": ({sign: row.index(sign) for sign in ("k", "t", "f")}, {sign: row.index(sign) for sign in ("y", "o", "d")}, 17),
        "ring4 places (36)": ({sign: ring4.index(sign) for sign in ("k", "t", "f")}, {sign: ring4.index(sign) for sign in ("y", "o", "d")}, 36),
        "ring4 cell in quarter (9)": ({sign: ring4.index(sign) % 9 for sign in ("k", "t", "f")}, {sign: ring4.index(sign) % 9 for sign in ("y", "o", "d")}, 9),
    }
    for name, (gallows, signs, modulus) in alphabets.items():
        possible = sorted({(one - two) % modulus for one in gallows.values() for two in gallows.values()})
        needed = {f"{one}-{two}": (signs[one] - signs[two]) % modulus for one, two in (("y", "o"), ("y", "d"), ("d", "o"))}
        print(f"   {name}: positions {gallows}; shifts two gallows can differ by: {possible}; shifts the signs of rary and qor ask for: {needed}")


if __name__ == "__main__":
    main()
