"""Does q follow sh more than ch for the same intervening text? No spaces used."""

import re
from collections import Counter, defaultdict

import numpy as np
from mirror import fragments
from scipy.stats import binomtest

TAILS = ("edy", "ey", "eol", "ol", "y", "eey")


def samples(rows):
    for l, row in rows:
        x = "".join(row)
        for m in re.finditer(r"([cs])h(edy|ey|eol|ol|y|eey)(?=.)", x):
            i, j = m.span()
            yield l.split(".")[0], m[2], x[max(0, i - 2) : i], m[1] == "s", x[j] == "q"


def test(data, depth):
    cells = defaultdict(Counter)
    for page, tail, before, sh, q in data:
        if len(before) < depth:
            continue
        cells[page, tail, before[-depth:] if depth else ""][sh, q] += 1
    pages = Counter()
    observed = 0
    expected = 0
    totals = Counter()
    control = np.zeros(9999, dtype=int)
    rng = np.random.default_rng(4137)
    for (page, tail, before), v in cells.items():
        a, b, c, d = [v[s, q] for s in (True, False) for q in (True, False)]
        if min(a + b, c + d) == 0:
            continue
        totals.update(v)
        exp = (a + b) * (a + c) / (a + b + c + d)
        observed += a
        expected += exp
        pages[page] += a - exp
        control += rng.hypergeometric(a + c, b + d, a + b, len(control))
    pos = sum(v > 1e-8 for v in pages.values())
    neg = sum(v < -1e-8 for v in pages.values())
    print(
        depth,
        [totals[s, q] for s in (True, False) for q in (True, False)],
        observed,
        round(expected, 2),
        int(sum(control >= observed)),
        pos,
        neg,
        round(float(binomtest(pos, pos + neg).pvalue), 6) if pos + neg else None,
    )


if __name__ == "__main__":
    data = list(samples(fragments()))
    for t in ("all", *TAILS):
        print(t)
        sel = [x for x in data if t == "all" or x[1] == t]
        for depth in (0, 1, 2):
            test(sel, depth)
