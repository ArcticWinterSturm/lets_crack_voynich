"""Use the manuscript's relaxed movement counts as proxy fragment lengths."""

import sys
from pathlib import Path

import numpy as np
from cycle_data import Discs, corpora, corpus, cut, inventory, latin17, layout, minimum, source

KEY = "adourgnmfstblcehi"


def boundaries():
    vocab = inventory([layout(Discs.drawn(), cut.UNIT, False)])
    return np.array([minimum("".join(z), vocab) for _, _, z in corpus()])


def fragments(x, lengths):
    sizes = lengths.cumsum()
    complete = int(np.searchsorted(sizes, len(x), side="right"))
    lengths = lengths[:complete]
    starts = np.repeat(np.cumsum(lengths) - lengths, lengths)
    index = np.arange(len(starts)) - starts
    keep = index + 2 < np.repeat(lengths, lengths)
    left = np.where(keep)[0]
    return complete, np.repeat(np.arange(complete), lengths)[keep], index[keep], x[left], x[left + 1]


def penalties(n, row, t, a, b, speed, key=KEY):
    lookup = np.array([key.index(c) for c in latin17.LETTERS17])
    cost = np.zeros((n, 17), dtype=np.int64)
    residue = (lookup[b] - lookup[a]) % 17
    usable = (residue == 16) | (residue == 8)
    row, t, a, b = row[usable], t[usable], a[usable], b[usable]
    for base in range(17):
        j = (lookup[a] - base - speed * t) % 17
        k = (lookup[b] - base - speed * (t + 1)) % 17
        d = speed + k - j
        hit = (d == -1) | (d == 25)
        cost[:, base] = np.bincount(row[hit], minlength=n)
    return cost


def free(*args):
    cost = penalties(*args)
    return int(cost.min(axis=1).sum()), int(cost.sum(axis=0).min()), int(cost[:, 0].sum())


def main():
    directory = Path(sys.argv[1])
    lengths = boundaries()
    print("proxy lengths", len(lengths), lengths.sum(), "key", KEY)
    print("book fragments pairs cap then independent, common, zero for speeds 12 and 13")
    pool = np.zeros((17, 17, 17), dtype=np.int64)
    with (directory / "reset_pairs").open("w") as stream:
        print(46750, 83, file=stream)
        for doc in corpora.texts("latin"):
            x = np.array([i for word in source(doc) for i in word])
            n, row, t, a, b = fragments(x, lengths)
            counts = np.bincount(((t % 17) * 17 + a) * 17 + b, minlength=17**3).reshape((17, 17, 17))
            print(doc.name, *counts.ravel(), file=stream)
            pool += counts
            print(doc.name, n, len(a), 83 * len(a) // 46750, *free(n, row, t, a, b, 12), *free(n, row, t, a, b, 13))
        print("pooled", *pool.ravel(), file=stream)


if __name__ == "__main__":
    main()
