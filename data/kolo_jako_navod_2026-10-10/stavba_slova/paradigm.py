"""
Is a stretch of ring 1 (and of ring 3) of the wheel of f57v a list that goes through the endings one by one?

Every word gets its ending the way word_parts cuts it (one of the sixteen endings, or none). The look: the
longest run of neighbouring words whose endings are all different, in the order of the ring (marks skipped).
Next to it: how often a run as long comes when the words of the ring are dealt anew over its places, and how
often a window of that many neighbouring words of running text has all endings different (lines of hand 1,
circles and rays of hand 4; as written and cut into standing words). The same for the start, for the tall
sign and for the back piece of the last setting.

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this folder>/paradigm.py
"""

from __future__ import annotations

import random

import corpus
from wheel import pack, pieces, start_core_ending, tall

DEALS = 20000
VIEWS = (
    ("ending", lambda word: start_core_ending(word)[2]),
    ("start", lambda word: start_core_ending(word)[0]),
    ("tall sign", lambda word: tall(word) or "-"),
    ("back piece", lambda word: pieces(word)[-1][2] or "-"),
)


def main() -> None:
    rng = random.Random(1757)
    wheel = pack()
    for name, view in VIEWS:
        print(f"\n== {name}")
        for ring in ("ring1", "ring3"):
            words = [item["text"] for item in wheel[ring] if item["kind"] == "word"]
            values = [view(word) for word in words]
            length, at = longest_distinct(values)
            more = 0
            for _ in range(DEALS):
                shuffled = values[:]
                rng.shuffle(shuffled)
                more += longest_distinct(shuffled)[0] >= length
            print(f"  {ring}: {' '.join(values)}")
            print(f"     longest run of all-different: {length} ({' '.join(words[at : at + length])}: {' '.join(values[at : at + length])}); as long or longer in {more} of {DEALS} dealings")
            if name in ("ending", "back piece"):
                for form, layers in (("as written", ()), ("standing words", ("noise", "letters", "standing"))):
                    for hands, kind in (("1", "P"), ("4", "CR")):
                        lines = [["".join(word) for word in line if "?" not in word] for line in corpus.lines(layers, kind=kind, hands=hands)]
                        hits = windows = 0
                        for line in lines:
                            seen = [view(word) for word in line if word]
                            for first in range(len(seen) - length + 1):
                                windows += 1
                                hits += len(set(seen[first : first + length])) == length
                        print(f"     text {form}, hand {hands}: {hits} of {windows} windows of {length} neighbouring words have all different")


def longest_distinct(values: list[str]) -> tuple[int, int]:
    best, at = 0, 0
    for first in range(len(values)):
        seen: set[str] = set()
        for last in range(first, len(values)):
            if values[last] in seen:
                break
            seen.add(values[last])
        if len(seen) > best:
            best, at = len(seen), first
    return best, at


if __name__ == "__main__":
    main()
