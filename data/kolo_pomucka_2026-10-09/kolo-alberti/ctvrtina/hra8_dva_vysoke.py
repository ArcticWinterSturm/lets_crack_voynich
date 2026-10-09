"""
Play, a look into the book for one rule: if e after a gallows is a step along the row of f57v towards the
axis (k seventh place, t eleventh, p and f ninth), then a second gallows that stands right after the e should
be the sign the steps arrive at: after kee and tee that is p or f.

Every word of the transliteration (all loci) in which two gallows (k, t, p, f; the gallows in a bench, ckh
cth cph cfh, taken as that gallows) are parted only by e, none or more. Listed by first gallows, number of
e, second gallows, with the words.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
from pathlib import Path
from q_marker import read_lines
from lines import GLYPHS
from collections import defaultdict

GALLOWS = {"k": "k", "t": "t", "p": "p", "f": "f", "ckh": "k", "cth": "t", "cph": "p", "cfh": "f"}


def main() -> None:
    found: dict[tuple[str, int, str], list[str]] = defaultdict(list)
    words = 0
    for line in read_lines(Path("ZL3b-n.txt")):
        for word in line.words:
            word = word.replace(",", "")
            if "?" in word:
                continue

            words += 1
            glyphs = GLYPHS.findall(word)
            for index, glyph in enumerate(glyphs):
                if glyph not in GALLOWS:
                    continue

                steps = 0
                while index + 1 + steps < len(glyphs) and glyphs[index + 1 + steps] == "e":
                    steps += 1
                after = glyphs[index + 1 + steps] if index + 1 + steps < len(glyphs) else ""
                if after in GALLOWS:
                    found[(GALLOWS[glyph], steps, GALLOWS[after])].append(f"{word}({line.page})")
    print(f"words read: {words}")
    for steps in range(0, 5):
        print(f"## {steps} e between the two gallows")
        for first in "ktpf":
            row = []
            for second in "ktpf":
                here = found.get((first, steps, second), [])
                row.append(f"{first}{'e' * steps}{second}: {len(here)}")
            print("   " + "   ".join(row))
        for (first, count, second), here in sorted(found.items()):
            if count == steps and steps >= 1:
                print(f"     {first}{'e' * steps}{second}: {' '.join(here[:14])}")
    print()
    two = sum(len(here) for (first, steps, second), here in found.items() if steps == 2 and first in "kt")
    axis = sum(len(here) for (first, steps, second), here in found.items() if steps == 2 and first in "kt" and second in "pf")
    one = sum(len(here) for (first, steps, second), here in found.items() if steps == 1 and first in "kt")
    one_axis = sum(len(here) for (first, steps, second), here in found.items() if steps == 1 and first in "kt" and second in "pf")
    print(f"after kee or tee the next gallows is p or f: {axis} of {two}")
    print(f"after ke or te the next gallows is p or f: {one_axis} of {one}")


if __name__ == "__main__":
    main()
