"""
One row per sign of the EVA alphabet for the page remotefox_abeceda.md (RemoteFox, 11. 10. 2026): how often the
book writes the sign, where it stands on the wheel of f57v and whether it stands in the column of signs on f66r.

Book     Every word of the transliteration (data/ZL3b-n.txt, all loci, words with ? left out), cut into glyphs by
         lines.GLYPHS (benches and gallows-in-bench as one glyph, a run of i as one glyph); numbered signs
         (@169; …) are one glyph each, named by their number; the column's sign 195 is counted as 172 (RemoteFox). The count is glyph tokens, and beside it the number of words that hold the
         glyph.
Wheel    f57v_reading.joined(turntable.ring_items()): for every ring the items in which the glyph stands, split
         into items that are the sign alone (a mark) and items that are longer (the sign inside a word). The row
         (ring 2) gives the places 1 to 17 (the first quarter; the four quarters are read the same).
Column   f66r_figure.read_rows()["znak"]: how many rows of the column of signs are the sign.

No null: a table for the eye.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/abeceda_table.py > abeceda_table_run.txt
"""

from __future__ import annotations

import re
from collections import Counter
from collections import defaultdict
from pathlib import Path

import f57v_reading as reading
import f57v_turntable as turntable
import f66r_figure as leaf
from lines import GLYPHS
from q_marker import read_lines

TOKEN = re.compile(r"@\d+;|c[ktpf]h|ch|sh|i+|.")
ORDER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "ii", "iii", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "x", "y", "z", "ch", "sh", "cth", "ckh", "cph", "cfh", "169", "170", "171", "172"]
QUARTER = 17


def glyphs_of(word: str) -> list[str]:
    return [glyph.strip("@;") for glyph in TOKEN.findall(word)]


def main() -> None:
    tokens: Counter = Counter()
    words: Counter = Counter()
    for line in read_lines(Path("ZL3b-n.txt")):
        for word in line.words:
            if "?" in word:
                continue
            found = glyphs_of(word)
            tokens.update(found)
            words.update(set(found))
    items = reading.joined(turntable.ring_items())
    print("rings: " + ", ".join(f"{name} {len(ring)}" for name, ring in items.items()))
    alone: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    inside: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    row_places: dict[str, list[int]] = defaultdict(list)
    for name, ring in items.items():
        for place, item in enumerate(ring):
            text = item[0].rstrip("?")
            parts = glyphs_of(text.replace("169v", "@169;v"))
            if name == "prstenec2":
                if place < QUARTER:
                    for glyph in parts:
                        row_places[glyph].append(place + 1)
                continue
            for glyph in set(parts):
                (alone if len(parts) == 1 else inside)[glyph][name].append(text)
    column = Counter(row.text.strip("@;") for row in leaf.read_rows()["znak"])
    column["172"] += column.pop("195", 0)

    seen = set(tokens) | set(row_places) | set(alone) | set(inside) | set(column)
    order = ORDER + sorted(g for g in seen if g not in ORDER)
    print()
    print("| znak | v knize: tokenů | slov s ním | řada (místa 1 až 17) | prstenec 1 | prstenec 3 | prstenec 4 | sloupec f66r |")
    print("|---|---|---|---|---|---|---|---|")
    for glyph in order:
        if glyph not in seen:
            continue
        cells = [f"`{glyph}`", str(tokens.get(glyph, 0)), str(words.get(glyph, 0))]
        cells.append(", ".join(str(p) for p in row_places.get(glyph, [])) or "–")
        for name in ("prstenec1", "prstenec3", "prstenec4"):
            marks = alone[glyph].get(name, [])
            words_with = inside[glyph].get(name, [])
            cell = []
            if marks:
                cell.append(f"značka {len(marks)}×")
            if words_with:
                cell.append("v " + ", ".join(f"`{w}`" for w in words_with[:6]) + (f" a {len(words_with) - 6} dalších" if len(words_with) > 6 else ""))
            cells.append("; ".join(cell) or "–")
        count = column.get(glyph, 0)
        cells.append(f"{count}×" if count else "–")
        print("| " + " | ".join(cells) + " |")
    print()
    print(f"tokens in book: {sum(tokens.values())}, words: {sum(words.values())} glyph-word pairs")


if __name__ == "__main__":
    main()
