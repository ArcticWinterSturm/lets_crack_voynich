"""Independent weighted assignment verification of the full relaxed search on the supplied streams."""

import sys
from pathlib import Path
from itertools import permutations
import numpy as np
from scipy.optimize import linear_sum_assignment


def load(path):
    stream = iter(path.read_text().splitlines())
    inv = [next(stream).split() for _ in range(55)]
    obs = []
    for g in range(8):
        wc = [next(stream).split() for _ in range(int(next(stream)))]
        obs.append({w: int(n) for w, n in wc})
    return inv, obs


def tables(items):
    items4 = items[48:]
    lengths = [len(x) for x in items4]
    assert sum(lengths) == 25
    # Number each distinct suffix for cutting and regroup equivalent sectors.
    tails = sorted({"".join(w[i:]) for w in items4 for i in range(len(w))})
    cuts = [[tails.index("".join(w[i:])) for i in range(len(w))] for w in items4]
    rows = np.array([[x for i in p for x in cuts[i]] for p in permutations(range(7))], dtype=np.uint8)
    indices = np.floor(((np.arange(68)[None, :] - np.arange(68)[:, None]) % 68 + 0.5) * 25 / 68).astype(int)
    # The next three quadrants are cyclic row shifts of the first sector.
    signatures = rows[:, indices[:, :17]].reshape(-1, 17)
    signatures.sort(axis=1)
    blocks, inverse = np.unique(signatures, axis=0, return_inverse=True)
    return tails, blocks, inverse.reshape(5040, 68)


def verify(root, name, shared):
    items, obs = load(root / (name + ".in"))
    tail, blocks, ix = shared
    head = {"".join(w[:i]) for w in items[:30] for i in range(1, len(w) + 1)}
    suf = {"".join(w[i:]) for w in items[30:48] for i in range(len(w))}
    third = {a + b for a in head for b in suf}
    valid = {a + b for a in head for b in tail}
    cost = np.zeros((8, len(blocks)), int)
    base = []
    for g, wc in enumerate(obs):
        base.append(sum(sorted([n for w, n in wc.items() if w in third], reverse=True)[:17]))
        words = sorted(set(wc) & valid)
        z = np.array(
            [[wc[w] if w.endswith(t) and w[: -len(t)] in head else 0 for t in tail] for w in words], dtype=int
        )
        if not words:
            continue
        for b, indices in enumerate(blocks):
            a = z[:, indices]
            i, j = linear_sum_assignment(a, maximize=True)
            cost[g, b] = a[i, j].sum()
    totals = []
    for offset in range(8):
        scores = np.zeros_like(ix)
        for q in range(4):
            scores += base[(q - offset) % 8] + cost[(q + 4 - offset) % 8, np.roll(ix, q * 17, axis=1)]
        totals.append(scores)
    all_scores = np.stack(totals, axis=2)
    result = next(
        row.split() for row in (root / (name + ".full")).read_text().splitlines() if row.startswith("B ")
    )
    _, train, best, nopt, perfect, left, order, phase, start = result
    assert all_scores.shape == (5040, 68, 8)
    assert int(best) == all_scores.max()
    assert int(nopt) == (all_scores == int(best)).sum()
    assert int(perfect) == (all_scores == int(train)).sum()
    idx = list(permutations("0123456")).index(tuple(order))
    assert tuple(np.unravel_index(all_scores.argmax(), all_scores.shape)) == (idx, int(phase), int(start))
    print(name, len(blocks), "sector signatures, bound", best, "ties", nopt, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    first = load(root / "plant0.in")[0]
    shared = tables(first)
    for name in sys.argv[2:]:
        items = load(root / (name + ".in"))[0]
        verify(root, name, shared if items == first else tables(items))
