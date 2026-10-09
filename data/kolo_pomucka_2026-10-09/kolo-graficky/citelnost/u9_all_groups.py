"""
The stream of an unwrapping against one text of every group of languages of data/period.

A group is the name of a file before the first underscore; its text is the longest one of the group that has at
least 20 000 words. For each: the letter model with no spaces from the first half of the text, the bits a letter
of its second half (the language itself), and the bits a unit of the stream solved by the strict solver of the
project. Printed sorted by how far the solved stream stays above the language; a stream that reads would stand
at zero or near it (u0_breaker_check: 3.01 against 3.01).

Hands 2 and 3, the form stem. All but the 30 most written units of a stream are made one unit.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. --with quickjs --with cairosvg python <this folder>/u9_all_groups.py NAME
"""

from __future__ import annotations

import sys
import random
import cit2
import breaker
from pathlib import Path
from lm_gain import read_text

LEAST = 20000
KEPT = 30
TRAINED = 300000
SHOWN = 110


def main() -> None:
    name = sys.argv[1]
    rng = random.Random(name)
    lines = cit2.text_lines("stem", cit2.HANDS["B"])
    stream = cit2.capped(cit2.stream_of(lines, cit2.unwrappings()[name]), KEPT)
    groups: dict[str, list[tuple[int, str]]] = {}
    for path in sorted(Path("period").glob("*.txt")):
        groups.setdefault(path.stem.split("_")[0], []).append((path.stat().st_size, path.stem))

    rows = []
    for group, texts in groups.items():
        for _, text in sorted(texts, reverse=True):
            words = read_text(text)
            if len(words) >= LEAST:
                break
        else:
            continue

        letters = list("".join(words))
        half = min(len(letters) // 2, TRAINED)
        model = breaker.model_of(letters[:half])
        plain = breaker.plain_score(model, [letter for letter in letters[half : half + 21000] if letter in model.index])
        score, key = breaker.solve_strict(model, stream, rng)
        rows.append((score - plain, group, text, plain, score, breaker.read_with(key, stream[:SHOWN])))
        print(f"  {group:<16} {score:.2f} ({plain:.2f})", flush=True)

    rows.sort()
    print(f"\n## {name}: {len(stream)} units, {len(set(stream))} different; {len(rows)} groups of languages")
    print(f"  the solved stream stays above the language by {rows[0][0]:.2f} bits at the least; the ten nearest:")
    for above, group, text, plain, score, reading in rows[:10]:
        print(f"    {group:<14} {score:.2f} ({plain:.2f})  {text[:40]:<42} {reading}")


if __name__ == "__main__":
    main()
