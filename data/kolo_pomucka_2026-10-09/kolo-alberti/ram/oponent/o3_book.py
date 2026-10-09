"""
Three things the searcher says about the book at his candidate K1, looked up, not measured: words built as
the two examples of ring 3 are (o + fill + od, l + fill + ol), whether d + fill + od stands anywhere, and in
which kind of text (paragraph, label, circle, ray) and which form (A, B) each stands.

The transliteration is read as it is (first reading of an uncertain place, words with a rare sign dropped);
nothing is merged, so k and t are kept apart.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this file>
"""

from __future__ import annotations

import re
from pathlib import Path
from q_marker import read_lines
from collections import Counter

FRAMES = {"o…od": re.compile(r"^o(.+)od$"), "l…ol": re.compile(r"^l(.+)ol$"), "d…od": re.compile(r"^d(.+)od$"), "d…ol": re.compile(r"^d(.+)ol$"), "o…ol": re.compile(r"^o(.+)ol$"), "l…od": re.compile(r"^l(.+)od$")}
SHOWN = 14


def main() -> None:
    lines = read_lines(Path("ZL3b-n.txt"))
    found = {name: Counter() for name in FRAMES}
    where = {name: Counter() for name in FRAMES}
    for line in lines:
        for word in line.words:
            if "?" in word:
                continue

            for name, frame in FRAMES.items():
                fill = frame.match(word)
                if fill:
                    found[name][fill.group(1)] += 1
                    where[name][f"{line.locus_type[:1]} {line.language or '-'}"] += 1

    for name in FRAMES:
        total = sum(found[name].values())
        print(f"{name}: {total} words, {len(found[name])} fills; where (kind of text, form): {dict(where[name].most_common())}")
        print("    fills: " + ", ".join(f"{fill} {times}" for fill, times in found[name].most_common(SHOWN)))
    print()
    shared = sorted(set(found["o…od"]) & set(found["l…ol"]))
    print(f"fills that both o…od and l…ol carry ({len(shared)}): " + ", ".join(f"{fill} ({found['o…od'][fill]}, {found['l…ol'][fill]})" for fill in shared))
    print("the words of the wheel themselves: " + ", ".join(f"{word} {sum(1 for line in lines for other in line.words if other == word)}" for word in ("okeeod", "oteeod", "lkeeol", "lteeol", "okeod", "lkeol", "okod", "lkol")))


if __name__ == "__main__":
    main()
