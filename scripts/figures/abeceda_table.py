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

Sample   The samples of the sign cut from the scans, the same as on the printable alphabet
         (alphabet_sheet.samples_of_signs), laid side by side ENLARGED times into ../images/abeceda/<sign>.png.
Left out The bare h and the g of the transliteration (NOT_A_SIGN): on the scans the h is an e every time and the
         g a slightly distorted m (RemoteFox, 12. 10. 2026); the I of the transliteration is the c of the wheel, read e;
         the j is a d, a few times an l; the b is the ending in, the u the ending an; the bare c is an e.
Order    By the count in the book, the most written first; signs of the same count in the order of ORDER.

No null: a table for the eye.

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with potracer --with cairosvg python ../scripts/figures/abeceda_table.py > abeceda_table_run.txt
"""

from __future__ import annotations

import re
from collections import Counter
from collections import defaultdict
from pathlib import Path

from PIL import Image

import f57v_reading as reading
from lines import GLYPHS
from q_marker import read_lines
from figures import f66r_figure as leaf
from figures import alphabet_sheet as sheet
from figures import f57v_turntable as turntable

TOKEN = re.compile(r"@\d+;|c[ktpf]h|ch|sh|i+|.")
ORDER = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "ii", "iii", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "x", "y", "z", "ch", "sh", "cth", "ckh", "cph", "cfh", "169", "170", "171", "172"]
QUARTER = 17
NOT_A_SIGN = ("h", "g", "I", "j", "b", "u", "c")
SAMPLES = Path("../images/abeceda")
ENLARGED = 2
BETWEEN = 6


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
    order = sorted((glyph for glyph in order if glyph in seen), key=lambda glyph: -tokens.get(glyph, 0))
    samples = saved_samples()
    print()
    print("| znak | ukázka | v knize: tokenů | slov s ním | řada (místa 1 až 17) | prstenec 1 | prstenec 3 | prstenec 4 | sloupec f66r |")
    print("|---|---|---|---|---|---|---|---|---|")
    for glyph in order:
        if glyph not in seen or glyph in NOT_A_SIGN:
            continue
        cells = [f"`{glyph}`", f"![{glyph}](images/abeceda/{samples[glyph]})" if glyph in samples else "–", str(tokens.get(glyph, 0)), str(words.get(glyph, 0))]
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


def saved_samples() -> dict[str, str]:
    """
    Writes one picture per sign, its samples side by side on white, and returns the name of the file by sign.
    """
    SAMPLES.mkdir(exist_ok=True)
    names = {}
    for sign, those in sheet.samples_of_signs().items():
        tiles = [Image.fromarray(sheet.trimmed(sample).colour).convert("RGB") for sample in those]
        if not tiles or sign in NOT_A_SIGN:
            continue

        tiles = [tile.resize((tile.width * ENLARGED, tile.height * ENLARGED), Image.LANCZOS) for tile in tiles]
        strip = Image.new("RGB", (sum(tile.width for tile in tiles) + BETWEEN * (len(tiles) - 1), max(tile.height for tile in tiles)), "white")
        across = 0
        for tile in tiles:
            strip.paste(tile, (across, (strip.height - tile.height) // 2))
            across += tile.width + BETWEEN

        names[sign] = f"{sign}.png"
        strip.save(SAMPLES / names[sign])

    return names


if __name__ == "__main__":
    main()
