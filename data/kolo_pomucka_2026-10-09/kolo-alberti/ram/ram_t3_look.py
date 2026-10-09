"""
A look for T3: how often the pieces that the first line of f66r shares with the start of rings 1 and 3
beyond the first three words stand in the book (efch / epch, keda, the ending es after ch), and where.

Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
from pathlib import Path
from q_marker import read_lines

LOOKED_FOR = {"e[fp]ch": re.compile(r"e[fp]ch"), "[kt]eda[lr]": re.compile(r"[kt]eda[lr]"), "ches$": re.compile(r"ches$"), "[fp]ch.*y$ after che": re.compile(r"^che[fp]ch")}


def main() -> None:
    lines = list(read_lines(Path("ZL3b-n.txt")))
    words = sum(len(line.words) for line in lines)
    print("words in the transliteration:", words)
    for name, shape in LOOKED_FOR.items():
        found = [(line.page, line.number, place + 1, len(line.words), word) for line in lines for place, word in enumerate(line.words) if shape.search(word)]
        first_lines = sum(1 for page, number, place, size, word in found if place == 1)
        print(f"{name}: {len(found)} words, {len({word for *_, word in found})} different")
        print("   " + " ".join(f"{word}({page}.{number})" for page, number, place, size, word in found[:40]))


if __name__ == "__main__":
    main()
