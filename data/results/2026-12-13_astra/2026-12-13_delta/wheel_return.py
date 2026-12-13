"""Verify the absolute return across ytaiin in two folio 86 windows."""

from collections import Counter
from functools import lru_cache

from orientation import KEYS, corpus, machine, normal

FIRST = "f86v5.6"
SECOND = "f86v6.22"
LOOP = (30, 31, 7)
WINDOWS = [
    (FIRST, "ytaiinshdamaraiiin", "ytaiin", ""),
    (SECOND, "tshyqokeedykain", "ytaiin", "chee"),
    ("f115r.14", "eeorcheeoqolkain", "cheeysaiin", "che"),
    ("f107r.11", "heeocheeolqokaiin", "ytain", "yke"),
    ("f112r.31", "rokaiin", "otain", "oteeylched"),
]


def paths(r, a, x, b, whole_start=False):
    # Both n characters force a movement boundary, even when outer ends are free.
    a, x, b = map(normal, (a, x, b))
    assert a.endswith("aiin") and x.endswith("aiin")

    @lru_cache(None)
    def forward(s, i):
        if i == len(a):
            return Counter({s: 1})
        out = Counter()
        for d, w, t in r.edges.get((s, a[i]), []):
            if a.startswith(w, i):
                out.update(forward(t, i + len(w)))
        return out

    @lru_cache(None)
    def finish(s, i):
        if i == len(b):
            return 1
        found = 0
        for d, w, t in r.edges.get((s, b[i]), []):
            if w.startswith(b[i:]):
                found += 1
            elif b.startswith(w, i):
                found += finish(t, i + len(w))
        return found

    begin = Counter()
    for opts in list(r.edges.values()):
        for d, w, t in opts:
            for j in range(1 if whole_start else len(w)):
                if a.startswith(w[j:]):
                    begin.update(forward(t, len(w) - j))
    hits = Counter()
    for s, n in begin.items():
        for t, z in r.walk(s, x):
            count = finish(t, 0)
            if count:
                state, word = r.replay(z, (0, *s))
                assert word == x and tuple((v - state[0]) % 68 for v in state[1:]) == t
                hits[z, state == (0, *s)] += n * count
    return hits


def main():
    rows = list(corpus())
    for k in KEYS:
        r = machine(k)
        assert all(r.replay(LOOP, (0, i, (i + 52) % 68)) == ((0, i, (i + 52) % 68), "ytaiin") for i in range(68))
        print(k)
        common = None
        for loc, left, x, right in WINDOWS:
            full = next("".join(z) for l, first, z in rows if l == loc and left + x + right in "".join(z))
            cases = paths(r, left, x, right)
            print(loc, cases.total(), len(cases), cases.most_common(5))
            if loc in (FIRST, SECOND):
                keys = {tuple(d % 17 for d in z) for z, returned in cases}
                common = keys if common is None else common & keys
                print("inputs", sorted(keys))
                i = full.index(left + x + right) + len(left)
                print("extended", paths(r, full[:i], x, full[i + len(x) :]))
                if loc == FIRST:
                    assert cases == paths(r, left.replace("araiiin", "araiin"), x, right)
        print("common", sorted(common))
        for clip in [True, False]:
            for left in ["tshyqokeedykain", "lshechytshyqokeedykain"]:
                for right in ["chees", "cheestairo"]:
                    print(
                        "clipped start" if clip else "whole start",
                        left,
                        right,
                        paths(r, left, "ytaiin", right, whole_start=not clip),
                    )


if __name__ == "__main__":
    main()
