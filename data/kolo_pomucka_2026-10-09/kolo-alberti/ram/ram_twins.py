"""
A look: where the words shaped o + middle + od and l + middle + ol (the twins of okeeod and lkeeol) stand in
the book, with the words around them and the place in the line.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
from pathlib import Path
from q_marker import read_lines

SHAPES = {"o..od": re.compile(r"^o[ktpf]\w*od$"), "l..ol": re.compile(r"^l[ktpf]\w*ol$"), "d..od": re.compile(r"^d[ktpf]\w*od$")}


def main() -> None:
    for name, shape in SHAPES.items():
        print(name)
        for line in read_lines(Path("ZL3b-n.txt")):
            for place, word in enumerate(line.words):
                if not shape.match(word):
                    continue

                before = line.words[place - 1] if place else "^"
                after = line.words[place + 1] if place + 1 < len(line.words) else "$"
                print(f"  {line.page:<7} {line.number:>3} {line.locus_type:<3} {place + 1:>2}/{len(line.words):<2} {before:>12} [{word}] {after}")
        print()


if __name__ == "__main__":
    main()
