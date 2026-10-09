"""
Frame and fill, step 2, turned round: the fill taken off the twenty most frequent words of form B and off the
first three lines of f66r; what is left are the glyphs that stand on ring 4 of f57v (the disc).

Fill (not on ring 4 as a single sign): q, ch, sh, runs of e, and a, i, n outside the items aiin, ar, dar.
Kept as one piece: aiin (ain and aiiin read as aiin), ar, dar. A benched gallows (ckh) is kept as its gallows.
Second cut, narrower: d before a final y after e is fill too (the leaf writes oteedy where the wheel has otey).

Then the pieces left are taken through the disc: ring 4 set by the sign of the line (the sign of ring 4
turned under the first place of the row, the o at the drawn start; a guess), each piece found on ring 4 at
its first place clockwise from the index, and the sign of the row over it read.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
import ramlib
import word_parts
import f57v_virtual_wheel as virtual
from pathlib import Path
from q_marker import read_lines
from collections import Counter

PIECES = re.compile(r"dar(?!\w)|aii?i?n|ar(?!\w)|c[ktpf]h|ch|sh|i+|.")
FILL = {"q", "ch", "sh", "e", "a", "i", "ii", "iii", "n"}
BENCHED = {"ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}
SIGNS = ["y", "o", "s"]


def main() -> None:
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.locus_type.startswith("P")]
    counts = Counter(word for line in lines if line.language == "B" for word in line.words if "?" not in word)
    print("== the twenty most frequent words of form B: frame and fill ==")
    print(f"{'word':<10} {'times':>5}  {'start+core+ending':<18} {'left on the disc':<14} {'narrow':<10} fill")
    for word, times in counts.most_common(20):
        print(f"{word:<10} {times:>5}  {'+'.join(word_parts.parts(tuple(ramlib.glyphs(word)))):<18} {' '.join(kept(word)):<14} {' '.join(kept(word, True)):<10} {taken(word)}")
    print()
    left = Counter(" ".join(kept(word, True)) for word, _ in counts.most_common(20))
    print("what the twenty carry after the narrow cut:", ", ".join(f"[{pieces}] x{times}" for pieces, times in left.most_common()))
    print()

    wheel = ramlib.new_wheel()
    leaf = [line for line in lines if line.page == "f66r"][:3]
    print("== the first three lines of f66r ==")
    for sign, line in zip(SIGNS, leaf):
        print(f"line sign {sign}")
        print("  text  : " + " ".join(line.words))
        print("  left  : " + " | ".join(" ".join(kept(word)) or "-" for word in line.words))
        print("  narrow: " + " | ".join(" ".join(kept(word, True)) or "-" for word in line.words))
        print("  frame : " + " | ".join(edges(word) for word in line.words))
        print("  fill  : " + " | ".join(taken(word) for word in line.words))
        for name, index in (("drawn", None), ("sign under the first o of the row", sign)):
            turned = wheel.copy()
            if index:
                set_on(turned, index)
            print(f"  row over the pieces ({name}): " + " | ".join(" ".join(over(turned, piece) for piece in kept(word, True)) or "-" for word in line.words))
        print()

    print("== T3: the start of ring 3 and the start of the leaf, frame and fill ==")
    for ring, sheet in (("daiin", "pdaiin"), ("otey", "oteedy"), ("ofchey", "opchedy"), ("shes", "chap"), ("okeeod", "shddy"), ("lkeeol", "cholpchd"), ("dkedar", "okedals")):
        print(f"  {ring:<8} frame {edges(ring):<8} fill {taken(ring):<8} | {sheet:<9} frame {edges(sheet):<8} fill {taken(sheet)}")


def pieces(word: str) -> list[str]:
    return PIECES.findall(word.replace(",", ""))


def kept(word: str, narrow: bool = False) -> list[str]:
    found = [BENCHED.get(piece, piece) for piece in pieces(word) if piece not in FILL]
    found = ["aiin" if re.fullmatch(r"aii?i?n", piece) else piece for piece in found]
    if narrow and len(found) > 1 and found[-2:] == ["d", "y"] and re.search(r"e+dy$", word):
        found = found[:-2] + ["y"]
    return found


def taken(word: str) -> str:
    return "".join(piece if piece in FILL else "·" for piece in pieces(word))


def edges(word: str) -> str:
    start, _, ending = word_parts.parts(tuple(ramlib.glyphs(word.replace(",", ""))))
    return f"{start}…{ending}"


def set_on(wheel: virtual.Wheel, sign: str) -> None:
    """
    Turns ring 4 so that its first item read as the sign stands under the first place of the row.
    """
    inner = wheel.standing(ramlib.INNER)
    place = next(place for place, item in enumerate(inner) if item.text == sign)
    wheel.align((ramlib.INNER, place), (ramlib.ROW, 0))


def over(wheel: virtual.Wheel, piece: str) -> str:
    row = wheel.standing(ramlib.ROW)
    index = row[0].middle
    places = [item for item in wheel.standing(ramlib.INNER) if item.text == piece]
    if not places:
        return f"({piece})"

    chosen = min(places, key=lambda item: (item.middle - index) % 360)
    above = min(row, key=lambda sign: virtual.apart(sign.middle, chosen.middle))
    return ramlib.plain(above.text) if virtual.apart(above.middle, chosen.middle) <= ramlib.REACH or chosen.covers(above.middle) else "_"


if __name__ == "__main__":
    main()
