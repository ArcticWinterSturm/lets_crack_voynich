"""
The one thing of procedure (b) that stood out on f66r (a line leans to ch or to sh the way its quarter of the
wheel does) tried on the other leaf with a column of signs, f49v.

Lines     The 26 lines of f49v, each with the sign before it (the loci of the transliteration: a sign is a
          locus of kind L, its line the locus of kind P after it). The quarter of a sign is that of the
          hypothesis of trial 7 (s first, y second, o fourth; d and f first), and beside it with r third
          and k fourth, which stand under 171 on ring 1.
Leaning   ch against sh in the line and in the quarter of the wheel (rings 1, 3 and 4 with their marks),
          as in proc_b; a line fits when both lean the same way. Against it the quarters dealt again among
          the lines.
Halves    The lines of f49v that write f or p, with their signs: too few to count.

Run from data/:
PYTHONPATH=../scripts:FOLDER uv run --project .. --with quickjs --with cairosvg python FOLDER/f49v_check.py
"""

from __future__ import annotations

import re
import random
import common
import proc_b
import statistics
from pathlib import Path

TRANSLITERATION = Path("ZL3b-n.txt")
LEAF = "f49v"
WIDER = {"r": (3,), "k": (4,)}
LOOPED = ("p", "f", "cph", "cfh")


def main() -> None:
    found = common.items(common.wheel())
    one, other = proc_b.VARIANTS["ch or sh"]
    leans = {quarter: proc_b.leaning(proc_b.texts_of_quarter(found, quarter, True), one, other) for quarter in range(1, common.QUARTERS + 1)}
    lines = read_leaf()
    print(f"{len(lines)} lines of {LEAF}; the wheel leans " + "  ".join(f"q{quarter}: {first} to {second}" for quarter, (first, second) in leans.items()) + "\n")

    for said, given in (("the hypothesis", common.QUARTER_OF_SIGN), ("with r third and k fourth", common.QUARTER_OF_SIGN | WIDER)):
        named = [(sign, words, given[sign][0]) for sign, words in lines if sign in given]
        print(f"== {said}: {len(named)} lines whose sign names a quarter ==")
        for sign, words, quarter in named:
            written = proc_b.leaning(words, one, other)
            mark = "fits" if proc_b.leans_alike(written, leans[quarter]) else "-" if written[0] == written[1] else "no"
            print(f"  {sign:<3} q{quarter}  line {written[0]} to {written[1]}  quarter {leans[quarter][0]} to {leans[quarter][1]}  {mark:<5} {' '.join(words)}")
        quarters = [quarter for _, _, quarter in named]
        count = lambda order: sum(proc_b.leans_alike(proc_b.leaning(words, one, other), leans[quarter]) for (_, words, _), quarter in zip(named, order))
        real = count(quarters)
        decided = sum(1 for _, words, _ in named if len(set(proc_b.leaning(words, one, other))) == 2)
        counts = []
        for number in range(common.DEALS):
            again = list(quarters)
            random.Random(common.SEED + number).shuffle(again)
            counts.append(count(again))
        print(f"  fits at {real} of {decided} lines that lean; quarters dealt again usually {statistics.median(counts):g} (as many or more in {sum(found >= real for found in counts)} of {common.DEALS})\n")

    print("== the lines that write f or p ==")
    for sign, words in lines:
        if any(glyph in LOOPED for word in words for glyph in common.glyphs(word)):
            print(f"  {sign:<5} {' '.join(words)}")


def read_leaf() -> list[tuple[str, list[str]]]:
    lines, sign = [], ""
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        locus = re.match(rf"<{LEAF}\.\d+,[^A-Za-z]*([A-Za-z])[^>]*>\s+(.*)", raw)
        if not locus:
            continue

        text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", re.sub(r"<[^>]*>", ".", locus[2]))
        text = re.sub(r"@(\d+);", r"\1", text).replace("{", "").replace("}", "").replace("'", "")
        if locus[1] == "L":
            sign = text.strip(". ")
            continue

        lines.append((sign, [word for word in re.split(r"[.,]", text) if word]))
    return lines


if __name__ == "__main__":
    main()
