"""Audit the selected following a without requiring intervening spaces."""

import re
from collections import Counter, defaultdict
from itertools import groupby, pairwise

import numpy as np
from initial_units import read
from scipy.stats import hypergeom


def joined(rows):
    for key, line in groupby(rows, lambda r: (r["page"], r["locus"], r["part"])):
        words = []
        for r in line:
            if r["noise"] != "-":
                if words:
                    yield key, words
                words = []
            else:
                words.append(r["written"])
        if words:
            yield key, words


def hits(rows):
    for (p, l, part), words in joined(rows):
        x = "".join(words)
        end = 0
        prefix = {}
        for w in words:
            end += len(w)
            prefix[end] = w
        for match in re.finditer(r"a(i{1,2})n(?=.)", x):
            i, j = match.span()
            token = prefix.get(j, "")
            head = token[: -len(match[0])] if token.endswith(match[0]) else None
            yield p, l, x[:i], len(match[1]) == 1, x[j:], head


def compare(obs, depth, exclude="", group=None):
    cells = defaultdict(Counter)
    examples = defaultdict(list)
    for p, l, left, short, right, head in obs:
        if group is not None and not group(p, head):
            continue
        if exclude and right.startswith(exclude):
            continue
        if depth is None:
            if head is None:
                continue
            before = head
        else:
            if len(left) < depth:
                continue
            before = left[-depth:] if depth else ""
        cells[p, before][short, right.startswith("a")] += 1
        examples[p, before].append((l, left[-4:] + ("ain" if short else "aiin") + right[:4]))
    pages = Counter()
    total = Counter()
    dist = np.ones(1)
    witnesses = []
    for (p, before), v in cells.items():
        a, b, c, d = [v[s, q] for s in (True, False) for q in (True, False)]
        if min(a + b, c + d) == 0:
            continue
        total.update(v)
        pages[p] += (a * d - b * c) / (a + b + c + d)
        if a * d and not b * c and len(examples[p, before]) == 2:
            witnesses.append((p, examples[p, before]))
        if a + c:
            dist = np.convolve(dist, hypergeom.pmf(np.arange(min(a + c, a + b) + 1), a + b + c + d, a + c, a + b))
    assert np.isclose(dist.sum(), 1)
    print(
        depth,
        exclude or "-",
        [total[s, q] for s in (True, False) for q in (True, False)],
        sum(v > 1e-8 for v in pages.values()),
        sum(v < -1e-8 for v in pages.values()),
        f"{sum(dist[total[True,True]:]):.5g}",
    )
    if depth == 3 and not exclude:
        print(witnesses[:4])


def firm_pairs(rows, middle):
    for a, b in pairwise(rows):
        if a["after"] != "." or a["noise"] != "-" or b["noise"] != "-":
            continue
        if any(a[k] != b[k] for k in ("page", "locus", "part")):
            continue
        if middle and (a["part_place"] == "1" or b["part_place"] == b["part_length"]):
            continue
        m = re.fullmatch(r"(.*?)a(i{1,2})n", a["written"])
        if m:
            yield a["page"], a["locus"], "", len(m[2]) == 1, b["written"], m[1]


def main():
    rows = read()
    obs = list(hits(rows))
    for exclude in ("", "ai"):
        for depth in (None, 0, 1, 2, 3, 4, 5):
            compare(obs, depth, exclude)
    for middle in (False, True):
        print("firm gaps, interior", middle)
        v = list(firm_pairs(rows, middle))
        compare(v, None)
        compare(v, None, "ai")
    for h in "123":
        pages = {r["page"] for r in rows if r["hand"] == h}
        print("hand", h)
        compare(obs, None, group=lambda p, a, pages=pages: p in pages)
    for g in ("d", "", "ok", "qok", "ot", "s"):
        print("stem", repr(g))
        compare(obs, None, group=lambda p, a, g=g: a == g)


if __name__ == "__main__":
    main()
