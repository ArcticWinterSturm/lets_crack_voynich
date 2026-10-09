"""
Play, nothing measured: the words with p and f (and cph, cfh) of f66r and f49v in the order of the text,
line by line, with the sign of the column before the line; and how many stretches of one kind they make.

The first word of a paragraph is kept apart when its first glyph is a gallows (the sign added before the
first word of a paragraph). k and t are not listed.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""
from __future__ import annotations
import re
from pathlib import Path
from q_marker import read_lines

SIGNS_66 = "y o s sh y d o f 169 x air d sh y f f y d s f c 172 x o 172 l r t o x p d".split()
KIND = {"p": "p", "cph": "p", "f": "f", "cfh": "f"}
FIND = re.compile(r"cph|cfh|p|f")


def told(page: str, signs: list[str] | None) -> None:
    lines = [line for line in read_lines(Path("ZL3b-n.txt")) if line.page == page and line.locus_type.startswith("P")]
    print(f"## {page}: {len(lines)} lines")
    run: list[str] = []
    for number, line in enumerate(lines, 1):
        found = []
        for place, word in enumerate(line.words):
            word = word.replace(",", "")
            for index, match in enumerate(FIND.finditer(word)):
                first = place == 0 and match.start() == 0
                found.append((KIND[match.group(0)], word, first))
        if not found:
            continue

        sign = signs[number - 1] if signs and number <= len(signs) else "-"
        print(f"  line {number:>2} [{sign:>3}] " + " ".join(f"{kind}:{word}{'(first glyph of the line)' if first else ''}" for kind, word, first in found))
        run += [kind for kind, _, first in found if not first]
    stretches = 1 + sum(1 for one, other in zip(run, run[1:]) if one != other) if run else 0
    print(f"  in order (without the first glyph of a line): {' '.join(run)}")
    print(f"  {len(run)} signs, p {run.count('p')}, f {run.count('f')}, stretches of one kind: {stretches}\n")


def main() -> None:
    told("f66r", SIGNS_66)
    told("f49v", None)


if __name__ == "__main__":
    main()
