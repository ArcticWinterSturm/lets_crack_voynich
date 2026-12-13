"""Treat a complete benched gallows as a visible record of an empty wheel step."""

import re
from collections import Counter, defaultdict
from functools import lru_cache

from flanks import borders
from mirror import fragments
from shared import KEYS, machine

pattern = re.compile("c[ktpf]h")


def gap_edges(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}
    moves = defaultdict(list)
    for s in r.history:
        for d in range(68):
            (a, b, l), piece = r.step((0, *s), d)
            if piece:
                continue
            u = ((b - a) % 68, (l - a) % 68)
            if u in ids:
                moves[d].append((ids[s], ids[u]))
    return moves


def contexts(rows, width):
    for l, row in rows:
        marked = " ".join(row)
        for hit in pattern.finditer(marked):
            a = marked[: hit.start()]
            b = marked[hit.end() :]
            group = (l.split(".")[0], a.endswith(" ") or not a, b.startswith(" ") or not b)
            if width:
                left = pattern.split(a)[-1].replace(" ", "")[-width:]
                right = pattern.split(b)[0].replace(" ", "")[:width]
            else:
                left = pattern.split(a.split(" ")[-1])[-1]
                right = pattern.split(b.split(" ")[0])[0]
            yield group, hit[0], left, right


def evaluate(r, rows, width):
    gaps = gap_edges(r)
    if width:
        left, reverse = borders(r)

        def right(x):
            return reverse(x[::-1])

    else:
        from shared import sets

        ends, _ = sets(r)

        def left(x):
            return ends(x)[1]

        def right(x):
            return ends(x)[0]

    @lru_cache(None)
    def candidates(a, b):
        pre = left(a)
        post = right(b)
        if not pre or not post:
            return None
        return frozenset(d for d, edges in gaps.items() if any(i & pre and j & post for i, j in edges))

    for group, w, a, b in contexts(rows, width):
        ds = candidates(a, b)
        if ds is not None:
            yield group, w, ds, bool(left(a) & right(b))


def main():
    rows = list(fragments())
    print(Counter(w for group, w, a, b in contexts(rows, 0)))
    for k in KEYS:
        r = machine(k)
        for width in [0, 3, 6]:
            results = list(evaluate(r, rows, width))
            print(
                k,
                width,
                len(results),
                sum(same for _, _, d, same in results),
                sum(bool(d) for _, _, d, same in results),
                sum(not same and bool(d) for _, _, d, same in results),
                sum(same and not d for _, _, d, same in results),
                flush=True,
            )
            if width == 3:
                for w in ("ckh", "cth", "cph", "cfh"):
                    sets_ = [d for _, x, d, same in results if x == w]
                    c = Counter(v for d in sets_ for v in d)
                    print(w, len(sets_), sum(map(bool, sets_)), c.most_common(4), c[24], flush=True)


if __name__ == "__main__":
    main()
