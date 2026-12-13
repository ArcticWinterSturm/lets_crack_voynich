"""Predict a new following group before seeing it, using a route trained on other pages."""

import sys
from collections import Counter, defaultdict

import numpy as np
from heldcopy import choose
from mirror import fragments
from shared import machine, sets


def observations(rows, r):
    ends, paths = sets(r)
    byword = defaultdict(list)
    parity = {l: i % 2 for i, l in enumerate(dict.fromkeys(l.split(".")[0] for l, s in rows))}
    for loc, words in rows:
        page = loc.split(".")[0]
        for a, w, b in zip(words, words[1:], words[2:]):
            if ends(a)[1] and ends(b)[0]:
                byword[w].append((page, a, b))
    for w, occ in byword.items():
        if len(occ) < 11:
            continue
        p = paths(w)
        if not p:
            continue
        actual = []
        for page, a, b in occ:
            left, right = ends(a)[1], ends(b)[0]
            accepted = {(z, k) for s, t, z, k in p if left & s and right & t}
            actual.append((page, a, left, right, accepted))
        for test in (0, 1):
            train = [v for page, a, left, right, v in actual if parity[page] != test and v]
            if len(train) < 10:
                continue
            k = choose(Counter(q for v in train for q in {q for z, q in v}))
            counts = Counter(z for v in train for z, q in v if q == k)
            order = sorted(counts, key=lambda z: (-counts[z], z))
            for page, a, left, right, _ in actual:
                if parity[page] != test:
                    continue
                targets = defaultdict(int)
                free = 0
                for s, t, z, q in p:
                    if left & s:
                        free |= t
                        if q == k:
                            targets[z] |= t
                blind = targets[order[0]]
                chosen = next((targets[z] for z in order if targets[z]), 0)
                all_copies = 0
                for t in targets.values():
                    all_copies |= t
                yield page, w, right, (free, all_copies, blind, chosen)


def compare(obs, matched):
    groups = defaultdict(list)
    for page, w, right, masks in obs:
        groups[page, w[-1] if matched else ""].append((right, masks))
    rng = np.random.default_rng(57052)
    scores = np.zeros((1000, 4), dtype=int)
    for group in groups.values():
        n = len(group)
        if n < 2:
            continue
        table = np.array([[[bool(right & mask) for mask in masks] for right, _ in group] for _, masks in group])
        seq = np.tile(np.arange(n), (1000, 1))
        seq[1:] = rng.permuted(seq[1:], axis=1)
        scores += table[np.arange(n), seq].sum(axis=1)
    print("matched", matched, "positions", sum(len(g) for g in groups.values() if len(g) >= 2))
    for name, x in zip(
        ["free", "all copies", "blind", "left", "left minus blind", "left minus free"],
        [*scores.T, scores[:, 3] - scores[:, 2], scores[:, 3] - scores[:, 0]],
    ):
        print(name, int(x[0]), round(float(np.mean(x[1:])), 2), int(sum(x[1:] >= x[0])), flush=True)


if __name__ == "__main__":
    rows = list(fragments())
    for key in map(int, sys.argv[1:]):
        print("key", key, flush=True)
        obs = list(observations(rows, machine(key)))
        for match in [False, True]:
            compare(obs, match)
