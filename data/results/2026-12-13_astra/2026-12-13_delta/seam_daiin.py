"""Enumerate daiin strings independently, anchoring on the three movements of qVkaiin."""

from collections import Counter

from seam_crib import signature
from seam_pair import STEPS, Discs, Split, cut, fragments, layout


def daiin(r, words):
    i = words.index("daiin")
    j = next(k for k, w in enumerate(words) if w in ("qokaiin", "qekaiin"))
    starts = r.start
    for w in words[:i]:
        starts = r.run(w, starts)
    # Backwards from each anchored start, tracking ring 3 modulo 17.
    out = {}
    for s in r.start:
        for path, t, a in r.walk(s, words[j]):
            if signature(path) != (0, 0, 7):
                continue
            ends = {t}
            for w in words[j + 1 :]:
                ends = r.run(w, ends)
            if not ends:
                continue
            key = (s, path, t)
            out[key] = {(s, (4 - path[0][0]) % 17)}
    for w in reversed(words[i + 1 : j]):
        inv = {}
        for s in r.start:
            for _, t, a in r.walk(s, w):
                inv.setdefault(t, set()).add((s, a % 17))
        for key, states in out.items():
            out[key] = {(s, (o - a) % 17) for t, o in states for s, a in inv.get(t, ())}
    left = [(t, a, path) for s in starts for path, t, a in r.walk(s, "daiin")]
    result = {}
    for key, states in out.items():
        vals = {tuple((p + o - a) % 17 for p, w, k in path) for t, a, path in left for u, o in states if t == u}
        if vals:
            result[key] = vals
    return result


def main():
    book = {l: z for l, z in fragments() if l in ("f83r.3", "f83r.4")}
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    rare = daiin(r, book["f83r.4"])
    assert len(rare) == 1
    right = next(iter(rare.values()))
    print("qekaiin", len(right), sorted(right)[:15])
    common = daiin(r, book["f83r.3"])
    counts = Counter()
    for (s, path, t), left in sorted(common.items()):
        ok = left & right
        counts[bool(ok)] += 1
        if tuple(p for p, w, k in path) == STEPS or ok:
            print(s, path, t, len(left), len(ok), sorted(ok)[:3])
    print("qokaiin", counts)


if __name__ == "__main__":
    main()
