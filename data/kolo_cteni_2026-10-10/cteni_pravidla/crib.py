"""
The crib: ring 3's own words against the same words as lines f66r.50 and f66r.63 write them.

1. Every copied word glyph by glyph: what the leaf has beyond the ring word, what it lacks.
2. Is each difference a mark group of the rings (the two glyphs standing together in a group, either order)?
3. Four spelling rules read off the first three copied words, applied unchanged to the other copied words.
4. How the leaf and the wheel write -ey and -edy elsewhere, and f and p.

Usage (from data/): crib.py <folder of this script>
"""

from __future__ import annotations

import re
import sys
from collections import Counter

sys.path.insert(0, sys.argv[1])
import wheel
import label_pages
from lines import GLYPHS

PAIRS = [
    ("f66r.50", "daiin", "pdaiin", True),
    ("f66r.50", "otey", "oteedy", False),
    ("f66r.50", "ofchey", "opchedy", False),
    ("f66r.50", "shes", "ypches", False),
    ("f66r.50", "o d", "cholpchd", False),
    ("f66r.50", "okeeod l", "okedals", False),
    ("f66r.63", "daiin", "sholfordaiin", False),
    ("f66r.63", "otal", "otalor", False),
    ("f66r.63", "daro", "dar", False),
    ("f66r.63", "daiin", "odair", False),
]
GROUPS = ["o d", "l o", "y f", "s y", "k", "x", "v o", "sh", "172", "v", "v s", "a r", "o d", "l m", "f o", "sh", "s y", "a r", "v r", "d o l", "o k"]


def glyphs(word: str) -> list[str]:
    return [g for g in GLYPHS.findall(word.replace(" ", ""))]


def rules(word: str, first_of_paragraph: bool) -> str:
    """
    The four rules of the first three copied words.
    """
    word = word.replace("f", "p")
    word = re.sub(r"te(?!e)", "tee", word)
    word = re.sub(r"ey$", "edy", word)
    return ("p" if first_of_paragraph else "") + word


def main() -> None:
    together = {frozenset(g.split()) for g in GROUPS if len(g.split()) == 2}
    print("copied words")
    for locus, ring, leaf, first in PAIRS:
        have, want = Counter(glyphs(leaf)), Counter(glyphs(ring))
        extra, lacking = have - want, want - have
        print(f"  {locus}  {ring:10s} > {leaf:13s} beyond the ring: {' '.join(sorted(extra.elements())) or '-':14s} lacking: {' '.join(sorted(lacking.elements())) or '-'}")
    print()
    print("differences as pairs (ring glyph > leaf glyph, or the two glyphs set in front or behind), and the mark groups")
    for name, pair in (("f written p", "f p"), ("sh written ch", "sh ch"), ("d set before final y", "d y"), ("e doubled", "e e"), ("p in front", "p d"), ("y p in front", "y p"), ("y f in front, if p is f", "y f"), ("o r behind", "o r"), ("l s behind", "l s"), ("a l behind", "a l"), ("o in front (odair)", "o d")):
        print(f"  {name:28s} {pair:6s} a mark group: {'yes' if frozenset(pair.split()) in together else 'no'}")
    print()
    print("four rules of the first three copied words, applied to all")
    right = 0
    for n, (locus, ring, leaf, first) in enumerate(PAIRS):
        made = " ".join(rules(w, first and i == 0) for i, w in enumerate(ring.split()))
        ok = made.replace(" ", "") == leaf
        right += ok and n >= 3
        print(f"  {locus}  {ring:10s} rules give {made:12s} the leaf has {leaf:13s} {'same' if ok else 'different'}{'  (built on this word)' if n < 3 else ''}")
    print(f"  of the 7 copied words the rules were not built on: {right} come out as the leaf has them")
    print()
    pages = label_pages.read()
    for name in ("f66r", "f57v"):
        words = ["".join(w) for line in pages[name].lines for w in line.words]
        ends = Counter()
        for w in words:
            for ending in ("eedy", "edy", "eey", "ey"):
                if w.endswith(ending):
                    ends[ending] += 1
                    break
        letters = Counter(g for w in words for g in GLYPHS.findall(w) if g in ("f", "p", "cfh", "cph"))
        print(f"{name}: {len(words)} words; endings {dict(ends)}; gallows {dict(letters)}")
    leaf_words = {w for _, _, _, words in wheel.leaf_lines() for w in words}
    ring_words = {i["text"] for ring in (wheel.RING1, wheel.RING3, wheel.RING4) for i in ring if i["kind"] == "word"}
    print("words the leaf and the rings share letter for letter:", sorted(leaf_words & ring_words))


if __name__ == "__main__":
    main()
