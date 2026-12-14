"""Exact cost for every repertoire of starts, and for rules using a prefix."""

import numpy as np
from cycle_reset import KEY, boundaries, corpora, fragments, penalties, source

SETS = np.array([i.bit_count() for i in range(1 << 17)])
BY_SIZE = [np.flatnonzero(SETS == k) for k in range(1, 18)]


def subset_cost(cost):
    # For threshold z charge a fragment if every available phase costs at least z.
    # A superset sum obtains all nonempty subsets in the same pass.
    hist = np.zeros(1 << 17, dtype=np.int64)
    weights = 1 << np.arange(17)
    for z in range(1, int(cost.max()) + 1):
        mask = (cost >= z) @ weights
        hist += np.bincount(mask, minlength=len(hist))
    for j in range(17):
        step = 1 << j
        pairs = hist.reshape(-1, step * 2)
        pairs[:, :step] += pairs[:, step:]
    return hist


def prefix_cost(cost, x, starts, lengths, k):
    code = np.zeros(len(starts), dtype=int)
    for i in range(k):
        code = 18 * code + np.where(lengths > i, 1 + x[np.minimum(starts + i, len(x) - 1)], 0)
    _, ids = np.unique(code, return_inverse=True)
    by = np.zeros((ids.max() + 1, 17), dtype=int)
    np.add.at(by, ids, cost)
    return int(by.min(axis=1).sum())


def choices(cost):
    table = subset_cost(cost)
    ids = [int(ix[table[ix].argmin()]) for ix in BY_SIZE]
    return [int(table[i]) for i in ids], ids


def phases(mask):
    return [j for j in range(17) if mask >> j & 1]


def main():
    lengths = boundaries()
    print("key", KEY, "prefix costs for 0 to 4, minimum repertoire and costs for sizes 1 to 5")
    for doc in corpora.texts("latin"):
        x = np.array([i for w in source(doc) for i in w])
        n, row, t, a, b = fragments(x, lengths)
        cap = 83 * len(a) // 46750
        starts = np.cumsum(lengths[:n]) - lengths[:n]
        for speed in [12, 13]:
            cost = penalties(n, row, t, a, b, speed)
            prefix = [prefix_cost(cost, x, starts, lengths[:n], k) for k in range(5)]
            best, ids = choices(cost)
            assert prefix[0] == best[0] and best[-1] == cost.min(axis=1).sum()
            k = next((k for k, value in enumerate(best, 1) if value <= cap), 18)
            print(doc.name, speed, cap, *prefix, k, *best[:5])
            if "bacon" in doc.name:
                for size in range(1, 6):
                    subset = phases(ids[size - 1])
                    assert best[size - 1] == cost[:, subset].min(axis=1).sum()
                    print("bacon starts", speed, subset, "forced", best[size - 1])


if __name__ == "__main__":
    main()
