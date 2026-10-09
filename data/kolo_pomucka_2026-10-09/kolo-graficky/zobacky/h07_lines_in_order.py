"""
Play 7, a look and no count: the lines of f66r beside the items of the wheel their words carry. For every
line its sign, and for every word that carries an item of rings 1, 3 or 4 (the whole item inside the word,
or all but one glyph of it) the item with its ring, quarter and place of the row. To be read by eye: do the
words of a line walk along the wheel in its order, and does the walk start at the sign of the line?

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import zob
import h03_hang as hang
from pathlib import Path
from q_marker import read_lines

SIGNS = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 195 l r t o x p d".split()
SKIP = {"vs", "vo", "yf", "sh", "ar"}


def carried(word: str, item: str) -> bool:
    if len(item) < 4:
        return False
    if item in word:
        return True
    return len(item) >= 5 and any(item[:cut] + item[cut + 1 :] in word for cut in range(len(item)))


def main() -> None:
    wheel = zob.build()
    row = wheel.standing(zob.ROW)
    items = []
    for name in (zob.OUTER, zob.THIRD, zob.INNER):
        for item in wheel.standing(name):
            if item.text in SKIP or item.text.isdigit() or len(item.text) < 4:
                continue
            sign, _ = hang.nearest(wheel, item.middle)
            place = row.index(sign)
            items.append((item.text, name[-1], place // 17 + 1, place % 17 + 1, item.middle))
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    print(f"lines of f66r: {len(lines)}; signs with a line: {len(SIGNS)}")
    for number, line in enumerate(lines):
        sign = SIGNS[number] if number < len(SIGNS) else "?"
        words = [word.replace(",", "") for word in line.words]
        told = []
        for word in words:
            found = [f"{text}[{ring}:Q{quarter}.{place}]" for text, ring, quarter, place, _ in items if carried(word, text)]
            told.append(f"{word}" + (" <" + " ".join(found) + ">" if found else ""))
        print(f"{number + 1:>2} [{sign:<3}] " + "  ".join(told))


if __name__ == "__main__":
    main()
