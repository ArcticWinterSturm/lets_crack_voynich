"""Outer ring travelling with one pointer. Factor out common rotation."""

import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-13_counts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "2026-12-13_qo"))
from qo import distance
from slots import Discs, measured, vocabulary


class Motion:
    def __init__(self, layout, mode):
        self.layout = layout
        self.mode = mode
        self.edges = lru_cache(maxsize=16384)(self.edges)

    def edges(self, gap, first, preference):
        # work in the frame of pointer 3, with pointer 4 at gap
        out = []
        for p in range(68):
            d3, d4 = distance(0, p), distance(gap, p)
            ring = preference if d3 == d4 else (3 if d3 > d4 else 4)
            moved = 0 if ring == 3 else gap
            still = gap - moved
            other = {"third": 0, "fourth": gap, "active": moved, "idle": still}[self.mode]
            outer = self.layout[1][(p - other) % 68][0]
            inner = self.layout[ring][(p - moved) % 68][bool(outer)]
            w = outer + inner
            if w.startswith(first) and "@" not in w:
                out.append((w, p, ring))
        return out

    def trace(self, x, tie):
        def walk(a, b, i, ps, steps):
            if i == len(x):
                yield a, b, ps, steps
                return
            for w, relative, k in self.edges((b - a) % 68, x[i], tie):
                if not x.startswith(w, i):
                    continue
                p = (a + relative) % 68
                c, d = (p, b) if k == 3 else (a, p)
                yield from walk(c, d, i + len(w), ps + (p,), steps + ((w, k),))

        yield from walk(0, 0, 0, (), ())


def signature(path):
    a, b, p, _ = path
    return ((b - a) % 68, bytes((i - a) % 17 for i in p))


def matches(m, x, tie):
    short = {signature(t): t for t in m.trace(x, tie)}
    if not short:
        return False, None
    both = False
    for t in m.trace("qo" + x, tie):
        both = True
        v = short.get(signature(t))
        if v:
            return True, (v, t)
    return both, None


def main():
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words)
    layout = measured(Discs.drawn())
    for name in ("third", "fourth", "active", "idle"):
        m = Motion(layout, name)
        for tie in (3, 4):
            good = []
            both = 0
            for x in pairs:
                written, hit = matches(m, x, tie)
                both += written
                if hit:
                    good.append(x)
                    if x in ("tol", "taiin", "tar", "kol"):
                        print(x, hit)
            print(name, tie, both, len(good), good[:30], flush=True)


if __name__ == "__main__":
    main()
