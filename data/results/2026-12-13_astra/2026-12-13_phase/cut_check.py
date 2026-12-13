"""Re-run the two-offset screen without finishing runs, then test the next letters."""

import itertools
import sys

from phase_order import Discs, cut, fragments, layout
from same_word import f75, f108, relative
from split import Split
from two import solve


def prefix(r, states, x):
    if not x:
        return bool(states)
    for s in states:
        for w, t in r.edges.get((s, x[0]), ()):
            if w.startswith(x) or (x.startswith(w) and prefix(r, [t], x[len(w) :])):
                return True
    return False


def ends(r, pattern):
    return {t for s in r.start for z, t, _ in r.walk(s, "qokeedy") if relative([z]) == pattern}


def main():
    words = ["chol", "okaiin", "qokedy", "ytaiin", "sheol", "qokeedy"]
    binary = sys.argv[1]
    for finish in [False, True]:
        rings = layout(Discs.drawn(), cut.UNIT, finish)
        d = solve(binary, rings, [(w, 3) for w in words] + [("qokeey", 2)])
        for k in (6, 7):
            good = d[d[:, 2 : k + 2].all(1), :2]
            print(finish, k, len(good), good.tolist()[:12], flush=True)
        for pair in good.tolist():
            r = Split(rings, pair)
            a = f108(r)
            if not a:
                print(pair, "no f108", flush=True)
                continue
            b = f75(r)
            print(pair, "both", sorted(a & b), flush=True)
            for pattern in sorted(a & b):
                states = ends(r, pattern)
                print("states", sorted(states), "che", prefix(r, states, "che"), flush=True)
    locs = [(l, b) for l, s in fragments() for a, b in itertools.pairwise(s) if a == "qokeedy" and b.startswith("che")]
    print("che", len(locs), len({l.split(".")[0] for l, b in locs}))


if __name__ == "__main__":
    main()
