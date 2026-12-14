"""Compare switch and other sites at fixed per-page k/t counts and association."""

import csv
from collections import Counter, defaultdict
from itertools import combinations
from math import comb

import numpy as np
from following import extract


def weights(n, u, v):
    """Count assignments of v target t signs to n sites, u with a later t."""
    return {i: comb(u, i) * comb(n - u, v - i) for i in range(max(0, u + v - n), min(u, v) + 1)}


def table(rows, flag):
    part = [r for r in rows if r[4] == flag]
    return (
        len(part),
        sum(r[5][6] == "t" for r in part),
        sum(r[-1] for r in part),
        sum(r[-1] for r in part if r[5][6] == "t"),
    )


def null(s, o):
    k = s[3] + o[3]
    b = weights(*o[:3])
    return {i: w * b[k - i] for i, w in weights(*s[:3]).items() if k - i in b}


def validate():
    checked = 0
    for n in range(1, 5):
        for m in range(1, 5):
            for u in range(n + 1):
                for v in range(m + 1):
                    by = defaultdict(Counter)
                    for a in range(n + 1):
                        for b in range(m + 1):
                            for x in combinations(range(n), a):
                                for y in combinations(range(m), b):
                                    i = sum(z < u for z in x)
                                    j = sum(z < v for z in y)
                                    by[a, b, i + j][i] += 1
                    for (a, b, t), counts in by.items():
                        assert counts == null((n, u, a, t), (m, v, b, 0))
                        checked += 1
    print("enumerated", checked, "margin and overlap combinations")


def analyse(data, label, contrast=False):
    pages = defaultdict(list)
    for r in data:
        pages[r[1]].append(r)
    law = np.array([1.0])
    low = 0
    observed = 0
    informative = []
    shared = 0
    for page, rows in sorted(pages.items()):
        s, o = table(rows, True), table(rows, False)
        shared += int(min(s[0], o[0]) > 0)
        w = null(s, o)
        if len(w) <= 1:
            continue
        informative.append(page)
        sign = -1 if contrast and rows[0][2] == 1 else 1
        lo, hi = sorted([sign * min(w), sign * max(w)])
        z = np.array([w[sign * i] for i in range(lo, hi + 1)], dtype=float)
        law = np.convolve(law, z / z.sum())
        observed += sign * s[3]
        low += lo
        if label == "all":
            print("page", page, rows[0][3], rows[0][2], "switch", *s, "other", *o, "range", lo, hi)
    x = np.arange(len(law)) + low
    mean = law @ x
    assert abs(law.sum() - 1) < 1e-10
    p = law[np.abs(x - mean) >= abs(observed - mean) - 1e-10].sum()
    print(
        label,
        "sites",
        len(data),
        "pages",
        len(pages),
        "shared",
        shared,
        "informative",
        len(informative),
        "sites on informative pages",
        sum(len(pages[k]) for k in informative),
        "observed",
        observed,
        "expected",
        round(float(mean), 5),
        "two-sided",
        round(float(p), 7),
    )
    if label == "all":
        # At fixed margins and pooled TT, a common switch/other odds ratio
        # multiplier lambda tilts the entire distribution by lambda ** x.
        tails = np.array([law[np.abs(x - mean) >= abs(k - mean) - 1e-10].sum() for k in x])
        for multiplier in (1 / 3, 0.5, 1.0, 2.0, 3.0):
            alt = law * multiplier ** (x - x.min())
            alt /= alt.sum()
            print(
                "multiplier",
                round(multiplier, 6),
                "probability of two-sided p <= 0.05",
                round(float(alt[tails <= 0.05].sum()), 7),
            )
    return set(informative)


def main():
    validate()
    data = [r for r in extract() if r[2] < 2 and r[5][6] in ("k", "t")]
    informative = analyse(data, "all")
    hand = [r for r in data if r[3] == "3"]
    analyse(hand, "hand3-contrast", True)
    with open("corpus/tokens.tsv") as src:
        qi = {t["page"]: t["quire"] for t in csv.DictReader(src, delimiter="\t")}
    analyse([r for r in hand if qi[r[1]] == "T"], "hand3-T-contrast", True)
    for fold in (0, 1):
        part = [r for r in hand if r[2] == fold]
        print("hand3", fold, "quire counts", sorted(Counter(qi[r[1]] for r in part).items()))
        for mode, subset in [("all", part), ("informative", [r for r in part if r[1] in informative])]:
            for sw in (True, False):
                n, u, v, i = table(subset, sw)
                print("hand3", fold, mode, "switch", sw, "later k", v - i, "of", n - u, "later t", i, "of", u)
    first = {}
    for r in data:
        first.setdefault(r[0], r)
    analyse(list(first.values()), "first")
    analyse([r for r in first.values() if r[3] == "3"], "first-hand3-contrast", True)


if __name__ == "__main__":
    main()
