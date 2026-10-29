"""
The places in the period texts where seven or more of nine words in a row share their first two letters.
Usage (from data/): same_start_examples.py
"""

from pathlib import Path
from collections import Counter

from lm_gain import read_text

GROUPS = ("latin", "italian", "enhg", "mhg", "oldczech")

for group in GROUPS:
    for name in sorted(p.stem for p in Path("period").glob(f"{group}_*.txt")):
        words = read_text(name)[:60000]
        if len(words) < 5000:
            continue
        last = -100
        for i in range(0, len(words) - 9):
            window = words[i : i + 9]
            if max(Counter(w[:2] for w in window if len(w) >= 2).values(), default=0) >= 7 and i - last > 9:
                last = i
                print(f"{name} @{i}: " + " ".join(words[max(0, i - 2) : i + 12]))
