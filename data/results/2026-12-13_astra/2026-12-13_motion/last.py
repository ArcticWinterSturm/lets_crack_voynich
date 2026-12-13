"""Outer pointer at last spoke. The initial setting can differ by one slot."""

from functools import lru_cache

from motion import Discs, distance, measured, signature, vocabulary


class Last:
    def __init__(self, layout):
        self.r = layout
        self.moves = lru_cache(maxsize=16384)(self.moves)

    def moves(self, delta, prev, first, tie):
        out = []
        for p in range(68):
            a, b = distance(0, p), distance(delta, p)
            ring = tie if a == b else (3 if a > b else 4)
            offset = 0 if ring == 3 else delta
            outer = self.r[1][(p - prev) % 68][0]
            inner = self.r[ring][(p - offset) % 68][bool(outer)]
            w = outer + inner
            if w and w.startswith(first) and "@" not in w:
                out.append((p, w, ring))
        return out

    def trace(self, x, tie, initial, delta=0):
        def walk(a, b, last, i, ps, steps):
            if i == len(x):
                yield (a, b, ps, steps)
                return
            for rel, w, k in self.moves((b - a) % 68, (last - a) % 68, x[i], tie):
                if not x.startswith(w, i):
                    continue
                p = (a + rel) % 68
                c, d = (p, b) if k == 3 else (a, p)
                yield from walk(c, d, p, i + len(w), ps + (p,), steps + ((w, k),))

        yield from walk(0, delta, initial, 0, (), ())


def final(t):
    return signature(t) + ((t[2][-1] - t[0]) % 68,)


def sweep(m, pairs, offsets):
    for tie in (3, 4):
        for short_start, long_start in offsets:
            hit = {}
            both = 0
            shared = 0
            for x in pairs:
                a = list(m.trace(x, tie, short_start))
                if not a:
                    continue
                b = list(m.trace("qo" + x, tie, long_start))
                if not b:
                    continue
                both += 1

                def norm(t):
                    return bytes((p - t[2][0]) % 17 for p in t[2])

                shared += int(not set(map(norm, a)).isdisjoint(map(norm, b)))
                left = {final(t): t for t in a}
                for path in b:
                    if final(path) in left:
                        hit[x] = left[final(path)], path
                        break
            print(tie, short_start, long_start, both, shared, len(hit), list(hit)[:20], flush=True)
            ts = [x for x in hit if x.startswith("t")]
            if ts:
                print("example", ts[0], hit[ts[0]])


if __name__ == "__main__":
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words)
    sweep(Last(measured(Discs.drawn())), pairs, [(0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)])
