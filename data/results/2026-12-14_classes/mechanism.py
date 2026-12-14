"""Enumerate labelled one- and two-move paths with the same class map as the intact items."""

import itertools
from collections import Counter

import numpy as np
from bipartition import CROSS, DESIGN, MASKS, NAMES, PUBLISHED, encode, label, show, vector, words
from mirror import Mirror


def edges():
    rings = Mirror(False).rings
    for g, last in itertools.product(range(68), (3, 4)):
        outer = 13 if last == 3 else g + 32
        state = 2 * g + last - 3
        for p, r in itertools.product(range(68), (3, 4)):
            head = rings[1][(p - outer) % 68][0]
            prev = 0 if r == 3 else g
            w = head + rings[r][(p - prev) % 68][int(bool(head))]
            if w and "@" not in w:
                end = 2 * ((g - p if r == 3 else p) % 68) + r - 3
                yield state, end, p, r, w


def main():
    arcs = list(edges())
    raw = sorted({w for s, t, p, r, w in arcs})
    index = {w: i for i, w in enumerate(raw)}
    print("moving states", len({s for s, *_ in arcs}), "edges", len(arcs), "spellings", len(raw))
    print("symbols", sorted(set("".join(raw))))
    show("single", [encode(w) for s, t, p, r, w in arcs])
    incoming = np.zeros((len(raw), 136))
    outgoing = np.zeros((136, len(raw)))
    for s, t, p, r, w in arcs:
        incoming[index[w], t] += 1
        outgoing[s, index[w]] += 1
    counts = incoming @ outgoing
    # No multi-letter glyph can straddle these cuts. Equal neighbouring
    # e-class tokens collapse at the seam, without changing any cross-class count.
    assert not any(w.startswith("h") or w.endswith("c") for w in raw)
    unit = [encode(w) for w in raw]
    assert all(unit)
    first = np.array([w[0] for w in unit])
    last = np.array([w[-1] for w in unit])
    mix = counts.sum(axis=0) + counts.sum(axis=1)
    vv, nn = zip(*(vector([w]) for w in unit))
    changes_one = np.array(vv) @ CROSS[:, PUBLISHED]
    step = np.array(nn)
    seam = np.zeros((11, 11))
    np.add.at(seam, (last[:, None], first[None, :]), counts)
    score = mix @ np.array(vv) @ CROSS
    for i, mask in enumerate(MASKS):
        score[i] += seam[np.not_equal.outer(mask, mask)].sum()
    lengths = step[:, None] + step[None, :] + 1 - ((last[:, None] == first[None, :]) & np.isin(last[:, None], [4, 7]))
    side = np.array(DESIGN)
    shifted = changes_one[:, None] + changes_one[None, :] + (side[last, None] != side[None, first])
    print(
        "two moves",
        int(counts.sum()),
        "steps",
        int(counts.ravel() @ lengths.ravel()),
        "published",
        int(score[PUBLISHED]),
        "better",
        int(sum(score > score[PUBLISHED])),
        "tied",
        int(sum(score == score[PUBLISHED])),
        "best",
        int(max(score)),
        [label(i) for i in np.flatnonzero(score == max(score))][:8],
    )

    def state_matrix(v):
        return incoming.T @ v.reshape(counts.shape) @ outgoing.T

    totals = state_matrix(lengths)
    changes = state_matrix(shifted)
    assert np.trace(totals) == counts.ravel() @ lengths.ravel() and np.trace(changes) == score[PUBLISHED]
    ref = np.trace(changes) / np.trace(totals)
    rng = np.random.default_rng(140615)
    ids = np.arange(136)
    control = []
    for _ in range(999):
        j = ids.copy()
        for k in (0, 1):
            j[k::2] = rng.permutation(j[k::2])
        control.append(changes[ids, j].sum() / totals[ids, j].sum())
    print(
        "physical",
        round(float(ref), 7),
        "shuffled gap median",
        round(float(np.median(control)), 7),
        "at least",
        sum(control >= ref),
        "of",
        len(control),
        "range",
        min(control),
        max(control),
    )
    by = Counter()
    for page, w in words():
        by.update(itertools.pairwise(w))
        if (10, 7) in itertools.pairwise(w):
            print("y-class to i-class", page, w)
    # Malia's published exclusions with space removed. Indices below omit the space slot.
    blocked = [
        (6, 0),
        (3, 8),
        (3, 0),
        (4, 0),
        (7, 7),
        (7, 0),
        (2, 8),
        (2, 0),
        (8, 7),
        (8, 8),
        (0, 7),
        (0, 9),
        (0, 8),
        (0, 0),
        (10, 7),
        (10, 8),
    ]
    hits1 = Counter()
    hits2 = Counter()
    for s, t, p, r, w in arcs:
        hits1.update(itertools.pairwise(encode(w)))
    for row, count in zip(unit, mix):
        for edge in itertools.pairwise(row):
            hits2[edge] += int(count)
    print("class pair, within groups outside f57v, one move, two moves")
    for x, y in blocked:
        if x != y or x not in (4, 7):
            hits2[x, y] += int(seam[x, y])
        print(NAMES[x], NAMES[y], by[x, y], hits1[x, y], hits2[x, y])
    print(
        "published exclusions without space",
        len(blocked),
        "seen outside f57v",
        sum(bool(by[k]) for k in blocked),
        "seen in one move",
        sum(bool(hits1[k]) for k in blocked),
        "seen in two",
        sum(bool(hits2[k]) for k in blocked),
    )


if __name__ == "__main__":
    main()
