"""Independent check in absolute coordinates of the two remaining split offsets."""

from collections import defaultdict, deque

from both import copies
from context import Reader
from phase_order import Discs, cut, fragments, layout
from triples import cases


class Split(Reader):
    def __init__(self, rings, offsets):
        self.start = {(0, 0)}
        queue = deque(self.start)
        self.edges = defaultdict(list)
        self.options = defaultdict(list)
        while queue:
            s = queue.popleft()
            g, l = s
            for p in range(68):
                h = rings[1][(p - l) % 68][0]
                for k, old in [(3, 0), (4, g)]:
                    w = h + rings[k][(p - old) % 68][int(bool(h))]
                    if not w or "@" in w:
                        continue
                    a, b = (p, g) if k == 3 else (0, p)
                    t = ((b - a) % 68, (p + offsets[k - 3] - a) % 68)
                    self.edges[s, w[0]].append((w, t))
                    self.options[s, w[0]].append((w, t, p, a, k))
                    if t not in self.start:
                        queue.append(t)
                        self.start.add(t)
        self.rings = rings
        self.offsets = offsets

    def walk(self, s, x, origin=0, required=None):
        if not x:
            if not required:
                yield (), s, origin
            return
        if required == ():
            return
        for w, t, p, a, k in self.options[s, x[0]]:
            absolute = (p + origin) % 68
            if required and absolute % 17 != required[0]:
                continue
            if x.startswith(w):
                for rest, u, b in self.walk(t, x[len(w) :], (origin + a) % 68, required[1:] if required else None):
                    yield ((absolute, w, k),) + rest, u, b

    def verify(self, s, t, series):
        a, b, l = 0, *s
        keys = []
        for steps in series:
            keys.append(tuple(p % 17 for p, w, k in steps))
            for p, w, k in steps:
                h = self.rings[1][(p - l) % 68][0]
                z = self.rings[k][(p - (a if k == 3 else b)) % 68][int(bool(h))]
                assert h + z == w
                if k == 3:
                    a = p
                else:
                    b = p
                l = (p + self.offsets[k - 3]) % 68
        assert len(set(keys)) == 1 and ((b - a) % 68, (l - a) % 68) == t

    def repeat(self, word, n, starts):
        ends = set()
        for s, t, series in copies(self.walk, word, starts, n):
            self.verify(s, t, series)
            ends.add(t)
        return ends


def main():
    rings = layout(Discs.drawn(), cut.UNIT, True)
    rows = list(fragments())
    for pair in [(43, 52), (46, 52)]:
        r = Split(rings, pair)
        print(pair)
        for l, w, a, b in cases():
            ends = r.repeat(w, 3, r.start)
            left = r.run("".join(a), r.start)
            right = r.run("".join(b), r.repeat(w, 3, left))
            print(l, w, len(ends), len(right), bool(r.run("".join(a) + w * 3 + "".join(b), r.start)))
        s = next(s for l, s in rows if l == "f108v.40")
        states = r.start
        counts = []
        for x, n in [("".join(s[:2]), 1), (s[2], 3), (s[5], 1), (s[6], 2), ("".join(s[8:]), 1)]:
            states = r.run(x, states) if n == 1 else r.repeat(x, n, states)
            counts.append(len(states))
        print("f108v.40", counts, "unrestricted", len(r.run("".join(s), r.start)))


if __name__ == "__main__":
    main()
