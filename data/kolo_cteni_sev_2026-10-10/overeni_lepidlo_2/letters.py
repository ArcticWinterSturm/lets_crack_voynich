"""
What 'about fifteen settings above 1 %' looks like for a plain alphabet.

The proposal counts 16 heads with run and 15 tails above 1 % and calls each place 'the size of one letter of
Latin'. Here the same count for the letters of every text of data/period with at least FLOOR words (its first
SIZE words): how many different letters stand in at least 1 % of the letter places, and their bits.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > letters_run.txt
"""

from __future__ import annotations

import lep
import control
from pathlib import Path
from collections import Counter

GROUPS = ("latin", "italian", "enhg", "oldczech", "castilian", "arabic", "hebrew")


def main() -> None:
    rows = []
    for path in sorted(Path("period").glob("*.txt")):
        words = control.first_words(path)
        if len(words) < control.FLOOR:
            continue

        letters = Counter(letter for word in words for letter in word)
        rows.append((path.stem, lep.above(letters, 0.01), lep.entropy(letters)))
    for label, values in (("letters above 1 %", [above for _, above, _ in rows]), ("bits of a letter", [bits for _, _, bits in rows])):
        ranked = sorted(values)
        print(f"{len(rows)} texts, {label}: lowest {ranked[0]:.2f}, tenth {ranked[len(ranked) // 10]:.2f}, median {ranked[len(ranked) // 2]:.2f}, nine tenths {ranked[9 * len(ranked) // 10]:.2f}, highest {ranked[-1]:.2f}")
    print(f"texts with 14 to 18 letters above 1 %: {sum(14 <= above <= 18 for _, above, _ in rows)} of {len(rows)}")
    for group in GROUPS:
        some = [(above, bits) for name, above, bits in rows if name.split("_")[0] == group]
        print(f"   {group:10} {len(some):3} texts: letters above 1 % {sum(above for above, _ in some) / len(some):.1f}, bits {sum(bits for _, bits in some) / len(some):.2f}")


if __name__ == "__main__":
    main()
