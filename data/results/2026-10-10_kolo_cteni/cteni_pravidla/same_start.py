"""
Check of one reading claim: line f66r.51 read sign for sign through any fixed table gives nine words of
which seven begin with the same two signs. How often does a text of the period do that? For every window
of nine words: the largest number of words that share their first two letters (as written, and with the
vowels a e i o u y dropped first). Texts of four language groups, the first 60 000 words of each.

Usage (from data/): same_start.py
"""

import re
from pathlib import Path
from collections import Counter

from lm_gain import read_text

GROUPS = ("latin", "italian", "enhg", "mhg", "oldczech")
VOWELS = re.compile(r"[aeiouy]")


def most_shared(words: list[str]) -> int:
    return max(Counter(w[:2] for w in words if len(w) >= 2).values(), default=0)


for group in GROUPS:
    names = sorted(p.stem for p in Path("period").glob(f"{group}_*.txt"))
    windows = Counter()
    bare_windows = Counter()
    total = 0
    used = 0
    for name in names:
        words = read_text(name)[:60000]
        if len(words) < 5000:
            continue
        used += 1
        bare = [VOWELS.sub("", w) for w in words]
        for i in range(0, len(words) - 9):
            windows[most_shared(words[i : i + 9])] += 1
            bare_windows[most_shared(bare[i : i + 9])] += 1
            total += 1
    print(f"{group}: {used} texts, {total} windows of nine words")
    print("   as written:     " + ", ".join(f"{k} alike: {windows[k]}" for k in sorted(windows) if k >= 4))
    print("   vowels dropped: " + ", ".join(f"{k} alike: {bare_windows[k]}" for k in sorted(bare_windows) if k >= 4))
