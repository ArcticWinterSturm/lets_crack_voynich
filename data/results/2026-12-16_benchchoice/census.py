"""Post hoc count only. One gallows anywhere and no other spelling change."""
from collections import Counter, defaultdict

import paired
from choice import source

counts = defaultdict(Counter)
for row in source():
    if row["page"] in ("f57v", "f66r") or "qokeeody qokeody qokeody qokar" in row["real"]:
        continue
    cuts = set() if row["breaks"] == "-" else set(map(int, row["breaks"].split(",")))
    words = row["real"].split()
    for i, word in enumerate(words):
        if i == 0 or i == len(words)-1 or i in cuts or i-1 in cuts:
            continue
        gallows = [s for s in paired.TOK.findall(word) if s in paired.GALLOWS]
        if len(gallows) == 1:
            g = gallows[0]
            key = word.replace(g, g[1]) if len(g) == 3 else word
            counts[row["odd"], row["page"], key][int(len(g) == 3)] += 1

for panel in ("0", "1"):
    for subset in ("I545", "all"):
        mixed = {(page, w): c for (p, page, w), c in counts.items()
                 if panel == p and len(c) == 2 and (subset == "all" or w in ("cheky", "sheky"))}
        print(panel, subset, "pages", len({p for p, w in mixed}), "spellings", len({w for p, w in mixed}),
              "cells", len(mixed), "sites", sum(sum(c.values()) for c in mixed.values()),
              "disjoint pairs at most", sum(min(c.values()) for c in mixed.values()))
