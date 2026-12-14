"""Check an input-step constraint across the available cuts of the same rings."""

import re
from collections import Counter, defaultdict
from itertools import product

from estep import graph, original, paths
from plain import Discs, cut, layout

D = Discs.drawn()


def slots(atom, runs, whole):
    rings = layout(D, atom, runs)
    if whole:
        outer = D.standing(0, "drawn")
        items = cut.ring_atoms(1, atom)
        for i in range(68):
            hit = outer.on_spoke(i)[1]
            if hit:
                rings[1][i] = ("".join(a.text for a in items[hit.item]), "")
    return rings


def arcs(rings, offsets=(13, 32)):
    out = defaultdict(list)
    for s in range(136):
        gap, last = divmod(s, 2)
        for d in range(68):
            p = (gap * last + d) % 68
            h = rings[1][(d - offsets[last]) % 68][0]
            for k in (0, 1):
                w = h + rings[3 + k][(p - k * gap) % 68][int(bool(h))]
                if w and "@" not in w:
                    t = 2 * (p if k else (gap - p) % 68) + k
                    out[s].append((s, t, d, w, None))
    return out


def force(edge):
    s, t, d, w, _ = edge
    return s % 2 == t % 2 == 1 and d == 11 and w == "e"


def evaluate(g, x):
    good = 0
    bad = 0
    example = None
    for p in paths(g, x):
        if force(p[-1]) and len(p) > 1:
            good += 1
        else:
            bad += 1
            if example is None or len(example) > len(p):
                example = p
    if example is not None:
        example = [(s, t, d, w) for s, t, d, w, m in example]
    return good, bad, example


def certificate(r):
    # Overapproximate every possible single move for arbitrary offsets.
    pool = {(h + pair[int(bool(h))], k, i, h) for h, _ in r[1]
            for k in (3, 4) for i, pair in enumerate(r[k])
            if "@" not in h + pair[int(bool(h))]}
    assert {(w,k,i,h) for w,k,i,h in pool if w.startswith("e")} == {("e",4,11,"")}
    assert all(k == 4 for w,k,i,h in pool if w.endswith(("te","oe")))
    assert all("oee" not in w for w,k,i,h in pool)
    assert all((w,k) == ("otee",4) for w,k,i,h in pool if "tee" in w)
    # Construct o|e|e and t|e|e. From last ring 3 choose a blank
    # head and a gap that places the first spoke over o or t on ring 4.
    blank = [i for i,(h,_) in enumerate(r[1]) if not h]
    allowed = sorted((11-i) % 68 for i in blank)
    count = 0
    for a,b in product(range(68), repeat=2):
        if b not in allowed:
            continue
        p = (a + blank[0]) % 68
        for index, expected in ((28, "oee"), (31, "tee")):
            gap = (p - index) % 68
            pos = [0,gap]
            last = 0
            msg = ""
            for step in (p,11,11):
                prev = pos[last]
                t = (prev + step) % 68
                h = r[1][(t-prev-(a,b)[last]) % 68][0]
                msg += h + r[4][(t-pos[1]) % 68][int(bool(h))]
                last = 1
                pos[1] = t
            assert msg == expected
        count += 1
    return tuple(allowed), count


def lower_bound():
    counts = Counter()
    for ref, w in original():
        for hit in re.finditer("[to]ee+", w):
            i = hit.start()
            n = len(hit[0]) - 2
            if w[i] == "o":
                counts["o"] += n
            elif i and w[i-1] != "o":
                counts["t after known non-o"] += n
            else:
                counts["unknown or o before t"] += n-1
                counts["released"] += 1
    print("robust steps", sorted(counts.items()), "total", sum(counts.values()) - counts["released"])


def main():
    seen = {}
    n = 0
    certificates = set()
    for atom, runs, whole in product(cut.ATOMS, (False, True), (False, True)):
        r = slots(atom, runs, whole)
        certificates.add(certificate(r))
        q_heads = [(i, h) for i, (h, _) in enumerate(r[1]) if "q" in h]
        assert all("q" not in a+b for k in (3,4) for a,b in r[k])
        if whole:
            assert all(h == "qokar" for _, h in q_heads)
        print("outer q heads, no inner q", q_heads)
        g = arcs(r)
        if (atom, runs, whole) == (cut.UNIT, False, False):
            a = graph()
            assert all(sorted(e[:4] for e in g[s]) == sorted(e[:4] for e in a[s]) for s in range(136))
        k = tuple(e[:4] for group in g.values() for e in group)
        name = seen.setdefault(k, len(seen))
        print(atom, int(runs), int(whole), "graph", name, "edges", len(k))
        passed = True
        for x in ("tee", "oee", "kee"):
            j, b, ex = evaluate(g, x)
            print(x, j, b, ex)
            if x != "kee":
                passed &= j > 0 and b == 0
        print("free paths qokeey qokeedy", *[sum(1 for _ in paths(g, w)) for w in ("qokeey","qokeedy")])
        n += passed
    assert len(certificates) == 1
    print("allowed ring 4 offsets and passing offset pairs out of 4624", next(iter(certificates)))
    lower_bound()
    print("different graphs", len(seen), "conventions passing", n, "of 12")


if __name__ == "__main__":
    main()
