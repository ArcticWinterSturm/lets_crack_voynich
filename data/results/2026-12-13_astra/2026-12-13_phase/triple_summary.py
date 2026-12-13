"""Small incompatible subsets of the attested triple spellings."""

import sys
from itertools import combinations
from pathlib import Path

import numpy as np

rows = Path(sys.argv[1]).read_text().splitlines()
labels = list(dict.fromkeys(l.split()[1] for l in rows[:10]))
indices = [next(i for i, l in enumerate(rows[:10]) if l.split()[1] == word) for word in labels]
for cut in ("sign", "unit"):
    a = np.array([list(map(int, l.split()[2:])) for l in rows if l.startswith(cut)])[:, indices]
    assert len(a) == 68
    print(cut, labels)
    for n in (1, 2):
        ok = a >= n
        best = ok.sum(1)
        print(n, ok.sum(0), best.max(), np.where(best == best.max())[0])
        for k in range(1, len(labels) + 1):
            fail = [
                tuple(labels[i] for i in ids)
                for ids in combinations(range(len(labels)), k)
                if not ok[:, ids].all(1).any()
            ]
            if fail:
                print("incompatible", fail[:6])
                break
    for s in (15, 32):
        print(s, a[s])
