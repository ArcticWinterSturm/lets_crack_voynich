"""
Can a row of single signs be a sentence written one letter to a cell, or the initials of the words of one?

A substitution of sign for letter keeps three things: how many different letters stand in the row, how often
the commonest one stands, and how many letters stand doubled. For every language group named in GROUPS the
same three numbers are taken from every window of the same length in its texts, once over the letters of the
running text (spaces dropped) and once over the first letters of consecutive words. Printed: the share of
windows with at least as many different letters as the row has, and with a commonest letter at most as common.

Nothing is merged in the rows; aiin, ar and air count as one sign each.

Run from data/: PYTHONPATH=../scripts:<this dir> uv run --project .. python <this file>
"""

from __future__ import annotations

import signs
import random
import lm_gain
from pathlib import Path
from collections import Counter

GROUPS = ("latin", "italian", "venetian", "enhg", "mhg", "oldczech", "occitan", "catalan")
TEXTS_PER_GROUP = 6
WINDOWS = 4000
SEED = 20261010


def main() -> None:
    rng = random.Random(SEED)
    rows = dict(signs.ROWS)
    rows["marks round the loop (ring 3, ring 1)"] = signs.LOOP
    streams = {group: streams_of(group) for group in GROUPS}
    for name, row in rows.items():
        different, commonest, doubled = profile(row)
        print(f"{name}: {len(row)} signs, {different} different, commonest {commonest} times, doubled {doubled}")
        for group, (letters, initials) in streams.items():
            for kind, stream in (("letters", letters), ("initials", initials)):
                seen = [profile(window(stream, len(row), rng)) for _ in range(WINDOWS)]
                as_many = sum(d >= different for d, _, _ in seen) / WINDOWS
                as_flat = sum(c <= commonest for _, c, _ in seen) / WINDOWS
                mean = sum(d for d, _, _ in seen) / WINDOWS
                top = sum(c for _, c, _ in seen) / WINDOWS
                print(f"   {group:9s} {kind:8s} different on average {mean:5.1f}, at least {different}: {as_many:6.3f}; commonest on average {top:4.1f}, at most {commonest}: {as_flat:6.3f}")


def streams_of(group: str) -> tuple[str, str]:
    names = sorted(path.stem for path in Path("period").glob(f"{group}_*.txt"))[:TEXTS_PER_GROUP]
    words = [word for name in names for word in lm_gain.read_text(name)[:60000]]

    return "".join(words), "".join(word[0] for word in words)


def window(stream: str, length: int, rng: random.Random) -> str:
    start = rng.randrange(len(stream) - length)

    return stream[start : start + length]


def profile(row: list[str] | str) -> tuple[int, int, int]:
    counts = Counter(row)
    doubled = sum(first == second for first, second in zip(row, row[1:]))

    return len(counts), max(counts.values()), doubled


if __name__ == "__main__":
    main()
