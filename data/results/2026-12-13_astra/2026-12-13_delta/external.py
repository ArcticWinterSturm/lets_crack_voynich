"""Test the three putative words with their two neighbours in other fragments."""

from collections import Counter

from mirror import LINES, Mirror, Q, fragments

TIED = dict(zip(Q, [(3, 0, 11, 11, 1, 13), (3, 0, 11, 13), (3, 0, 11, 11, 13)]))


def test(r, rows, q):
    triples = [(l, a, b) for l, s in rows if l not in LINES for a, w, b in zip(s, s[1:], s[2:]) if w == q]
    forward = {w: {t for s in r.history for t, path in r.walk(s, w)} for w in {x[1] for x in triples}}
    backward = {w: {s for s in r.history if r.walk(s, w)} for w in {x[2] for x in triples}}
    edges = {}
    for s in r.history:
        for t, path in r.walk(s, q):
            k = tuple(i % 17 for i in path)
            edges.setdefault(k, set()).add((s, t))
    counts = Counter()
    blocked = []
    for l, a, b in triples:
        possible = {k for k, options in edges.items() if any(s in forward[a] and t in backward[b] for s, t in options)}
        if not possible:
            continue
        counts["eligible"] += 1
        counts.update(possible)
        if TIED[q] not in possible:
            blocked.append((l, a, b))
    print(q, len(triples), counts["eligible"], counts[TIED[q]], counts.most_common(3), blocked[:4], flush=True)


if __name__ == "__main__":
    rows = list(fragments())
    r = Mirror()
    for q in Q:
        test(r, rows, q)
