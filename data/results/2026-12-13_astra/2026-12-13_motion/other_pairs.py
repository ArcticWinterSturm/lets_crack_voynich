"""Re-use each spelling of the input on other adjacent duplicates."""

from collections import Counter
from itertools import pairwise

from both import copies
from cuts import fragments
from same_input import Discs, Quarter, cut, layout, paths


def main():
    c = Counter(
        a
        for l, s in fragments()
        if not l.startswith("f108v.")
        for a, b in pairwise(s)
        if a == b and a not in ("qokeedy", "qokeey")
    )
    rings = layout(Discs.drawn(), cut.SIGN, True)
    print(len(c), sum(c.values()), flush=True)
    for shift in range(68):
        r = Quarter(rings, shift, False, "either")
        walk = paths(rings, shift, "either", r.start, "|".join(c))
        good = [w for w in c if next(copies(walk, w, r.start, 2), None)]
        print(shift, len(good), sum(c[w] for w in good), flush=True)


if __name__ == "__main__":
    main()
