"""
Play, nothing measured: the candidate "the seam across the centre" tried on the two columns of signs (f66r and
f49v). The sign before a line is taken as the last sign before its first word: it is found under 171 of the row
(ring 4: s, y, l; marks of rings 1 and 3: r, o, k, sh), a quarter is reached by a fixed step, and the first
glyph of the line is asked to begin an item of that quarter. Beside the step "across the centre" stand the
three other steps. Lines whose sign does not stand under 171 are left out.

The signs of f66r are those of the block of the page remotefox_analyza_kola.md (one sign a line); the signs of
f49v are read from the transliteration (the locus L before every line; @192 is the turned two, taken as r).

Run from data/ with PYTHONPATH=../scripts:<this folder>
"""

from __future__ import annotations

import re
import latlib
from pathlib import Path
from lines import GLYPHS
from q_marker import read_lines

F66R = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 195 l r t o x p d".split()
INDEX = {"s": (0, 3), "y": (1,), "l": (3,), "r": (2,), "o": (3,), "k": (3,), "sh": (2,)}
STEPS = {"the same quarter": 0, "the next quarter": 1, "across the centre": 2, "the quarter before": 3}
EVERYWHERE = ("s", "a", "o", "d", "sh")


def main() -> None:
    wheel = latlib.new_wheel()
    row = wheel.standing(latlib.ROW)
    bounds = [((row[index * 17 - 1].end + row[index * 17].start) / 2 if index else (row[-1].end + row[0].start) / 2) % 360 for index in range(4)]
    starts: list[set[str]] = [set() for _ in range(4)]
    for name in (latlib.OUTER, latlib.THIRD, latlib.INNER):
        for item in wheel.standing(name):
            quarter = max(range(4), key=lambda index: -((item.middle - bounds[index]) % 360))
            if not item.text[0].isdigit():
                starts[quarter].add(GLYPHS.findall(item.text)[0])

    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == "f66r" and line.locus_type.startswith("P")]
    leaf = [(sign, line.words[0].replace(",", "")) for sign, line in zip(F66R, lines)]
    told("f66r", leaf, starts)

    signs, firsts = [], []
    pending = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        found = re.match(r"<f49v\.\d+,[^>]*?([LP])0>\s+(.*)", raw)
        if not found:
            continue
        kind, text = found.groups()
        if kind == "L":
            pending = {"@192;": "r"}.get(text.strip(), text.strip())
        elif pending is not None:
            word = re.sub(r"<[^>]*>|\{|\}|'", "", text).split(".")[0].split(",")[0]
            word = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", word)
            signs.append(pending)
            firsts.append(word)
            pending = None
    told("f49v", list(zip(signs, firsts)), starts)


def told(title: str, pairs: list[tuple[str, str]], starts: list[set[str]]) -> None:
    usable = [(sign, word) for sign, word in pairs if sign in INDEX]
    print(f"## {title}: {len(pairs)} lines, {len(usable)} with a sign that stands under 171")
    print("  " + "  ".join(f"{sign}|{word}" for sign, word in usable))
    for said, step in STEPS.items():
        hits, telling, shown = 0, 0, []
        for sign, word in usable:
            first = GLYPHS.findall(word)[0]
            found = any(first in starts[(quarter + step) % 4] for quarter in INDEX[sign])
            hits += found
            if first not in EVERYWHERE:
                telling += 1
                shown.append(f"{sign}|{first} {'yes' if found else 'no'}")
        print(f"  {said:<20} {hits} of {len(usable)}; the lines whose first glyph does not begin an item in every quarter: " + ", ".join(shown))
    print()


if __name__ == "__main__":
    main()
