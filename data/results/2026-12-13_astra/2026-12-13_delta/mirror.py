"""A concrete symmetric selection rule, with absolute replay and joined q-window tests."""

from collections import defaultdict
from functools import lru_cache
from itertools import groupby

from delta_lines import Discs, cut, fragments, layout


def disc(d):
    middle = 4 <= d % 17 <= 12
    reverse = 17 <= d < 51
    return 3 + int(middle != reverse)


ZERO = (0, 0, 0)
Q = ("qokeedy", "qokedy", "qokeey")
LINES = ["f108v.40", "f75r.38", "f77r.42"]


class Mirror:
    def __init__(self, runs=True, select=disc):
        self.select = select
        self.rings = layout(Discs.drawn(), cut.UNIT, runs)
        self.edges = defaultdict(list)
        self.walk = lru_cache(12000)(self.walk)
        self.history = {(0, 0): ()}
        queue = [(0, 0)]
        for s in queue:
            for d in range(68):
                end, w = self.step((0, *s), d)
                if not w or "@" in w:
                    continue
                a, b, l = end
                nxt = ((b - a) % 68, (l - a) % 68)
                self.edges[s, w[0]].append((d, w, nxt))
                if nxt not in self.history:
                    self.history[nxt] = self.history[s] + (d,)
                    queue.append(nxt)

    def step(self, state, d):
        a, b, l = state
        p = (l - 52 + d) % 68
        k = self.select(d)
        h = self.rings[1][(p - l) % 68][0]
        w = h + self.rings[k][(p - (a if k == 3 else b)) % 68][int(bool(h))]
        return (p if k == 3 else a, p if k == 4 else b, (p + 52) % 68), w

    def replay(self, moves, start=ZERO):
        out = []
        for d in moves:
            start, w = self.step(start, d)
            assert w and "@" not in w
            out.append(w)
        return start, "".join(out)

    def walk(self, s, x, required=None):
        if not x:
            return ((s, ()),) if not required else ()
        if required == ():
            return ()
        out = []
        for d, w, t in self.edges[s, x[0]]:
            if required and d % 17 != required[0]:
                continue
            if x.startswith(w):
                for v, path in self.walk(t, x[len(w) :], required[1:] if required else None):
                    out.append((v, (d,) + path))
        return tuple(out)

    def trace(self, words, aligned=True, shared=True):
        dp = {(s, ()): () for s in ([(0, 0)] if aligned else self.history)}
        for w, g in groupby(words):
            n = len(list(g))
            for i in range(n):
                nxt = {}
                for (s, stored), path in dp.items():
                    known = dict(stored)
                    for t, z in self.walk(s, w, known.get(w)):
                        keep = known.copy()
                        if (w in Q and shared) or i + 1 < n:
                            keep[w] = tuple(d % 17 for d in z)
                        elif not shared:
                            keep.pop(w, None)
                        nxt.setdefault((t, tuple(sorted(keep.items()))), path + (z,))
                dp = nxt
        return dp


def main():
    rows = dict(fragments())
    for runs in [True, False]:
        r = Mirror(runs)
        for aligned in [True, False]:
            common = None
            for l in LINES:
                dp = r.trace(rows[l], aligned)
                keys = {dict(k)[Q[0]] for t, k in dp}
                common = keys if common is None else common & keys
                print(runs, aligned, l, len(dp), len(keys), sorted(keys)[:3], flush=True)
                if dp and aligned:
                    for (_, keys), z in dp.items():
                        assert r.replay(sum(z, ()))[1] == "".join(rows[l])
            print("common", common, flush=True)


if __name__ == "__main__":
    main()
