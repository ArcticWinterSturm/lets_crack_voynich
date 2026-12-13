"""One input determines a displacement modulo 17, optionally also the moving ring."""

from collections import defaultdict

from disc_map import ALL, MASK, merge
from split import Discs, Split, cut, layout


class Difference:
    def __init__(self, rings, shift, extra=None, flip=0):
        self.r = Split(rings, (shift, shift))
        self.start = self.r.start
        self.shift = shift
        self.masks = dict(MASK)
        self.edges = defaultdict(list)
        for (s, c), opts in self.r.options.items():
            for w, t, p, _, k in opts:
                diff = (p - s[1] + shift) % 68
                d = diff % 17
                if extra is not None and d == 12:
                    if k != 3 + ((extra >> (diff // 17)) & 1):
                        continue
                    self.masks[d, k] = ALL
                if flip >> (diff // 17) & 1:
                    k = 7 - k
                self.edges[s, c].append((w, t, d, k))

    def paths(self, start, x, required=None):
        def walk(s, i, key, keep):
            if i == len(x):
                if required is None or required == key:
                    yield s, key, keep
                return
            if required is not None and len(key) == len(required):
                return
            for w, t, d, k in self.edges.get((s, x[i]), ()):
                if required is not None and d != required[len(key)]:
                    continue
                if x.startswith(w, i):
                    yield from walk(t, i + len(w), key + (d,), keep & self.masks[d, k])

        yield from walk(start, 0, (), ALL)

    def repeat(self, word, n, starts=None):
        if starts is None:
            starts = self.start
        # A zero mask still permits the path if the choice of ring is free.
        d = {}
        for s in starts:
            for t, key, m in self.paths(s, word):
                d[t, key] = d.get((t, key), 0) | m
        for _ in range(1, n):
            nxt = {}
            for (s, key), mask in d.items():
                for t, _, m in self.paths(s, word, key):
                    nxt[t, key] = nxt.get((t, key), 0) | (mask & m)
            d = nxt
        return d


def main():
    words = ["chol", "okaiin", "qokedy", "ytaiin", "sheol", "qokeedy", "qokeey", "qokchy"]
    for runs in [True, False]:
        rings = layout(Discs.drawn(), cut.UNIT, runs)
        for shift in range(68):
            r = Difference(rings, shift)
            mask = ALL
            counts = []
            for w in words:
                out = r.repeat(w, 3 if w not in ("qokeey", "qokchy") else 2)
                counts.append(len({key for s, key in out}))
                mask &= merge(out)
            print(int(runs), shift, *counts, mask.bit_count(), flush=True)


if __name__ == "__main__":
    main()
