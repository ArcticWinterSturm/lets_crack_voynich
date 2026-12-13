"""Find other repeat-bearing fragments admitting complete word-aligned decoding."""

from collections import Counter
from itertools import groupby

from decode import Discs, Split, candidates, cut, emit, layout
from split import fragments


def rows(r):
    for l, s in fragments():
        if len(s) < 4 or l in ("f108v.40", "f86v3.3"):
            continue
        runs = [(w, len(list(g))) for w, g in groupby(s)]
        if len(runs) == len(s):
            continue
        states = {(0, 0): 1}
        for w, n in runs:
            nxt = Counter()
            for st, count in states.items():
                for z in candidates(r, st, w, n):
                    t, _out = emit(r, (0, *st), [(p, k) for p, v, k in z])
                    a, b, outer = t
                    nxt[(b - a) % 68, (outer - a) % 68] += count
            states = nxt
            if not states:
                break
        if states:
            yield l, s, sum(states.values())


if __name__ == "__main__":
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    for l, s, n in rows(r):
        print(l, n, *s, flush=True)
