"""Look for a simultaneous input assignment to repeated groups on f83r."""

from collections import Counter, defaultdict
from functools import lru_cache

from opposite_local import Discs, Split, cut, fragments, layout
from seam_crib import close, signature

ALL = (1 << 17) - 1


def rot(bits, n):
    n %= 17
    return ((bits << n) | (bits >> (17 - n))) & ALL


class Chain:
    def __init__(self, r, records, scope=None, cache=None):
        self.r = r
        self.rows = []

        count = Counter(x for words in records for x in words)
        self.shared = {x for x, c in count.items() if c > 1} | {"qekaiin", "qokaiin"}
        if scope is not None:
            self.shared.intersection_update(scope)

        @lru_cache(None)
        def options(x):
            return sorted(
                {
                    (
                        s,
                        t,
                        signature(path) if x in self.shared else (),
                        path[0][0] % 17 if x in self.shared else 0,
                        a % 17,
                    )
                    for s in r.start
                    for path, t, a in r.walk(s, x)
                }
            )

        if cache is None:
            cache = {}
        for x in count:
            if x not in cache:
                cache[x] = options(x)
        for words in records:
            starts = r.start
            row = []
            for w in words:
                seq = [(s, t, shape, p, a, ALL) for s, t, shape, p, a in cache[w] if s in starts]
                starts = {t for _, t, _, _, _, _ in seq}
                row.append((w, seq))
            self.rows.append(row)
        self.visits = 0
        self.priority = ("chey", "qotal")

    def prune(self, rows, domains):
        domains = domains.copy()
        changed = True
        while changed:
            changed = False
            updated = []
            for row in rows:
                forward = []
                before = None
                for w, arcs in row:
                    keep = []
                    after = defaultdict(int)
                    given = domains.get(w)
                    for s, t, shape, p, a, old in arcs:
                        bits = old if before is None else old & before[s]
                        if given is not None:
                            bits &= rot(given.get(shape, 0), -p)
                        if bits:
                            keep.append((s, t, shape, p, a, bits))
                            after[t] |= rot(bits, a)
                        changed |= old != bits
                    if not keep:
                        return None, None
                    forward.append((w, keep))
                    before = after
                right = None
                backward = []
                for w, arcs in reversed(forward):
                    left = defaultdict(int)
                    possible = defaultdict(int)
                    keep = []
                    for s, t, shape, p, a, old in arcs:
                        bits = old if right is None else old & rot(right[t], -a)
                        if bits:
                            keep.append((s, t, shape, p, a, bits))
                            possible[shape] |= rot(bits, p)
                            left[s] |= bits
                        changed |= old != bits
                    if not keep:
                        return None, None
                    if w in self.shared:
                        if w in domains:
                            possible = {
                                shape: b & domains[w].get(shape, 0)
                                for shape, b in possible.items()
                                if b & domains[w].get(shape, 0)
                            }
                            if not possible:
                                return None, None
                        changed |= domains.get(w) != possible
                        domains[w] = possible
                    backward.append((w, keep))
                    right = left
                updated.append(backward[::-1])
            rows = updated
        return rows, domains

    def solve(self, rows, domains):
        self.visits += 1
        if self.visits > 250:
            raise RuntimeError("search limit")
        rows, dom = self.prune(rows, domains)
        if rows is None:
            return None
        remain = [(sum(b.bit_count() for b in choices.values()), w) for w, choices in dom.items()]
        todo = sorted((n, w) for n, w in remain if n > 1)
        if not todo:
            return dom
        _, w = min(todo, key=lambda item: (item[1] not in self.priority, item))
        for shape, bits in sorted(dom[w].items()):
            while bits:
                bit = bits & -bits
                bits -= bit
                ans = self.solve(rows, {**dom, w: {shape: bit}})
                if ans:
                    return ans
        return None


def main():
    book = {loc: w for loc, w in fragments() if loc in {f"f83r.{i}" for i in [1, 2, 3, 4, 6]}}
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    _, pairs = close(r, book["f83r.4"])
    for ids in [(1, 2, 3, 4, 6)]:
        chain = Chain(r, [book[f"f83r.{i}"] for i in ids])
        print(ids, sorted(chain.shared), flush=True)
        for q, k in sorted({(q, k) for ch, q, k in pairs}):
            chs = {ch: 1 for ch, b, i in pairs if (b, i) == (q, k)}
            ans = chain.solve(chain.rows, {"chedy": chs, "qekaiin": {q: 1 << k}})
            print(q, k, "visits", chain.visits, flush=True)
            if ans:
                print(
                    "example",
                    sorted(
                        (w, next(iter(choices)), next(iter(choices.values())).bit_length() - 1)
                        for w, choices in ans.items()
                    ),
                    flush=True,
                )


if __name__ == "__main__":
    main()
