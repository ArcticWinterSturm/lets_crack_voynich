"""
Which form of the corpus gives the pair counts the report names (circles and rays without f57v: 2118 pairs;
after -y before a tall sign 359 pairs), and what the wheel looks like as items. A look before counting.
"""

from __future__ import annotations

import lib
import corpus
import metrics
from collections import Counter


def main() -> None:
    rings = lib.wheel()
    for name, items in rings.items():
        print(name, len(items), "items;", sum(not item.mark for item in items), "words;", " ".join(("[" + item.text + "]") if item.mark else item.text for item in items))

    print("\ncircles and rays without f57v: pairs of neighbouring words (both longer than one glyph) by stack")
    for stack, layers in metrics.LAYERS.items():
        for merged in (False, True):
            used = layers + (("merged",) if merged else ())
            try:
                found = lib.locus_lines("CR", used)
            except ValueError as error:
                print(f"  {stack:9} merged={merged}: {error}")
                continue

            starts = lib.table(list(found.values()))
            words = sum(len(line) for line in found.values())
            after_y = sum(sum(c.values()) for (last, first), c in starts.items() if last == "y" and first in ("k", "t", "p", "f"))
            print(f"  {stack:9} merged={merged!s:5}: loci {len(found):4}  words {words:5}  pairs {lib.pairs_in(starts):5}  after -y before tall {after_y}")
    for stack in ("written", "clean"):
        for kinds in ("C", "R"):
            found = lib.locus_lines(kinds, metrics.LAYERS[stack] + ("merged",))
            print(f"  {stack} kind {kinds}: loci {len(found)}, pairs {lib.pairs_in(lib.table(list(found.values())))}")
    raw = lib.locus_lines("CR", ())
    print("  no layers at all: loci", len(raw), "pairs", lib.pairs_in(lib.table(list(raw.values()))))
    hands = Counter()
    for token in corpus.tokens():
        if token.kind in "CR" and token.page != "f57v":
            hands[token.hand, token.kind, token.picture] += 1
    print("  rows of the table by hand, kind, picture:", dict(hands))


if __name__ == "__main__":
    main()
