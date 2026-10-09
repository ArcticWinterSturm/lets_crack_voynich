"""
Play 5, nothing measured against chance: can a word of the left column of f66r be spelled from items that
stand next to each other on ring 4 of f57v, and are the signs beside the word the rest of that spot?

A word is cut into the pieces ring 4 carries (aiin, dar, ar whole, else single glyphs); a, e, q and i, n
outside aiin are not on the ring as single signs and are left out (the vowel before l and r and the q
before o would be put in by rule). The window of a word is the shortest run of items of ring 4, going
round, that holds all its pieces (a piece used twice may be one item). Printed for every word of the
column: its pieces, the window, the items of the window, the signs of the row over the window, and which of
the signs beside the word are in the window or over it.

As a yardstick of how cheap a short window is, the same window for every word of the text of the leaf made
of the same stock (only pieces of ring 4 and a, o, q, y; two pieces at least).

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import listlib
import f57v_virtual_wheel as virtual
from collections import Counter

WHOLE = ("aiin", "dar", "ar")
LEFT_OUT = {"a", "e", "q", "n"}
ROW_NAME = {"169": "169v"}


def pieces(word: str) -> list[str]:
    word = word.replace(",", "")
    out, at = [], 0
    while at < len(word):
        whole = next((item for item in WHOLE if word.startswith(item, at)), None)
        if whole:
            out.append(whole)
            at += len(whole)
            continue
        glyph = listlib.GLYPHS.match(word, at).group(0)
        at += len(glyph)
        if glyph in LEFT_OUT or glyph.startswith("i"):
            continue
        out.append(glyph)
    return out


def window(ring: list, wanted: list[str]) -> tuple[int, int] | None:
    need = set(wanted)
    texts = [item.text for item in ring]
    if not need <= set(texts):
        return None
    best = None
    count = len(ring)
    for start in range(count):
        seen = set()
        for length in range(1, count + 1):
            seen.add(texts[(start + length - 1) % count])
            if need <= seen:
                if best is None or length < best[1]:
                    best = (start, length)
                break
    return best


def main() -> None:
    wheel = listlib.build()
    ring = wheel.standing(listlib.INNER)
    row = listlib.cells(wheel)
    print("ring 4:", " ".join(item.shown for item in ring), "\n")
    fits = 0
    told_signs = Counter()
    for word, beside in listlib.BESIDE.items():
        wanted = pieces(word)
        got = window(ring, wanted)
        if got is None:
            missing = [piece for piece in wanted if piece not in {item.text for item in ring}]
            print(f"{word:<7} pieces {' '.join(wanted):<12} not on ring 4: {' '.join(missing)}")
            continue
        start, length = got
        items = [ring[(start + step) % len(ring)] for step in range(length)]
        over = []
        for item in items:
            over += [cell.text for cell in row if item.covers(cell.middle) or virtual.apart(cell.middle, item.middle) <= listlib.REACH]
        inside, above, nowhere = [], [], []
        for sign in beside.split():
            name = ROW_NAME.get(sign, sign)
            if sign in {item.text for item in items}:
                inside.append(sign)
            elif name in over or (sign in "fp" and {"f", "p"} & set(over)):
                above.append(sign)
            else:
                nowhere.append(sign)
        told_signs.update(inside=len(inside), above=len(above), nowhere=len(nowhere))
        fits += length <= len(set(wanted)) + 1
        print(f"{word:<7} pieces {' '.join(wanted):<12} window {length} ({' '.join(item.shown for item in items)}) at {items[0].middle:.0f}-{items[-1].middle:.0f}; row over it: {' '.join(over)}")
        print(f"        signs {beside:<10} in the window: {' '.join(inside) or '-'}; over it in the row: {' '.join(above) or '-'}; neither: {' '.join(nowhere) or '-'}")
    print(f"\nwords of the column whose window is at most one item longer than their pieces: {fits} of {len(listlib.BESIDE)}")
    print(f"signs beside the words: in the window {told_signs['inside']}, over it {told_signs['above']}, neither {told_signs['nowhere']}")

    print("\nyardstick: words of the text of f66r made of the same stock")
    allowed = re.compile(r"^(?:aiin|dar|ar|[oldrmfsyktx]|a|q)+$")
    seen, tight, total = set(), 0, 0
    for line in listlib.leaf():
        for word in line.words:
            for part in word.split(","):
                if part in seen or not allowed.match(part):
                    continue
                wanted = pieces(part)
                if len(wanted) < 2:
                    continue
                seen.add(part)
                got = window(ring, wanted)
                if got is None:
                    continue
                total += 1
                tight += got[1] <= len(set(wanted)) + 1
                print(f"  {part:<10} pieces {' '.join(wanted):<12} window {got[1]}")
    print(f"words of the text with a window at most one item longer than their pieces: {tight} of {total}")


if __name__ == "__main__":
    main()
