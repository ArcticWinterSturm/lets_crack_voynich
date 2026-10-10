"""
Check of one reading claim: the 48 words of rings 1 and 3 hold no word more than twice (daiin, otey, okal,
dal twice each). If the rings were sentences read word for word, how often does a stretch of 48 words of a
period text do that? Windows of 48 words, every 16th word, first 60 000 words of each text.
The same for the book itself is not measured here; this is about what kind of text the rings can be.

Usage (from data/): no_repeats.py <folder of this script>
"""

import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel
from lm_gain import read_text

ring_words = [i["text"] for ring in (wheel.RING3, wheel.RING1) for i in ring if i["kind"] == "word"]
counts = Counter(ring_words)
print(f"rings 3 and 1: {len(ring_words)} words, {len(counts)} different; most frequent: {counts.most_common(5)}")
for group in ("latin", "italian", "enhg", "mhg", "oldczech"):
    tops = Counter()
    kinds = []
    for name in sorted(p.stem for p in Path("period").glob(f"{group}_*.txt")):
        words = read_text(name)[:60000]
        for i in range(0, len(words) - 48, 16):
            window = Counter(words[i : i + 48])
            tops[min(window.most_common(1)[0][1], 6)] += 1
            kinds.append(len(window))
    total = sum(tops.values())
    kinds.sort()
    print(f"{group}: {total} windows; most frequent word stands twice at most in {tops[1] + tops[2]} ({(tops[1] + tops[2]) / total:.4f}); three times {tops[3] / total:.3f}; four or more {(tops[4] + tops[5] + tops[6]) / total:.3f}; different words in a window: median {kinds[len(kinds) // 2]}, 99th percentile {kinds[int(len(kinds) * 0.99)]}; windows with at least {len(counts)} different words: {sum(k >= len(counts) for k in kinds) / len(kinds):.4f}")
