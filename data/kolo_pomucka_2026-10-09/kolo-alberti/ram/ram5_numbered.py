"""
What stands in ring 4 of f57v, as drawn, under each place of the row in each quarter (strictly: the middle
of the sign of the row lies inside the ink of the item; loosely: within three degrees), with the four
numbered signs marked; and which glyphs of the words of the column of f66r are such items.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import ramlib
import f57v_virtual_wheel as virtual

NUMBERED = ("169", "170", "171", "172")


def main() -> None:
    wheel = ramlib.new_wheel()
    row = wheel.standing(ramlib.ROW)
    inner = wheel.standing(ramlib.INNER)
    print(f"{'place':<6} {'sign':<5} " + " ".join(f"{'Q' + str(q + 1):<16}" for q in range(4)))
    strict_under, loose_under = {}, {}
    for place in range(17):
        cells = []
        for quarter in range(4):
            sign = row[place + 17 * quarter]
            strict = [item.text for item in inner if item.covers(sign.middle)]
            loose = [item.text for item in inner if not item.covers(sign.middle) and virtual.apart(item.middle, sign.middle) <= ramlib.REACH]
            cells.append(" ".join(strict) + (" (" + " ".join(loose) + ")" if loose else "") or "·")
            strict_under.setdefault(ramlib.plain(sign.text), []).extend((quarter + 1, text) for text in strict)
            loose_under.setdefault(ramlib.plain(sign.text), []).extend((quarter + 1, text) for text in strict + loose)
        print(f"{place + 1:<6} {ramlib.plain(row[place].text):<5} " + " ".join(f"{cell:<16}" for cell in cells))
    print()
    for name, table in (("strictly", strict_under), ("loosely", loose_under)):
        print(f"under the numbered signs, {name}: " + "; ".join(f"{sign}: " + ", ".join(f"{text} (Q{quarter})" for quarter, text in table.get(sign, [])) for sign in NUMBERED))
    singles = {text for sign in NUMBERED for _, text in strict_under.get(sign, []) if len(ramlib.glyphs(text)) == 1 or text == "ar"}
    print("single signs and ar under the numbered signs, strictly:", " ".join(sorted(singles)))
    print()
    print("words of the column of f66r: first glyph (q passed over), last glyph, and whether they are among those")
    for example in ramlib.leaf_examples():
        first, last = ramlib.frame(example.word)
        print(f"  {example.word:<7} first {first:<3} {'yes' if first in singles else 'no':<4} last {last:<3} {'yes' if last in singles else 'no'}")


if __name__ == "__main__":
    main()
