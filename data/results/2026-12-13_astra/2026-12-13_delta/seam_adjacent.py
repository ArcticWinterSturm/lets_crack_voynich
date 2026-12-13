"""Resolve a difficult shuffle by treating the two adjacent qotal groups as a single edge."""

from collections import defaultdict

from seam_link import ALL


def collapse(chain, word):
    occurrences = [(j, k) for j, row in enumerate(chain.rows) for k, (w, _) in enumerate(row) if w == word]
    (j, k), second = occurrences
    assert second == (j, k + 1) and word in chain.shared
    row = chain.rows[j]
    right = defaultdict(set)
    for s, t, shape, p, a, bits in row[k + 1][1]:
        assert bits == ALL
        right[s, shape, p].add((t, a))
    pairs = set()
    for s, u, shape, p, a, bits in row[k][1]:
        for t, b in right.get((u, shape, (p - a) % 17), ()):
            pairs.add((s, t, (), 0, (a + b) % 17, ALL))
    row[k : k + 2] = [(word + "." + word, sorted(pairs))]
    chain.shared.remove(word)
