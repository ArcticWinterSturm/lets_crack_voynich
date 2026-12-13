"""Conservative lower bounds on the character edits needed to hide compulsory heads."""

import math
from fractions import Fraction
from itertools import chain

from opposite import Discs, corpus, cut, layout, limits, reference


def bound(pairs, sites, rate):
    return max(0, math.ceil((rate * pairs - sites) / (1 + 2 * rate)))


def visible(s, words, clipped):
    full = sum(s.startswith(w, i) for i in range(len(s)) for w in words)
    partial = clipped and any(s.endswith(w[:i]) for w in words for i in range(1, len(w)))
    return full + int(partial)


def main():
    books = reference()
    rates = [
        Fraction(sum(x[2] for x in books), sum(x[1] for x in books)),
        min(Fraction(x[2], x[1]) for x in books if x[1]),
        min(Fraction(x[4], x[3]) for x in books if x[3]),
    ]
    print("rates", *[float(z) for z in rates])
    words = [z for _, _, z in corpus()]
    device = Discs.drawn()
    tables = [layout(device, cut.UNIT, runs) for runs in [False, True]]
    for mode, samples in [("joined", ["".join(z) for z in words]), ("separate", list(chain.from_iterable(words)))]:
        n = limits(samples, tables, "sal")[1]
        for options in [("sal",), ("shk", "shs"), ("salk", "sals"), ("dk", "ds")]:
            for clipped in [False, True]:
                count = sum(visible(x, options, clipped) for x in samples)
                print(mode, options, "clipped", clipped, n, count, *[bound(n, count, r) for r in rates])


if __name__ == "__main__":
    main()
