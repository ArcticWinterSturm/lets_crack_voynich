"""Can the two surviving settings distinguish other adjacent repeats?"""

import sys
from collections import Counter
from itertools import pairwise
from math import log2

import numpy as np
from phase_order import Discs, cut, fragments, layout
from triples import cases
from two import solve


def data():
    rows = list(fragments())
    held = {w for _, w, _, _ in cases()} | {"qokeey"}
    c = Counter(w for l, s in rows for w in s if w not in held)
    doubles = Counter(a for l, s in rows for a, b in pairwise(s) if a == b and a not in held)
    vocab = [w for w in c if c[w] >= 2]
    return c, doubles, vocab


def match(c, doubles, vocab):
    pairs = []
    for w in sorted(doubles, key=lambda x: (-c[x], x)):
        options = [
            x
            for x in vocab
            if x not in doubles
            and x not in {b for a, b in pairs}
            and len(x) == len(w)
            and x[-1] == w[-1]
            and 0.5 * c[w] <= c[x] <= 2 * c[w]
        ]
        if options:
            pairs.append((w, min(options, key=lambda x: (abs(log2(c[x] / c[w])), x))))
    return pairs


def main():
    c, doubles, vocab = data()
    pairs = match(c, doubles, vocab)
    test = list(dict.fromkeys([*doubles, *[v for u, v in pairs]]))
    print("types events pairs", len(doubles), sum(doubles.values()), len(pairs), flush=True)
    rings = layout(Discs.drawn(), cut.UNIT, True)
    qs = [(w, n) for w in test for n in (1, 2)]
    for setting in (2, 1):
        for a, b, *values in solve(sys.argv[1], rings, qs, setting):
            scores = dict(zip(test, np.array(values).reshape(-1, 2)))
            hits = sum(scores[w][1] for w in doubles)
            weighted = sum(scores[w][1] * n for w, n in doubles.items())
            matched = Counter((scores[w][1], scores[x][1]) for w, x in pairs)
            eligible = Counter((scores[w][1], scores[x][1]) for w, x in pairs if scores[w][0] and scores[x][0])
            print(
                a,
                b,
                hits,
                weighted,
                matched[1, 0],
                matched[0, 1],
                sum(eligible.values()),
                eligible[1, 0],
                eligible[0, 1],
                flush=True,
            )


if __name__ == "__main__":
    main()
