"""
Play 7: small counts quoted in poznamky.md, so that they are copied from a print and not from the head.

Run from data/:
PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
import listlib
import hra5_okna_prstence4 as play5
import hra4_vysoke_znaky as play4


def share(lines: list[listlib.LeafLine]) -> str:
    k = t = 0
    for line in lines:
        tally, _ = play4.counted(line.words)
        k += tally["k"] + tally["ckh"]
        t += tally["t"] + tally["cth"]
    return f"t {t} of {k + t}"


def main() -> None:
    leaf = listlib.leaf()
    words = lambda line: [piece for word in line.words for piece in word.split(",")]
    shaped = [line.number for line in leaf if any(re.match(r"^q?o.*od[y]?$", word) for word in words(line))]
    ending = [line.number for line in leaf if any(re.search(r"od[y]?$", word) for word in words(line))]
    print("lines with a word o...od(y):", shaped, len(shaped))
    print("lines with a word ending in od(y):", ending, len(ending))
    print("words ending in eeod:", [(line.number, word) for line in leaf for word in words(line) if word.endswith("eeod")])

    by = {line.number: line for line in leaf}
    print("\nfifth paragraph, lines 21-23:", share([by[n] for n in (21, 22, 23)]))
    print("lines 24-27:", share([by[n] for n in (24, 25, 26, 27)]))
    print("lines 25-27:", share([by[n] for n in (25, 26, 27)]))
    print("lines 28-32:", share([by[n] for n in (28, 29, 30, 31, 32)]))
    print("whole leaf:", share(leaf))

    wheel = listlib.build()
    ring = wheel.standing(listlib.INNER)
    print("\nwindows by the number of different pieces")
    for name, stock in (("column", list(listlib.BESIDE)), ("text", None)):
        if stock is None:
            allowed = re.compile(r"^(?:aiin|dar|ar|[oldrmfsyktx]|a|q)+$")
            stock = sorted({piece for line in leaf for piece in words(line) if allowed.match(piece)})
        tally = {}
        for word in stock:
            wanted = play5.pieces(word)
            if len(wanted) < 2:
                continue
            got = play5.window(ring, wanted)
            if got is None:
                continue
            size = len(set(wanted))
            tight, total = tally.get(size, (0, 0))
            tally[size] = (tight + (got[1] <= size + 1), total + 1)
        print(f"  {name}: " + "; ".join(f"{size} pieces: {tight} of {total} tight" for size, (tight, total) in sorted(tally.items())))
    counts = {}
    for item in ring:
        counts[item.text] = counts.get(item.text, 0) + 1
    print("\nhow often ring 4 carries each single sign:", " ".join(f"{text}×{count}" for text, count in sorted(counts.items(), key=lambda one: -one[1]) if len(text) <= 3))


if __name__ == "__main__":
    main()
