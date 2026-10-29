"""
Exact outputs quoted in the report: tables applied unchanged to the parts they were not built on.

1. The position named by the pairs of ring 3 (best turn), applied to the pairs of ring 1 and to the sign groups
   of the leaf column.
2. The table ring 4 item > row sign at the setting of block rary (107.8 degrees), first copy from the start bar.
3. Three alphabets of seventeen a scribe knew, laid on the row in order, and the numerals the signs look like,
   read on every part.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import signs
import numpy
import pdaiin
import wheel_pairs

ALPHABETS = {
    "17 letters enough for Italian (a b c d e f g i l m n o p r s t u)": "abcdefgilmnoprstu",
    "17 consonants of the Latin abc (b c d f g h k l m n p q r s t x z)": "bcdfghklmnpqrstxz",
    "Donatus: 9 mutes, 7 half-vowels, z (b c d g h k p q t | f l m n r s x | z)": "bcdghkpqtflmnrsxz",
}
LOOKS = {"o": "0", "l": "4", "d": "8", "r": "2", "v": "7", "y": "9", "r?": "2'"}
PARTS = {"ring 3 marks": signs.RING3_GROUPS, "ring 1 marks": signs.RING1_GROUPS, "ring 4 singles": [[sign] for sign in signs.RING4_SINGLES], "leaf column": [group for _, group in signs.COLUMN_GROUPS]}


def main() -> None:
    row = [(cell["sign"].replace("169v", "169"), cell["middle"]) for cell in signs.row_cells()]
    row = [("f" if sign == "p" else sign, middle) for sign, middle in row]
    inner = [(item["text"], item["middle"]) for item in signs.ring4_items() if item["kind"] == "mark" or item["text"] in ("aiin", "ar")]
    order = "first on ring 4 under second on row"
    ring3 = wheel_pairs.pairs_of(signs.RING3_GROUPS)
    held, turn, which = wheel_pairs.best_turn(row, inner, ring3, order)
    print(f"== 1. position named by the pairs of ring 3: turn {turn:.2f}, holds {held} of {len(ring3)}: {which} ==")
    for name, groups in (("ring 1 pairs", signs.RING1_GROUPS), ("leaf column pairs (neighbours inside a block)", [["f" if s == "p" else s for s in group] for _, group in signs.COLUMN_GROUPS])):
        pairs = wheel_pairs.pairs_of(groups)
        usable = [pair for pair in pairs if wheel_pairs.usable_pair(row, inner, pair, order)]
        at_turn = [pair for pair in usable if holds_at(row, inner, pair, turn)]
        print(f"   {name}: usable {len(usable)}: {usable}")
        print(f"      hold at {turn:.2f}: {len(at_turn)}: {at_turn}")

    print()
    print("== 2. ring 4 item > row sign at 107.8 degrees (first copy from the start bar; every copy in brackets) ==")
    cells = signs.row_cells()
    items = signs.ring4_items()
    seen = []
    for item in items:
        if item["text"] in seen:
            continue

        seen.append(item["text"])
        copies = [pdaiin.row_sign((other["middle"] + 107.8) % 360, cells) for other in items if other["text"] == item["text"]]
        print(f"   {item['text']:8s} > {copies[0]:5s} {copies}")

    print()
    print("== 3. alphabets of seventeen laid on the row in order, and the numerals the signs look like ==")
    for name, letters in ALPHABETS.items():
        key = dict(zip(signs.ROW, letters))
        key["p"] = key["f"]
        show(name, key)

    show("numerals by shape (o 0, l 4, d 8, r 2, v 7, y 9, row place 12 a second 2)", LOOKS)


def holds_at(row: list[tuple[str, float]], inner: list[tuple[str, float]], pair: tuple[str, str], turn: float) -> bool:
    for sign, below in inner:
        if sign != pair[0]:
            continue

        for other, above in row:
            if other == pair[1] and abs((below + turn - above + 180) % 360 - 180) <= wheel_pairs.HALF_CELL:
                return True

    return False


def show(name: str, key: dict[str, str]) -> None:
    print(f"   {name}")
    print("      table: " + " ".join(f"{sign}>{key[sign]}" for sign in signs.ROW if sign in key))
    for part, groups in PARTS.items():
        joiner = " " if part == "ring 4 singles" else " | "
        print(f"      {part:15s}: " + joiner.join(" ".join(key.get(sign, "?") for sign in group) for group in groups))


if __name__ == "__main__":
    numpy.seterr(all="ignore")
    main()
