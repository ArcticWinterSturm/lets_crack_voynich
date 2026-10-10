"""
A stricter look at 'a line follows a ring': the longest run of neighbouring words of a line that match
neighbouring words of ring 1 or ring 3 in order (marks skipped), a match being likeness of at least 0.6
(likeness.plain). Runs are compared by length, then by summed likeness.
Null: the words of both rings dealt anew among their word places; the same search over rings, starts and
both directions. All 32 lines of the project reading.

Run: python3 runs.py [draws]
"""

from __future__ import annotations

import sys
import random
from common import PACK
from likeness import plain

LEVEL = 0.6


def longest(line: list[str], rings: dict[str, list[str]]) -> tuple[int, float, str]:
    top = (0, 0.0, "")
    for name, words in rings.items():
        count = len(words)
        for direction in (1, -1):
            for start in range(count):
                for first in range(len(line)):
                    length, total = 0, 0.0
                    while first + length < len(line) and length < count:
                        like = plain(line[first + length], words[(start + direction * length) % count])
                        if like < LEVEL:
                            break
                        length += 1
                        total += like
                    if (length, total) > top[:2]:
                        shown = " ".join(f"{line[first + at]}~{words[(start + direction * at) % count]}" for at in range(length))
                        top = (length, total, f"{name} {'cw' if direction == 1 else 'ccw'}: {shown}")
    return top


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 500
    rng = random.Random(50)
    rings = {name: [item["text"] for item in PACK[name] if item["kind"] == "word"] for name in ("ring1", "ring3")}
    lines = [(block["column_word"], line["sign"], line["locus"], line["words"]) for block in PACK["leaf_project"] for line in block["lines"] if line["words"]]
    real = [longest(words, rings) for _, _, _, words in lines]
    beaten = [0] * len(lines)
    for _ in range(draws):
        dealt = {name: rng.sample(words, len(words)) for name, words in rings.items()}
        for at, (_, _, _, words) in enumerate(lines):
            if longest(words, dealt)[:2] >= real[at][:2]:
                beaten[at] += 1
    for (block, sign, locus, _), (length, total, shown), count in zip(lines, real, beaten):
        print(f"{locus:9s} {block:7s} {sign:4s} run {length} ({total:.2f})  null share {count / draws:.3f}  {shown}")


if __name__ == "__main__":
    main()
