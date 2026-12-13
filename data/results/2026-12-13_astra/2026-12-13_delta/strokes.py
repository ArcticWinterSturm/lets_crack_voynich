"""Check an optional missing i conditional on page and local context."""

import re
from collections import Counter, defaultdict

import numpy as np
from mirror import fragments
from scipy.stats import binomtest, hypergeom


def observations():
    for l, words in fragments():
        page = l.split(".")[0]
        x = "".join(words)
        for hit in re.finditer("ai{1,2}n", x):
            i, j = hit.span()
            if i and j < len(x):
                yield page, x[i - 1], x[j], x[max(0, i - 3) : i], int(j - i == 4)


def compare(obs, classes, group, pair):
    strata = defaultdict(Counter)
    for row in obs:
        k = classes(row)
        if k in pair:
            strata[group(row)][k, row[-1]] += 1
    dist = np.ones(1)
    tot = Counter()
    observed = 0
    expected = 0
    n = 0
    by_page = Counter()
    for key, v in strata.items():
        a, b, c, d = [v[q, t] for q in pair for t in (1, 0)]
        if min(a + b, c + d, a + c, b + d) == 0:
            continue
        n += 1
        tot.update(v)
        observed += a
        by_page[key if isinstance(key, str) else key[0]] += (a * d - b * c) / (a + b + c + d)
        expected += (a + b) * (a + c) / (a + b + c + d)
        dist = np.convolve(dist, hypergeom.pmf(np.arange(min(a + b, a + c) + 1), a + b + c + d, a + b, a + c))
    pos = sum(v > 1e-8 for v in by_page.values())
    neg = sum(v < -1e-8 for v in by_page.values())
    print(pos, neg, binomtest(pos, pos + neg).pvalue)
    print(
        pair, n, tot, observed, round(expected, 2), min(1, 2 * min(dist[: observed + 1].sum(), dist[observed:].sum()))
    )


def main():
    obs = list(observations())
    print(len(obs), Counter((x, t) for l, x, y, p, t in obs).most_common(14))
    for pair in [("d", "k"), ("d", "t"), ("k", "t")]:
        compare(obs, lambda v: v[1], lambda v: v[0], pair)
        compare(obs, lambda v: v[1], lambda v: (v[0], v[2]), pair)
    for pair in [("qok", "qot"), ("qok", "dok"), ("qok", "lok"), ("qok", "hok")]:
        compare(obs, lambda v: v[3], lambda v: v[0], pair)
    for pair in [("q", "o"), ("q", "d"), ("o", "d")]:
        compare(obs, lambda v: v[2], lambda v: (v[0], v[1]), pair)


if __name__ == "__main__":
    main()
