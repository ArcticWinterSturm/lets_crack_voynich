"""
Opponent's check of candidates K4 and K5, which the seeker himself gives up.

K4  A finger along ring 4, the signs the book does not write skipped: the first, the second (every other)
    and the third written sign after the end of a word, clockwise and against the clock; how many of the 15
    target pairs of the task it gives and how many pairs the text avoids. The same with the items of ring 4
    dealt anew among its places.
K5  Alberti's second method on the wheel as drawn: the item of ring 4 standing K places of the row (a place
    is 360 / 68 degrees) clockwise of the last glyph, K from 1 to 16: pairs the text likes and avoids.

Liked: at least 1.3 times chance in hand 1 or in language B and avoided in neither; avoided: at most 0.7 in
one and liked in neither.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import random
import op_lib
import f57v_reading as reading
import f57v_turntable as turntable
import f57v_virtual_wheel as virtual

RING = "prstenec4"
UNWRITTEN = {"v", "x", "c", "170", "171"}
TARGET = {"y": ("q", "o"), "n": ("o", "ch"), "r": ("o", "a"), "s": ("a", "o"), "o": ("l", "r", "d"), "l": ("o", "ch", "k", "d")}
ENDS = ("y", "n", "r", "s", "o", "l", "d", "m")
STARTS = ("o", "a", "d", "y", "s", "l", "r", "k", "t", "f", "m", "sh")
PLACE = 360 / 68
REACH = 1.85
ORDERS = 200


def taken(tables, last: str, first: str) -> int:
    marks = [op_lib.mark(table.times(last, first)) for table in tables]
    if "+" in marks and "-" not in marks:
        return 1
    if "-" in marks and "+" not in marks:
        return -1
    return 0


def stepped(texts: list[str], step: int, direction: int) -> set[tuple[str, str]]:
    kept = [text for text in texts if text not in UNWRITTEN]
    out = set()
    for at, text in enumerate(kept):
        there = kept[(at + direction * step) % len(kept)]
        out.add((op_lib.glyphs(text)[-1], op_lib.glyphs(there)[0]))
    return out


def scored(pairs: set[tuple[str, str]], avoided: set[tuple[str, str]]) -> tuple[int, int]:
    hits = sum(1 for last, firsts in TARGET.items() for first in firsts if (last, first) in pairs)
    return hits, len(pairs & avoided)


def main() -> None:
    rng = random.Random(45)
    found = op_lib.rows()
    tables = (op_lib.seam_of(found, hands="1"), op_lib.seam_of(found, language="B"))
    avoided = {(last, first) for last in ENDS for first in STARTS if taken(tables, last, first) < 0}
    print(f"pairs the text avoids ({len(avoided)}): " + " ".join(f"{last}>{first}" for last, first in sorted(avoided)))
    wheel = virtual.Wheel(reading.joined(turntable.ring_items()))
    ring = wheel.standing(RING)
    texts = [item.text for item in ring]

    print("\n# K4 a finger along ring 4: targets given (of 15) and avoided pairs given")
    for step in (1, 2, 3):
        cells = []
        for direction, said in ((1, "clockwise"), (-1, "against")):
            hits, wrong = scored(stepped(texts, step, direction), avoided)
            cells.append(f"{said} {hits} of 15, avoided {wrong}")
        moved = []
        for _ in range(ORDERS):
            dealt = list(texts)
            rng.shuffle(dealt)
            moved.append(scored(stepped(dealt, step, 1), avoided)[0])
        moved.sort()
        own = scored(stepped(texts, step, 1), avoided)[0]
        back = scored(stepped(texts, step, -1), avoided)[0]
        print(f"  written sign number {step}: " + "; ".join(cells) + f"; items dealt anew (clockwise): {moved[0]} to {moved[-1]}, middle {moved[len(moved) // 2]}; at least {own}: {sum(1 for one in moved if one >= own)} of {ORDERS}; at least {back}: {sum(1 for one in moved if one >= back)} of {ORDERS}")
    hand = [(last, first) for last, first in stepped(texts, 2, 1) if last == "y"]
    print("  every other, clockwise, after -y: " + " ".join(first for _, first in sorted(hand)))

    print("\n# K5 a fixed piece of K places clockwise of the last glyph on ring 4")
    for piece in range(1, 17):
        liked, wrong, shown = 0, 0, []
        for last in ENDS:
            firsts = set()
            for item in ring:
                if item.text in UNWRITTEN or op_lib.glyphs(item.text)[-1] != last or len(op_lib.glyphs(item.text)) > 3:
                    continue
                there = (item.middle + piece * PLACE) % 360
                for other in ring:
                    if other is not item and other.text not in UNWRITTEN and (other.covers(there) or virtual.apart(other.middle, there) <= REACH):
                        firsts.add(op_lib.glyphs(other.text)[0])
            liked += sum(1 for first in firsts if taken(tables, last, first) > 0)
            wrong += sum(1 for first in firsts if taken(tables, last, first) < 0)
            shown.append(f"{last}>{''.join(sorted(firsts)) or '.'}")
        print(f"  K = {piece:>2}: liked {liked}, avoided {wrong}   " + " ".join(shown))


if __name__ == "__main__":
    main()
