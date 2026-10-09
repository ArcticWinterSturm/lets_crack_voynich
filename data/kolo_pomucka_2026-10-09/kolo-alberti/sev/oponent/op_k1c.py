"""
Opponent's third look at K1: the third leaf with single signs written before lines, f76r (hand 2, language
B; nine signs, the transliteration sets each right before its line). The same count as on f66r: the pair
(sign, first glyph of the line) and how the seam of the text takes it; the signs dealt anew among the nine
lines beside. And what the sign s does on all three leaves: the strongest seam of the text is s -> a.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import op_k1
import op_lib
from collections import Counter

ORDERS = 400


def column(found: list[op_lib.Row], page: str) -> list[tuple[str, str]]:
    """
    Every single sign the transliteration sets before a line of a paragraph, with the first word of the line.
    """
    out = []
    ordered = [row for row in found if row.page == page]
    for one, other in zip(ordered, ordered[1:]):
        if one.kind == "L" and other.kind == "P" and len(one.words) == 1 and other.number == one.number + 1:
            out.append((one.words[0], other.words[0]))
    return out


def main() -> None:
    rng = random.Random(76)
    found = op_lib.rows()
    for said, chosen in (("language B", {"language": "B"}), ("hand 2", {"hands": "2"})):
        table = op_lib.seam_of(found, **chosen)
        pairs = column(found, "f76r")
        print(f"# f76r, seam of {said}: {len(pairs)} signs before lines")
        signs = [sign for sign, _ in pairs]
        firsts = [op_lib.glyphs(word)[0] for _, word in pairs]
        for sign, word in pairs:
            key = op_k1.key_of(sign)
            times = table.times(key, op_lib.glyphs(word)[0]) if key else None
            print(f"  {sign:<3} {word:<12} {key or '-'} > {op_lib.glyphs(word)[0]:<3} {'' if times is None else f'{times:4.1f}x':<6} {op_lib.mark(times) if key else '?'}")
        own = op_k1.judged(table, signs, firsts)
        moved = []
        for _ in range(ORDERS):
            dealt = list(signs)
            rng.shuffle(dealt)
            moved.append(op_k1.judged(table, dealt, firsts)["+"])
        moved.sort()
        print(f"  liked {own['+']}, avoided {own['-']}, chance {own['=']}, not said {own['?']}; signs dealt anew: {moved[0]} to {moved[-1]}, middle {moved[len(moved) // 2]}; at least {own['+']}: {sum(1 for one in moved if one >= own['+'])} of {ORDERS}")

    print("\n# the sign s before a line on the three leaves (the text: after -s the next word opens with a in 43 %)")
    table = op_lib.seam_of(found, language="B")
    print(f"  after -s the next word opens with: " + " ".join(f"{first} {table.share('s', first):.0f} %" for first in ("a", "o", "ch", "sh", "q", "y", "s")))
    leaf = op_lib.lines_of(found, pages=("f66r",))
    signs = op_k1.laid(op_k1.ALONE)
    print("  f66r: " + ", ".join(f"s | {row.words[0]}" for sign, row in zip(signs, leaf) if sign == "s"))
    print("  f76r: " + ", ".join(f"s | {word}" for sign, word in column(found, "f76r") if sign == "s"))
    print("  f49v: " + ", ".join(f"s | {word}" for sign, word in column(found, "f49v") if sign == "s"))
    starts = Counter(op_lib.glyphs(row.words[0])[0] for row in op_lib.lines_of(found, language="B") if row.words and "?" not in row.words[0])
    print(f"  lines of language B opening with a: {starts['a']} of {sum(starts.values())}")


if __name__ == "__main__":
    main()
