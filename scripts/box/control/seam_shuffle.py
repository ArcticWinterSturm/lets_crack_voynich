"""
The null that keeps the seam: words shuffled within a page among words of the same first and last glyph
(seam_shuffle; the null the voynich skill prescribes). Taken verbatim from order_beyond_seam.py (archived) in phase
1b of the refactor.
"""

from __future__ import annotations

import random
from collections import defaultdict

Page = list[list[tuple[str, ...]]]


def seam_shuffle(pages: Page, rng: random.Random) -> Page:
    out = []
    for page in pages:
        pools = defaultdict(list)
        for line in page:
            for word in line:
                pools[word[0], word[-1]].append(word)
        for pool in pools.values():
            rng.shuffle(pool)
        out.append([[pools[word[0], word[-1]].pop() for word in line] for line in page])
    return out
