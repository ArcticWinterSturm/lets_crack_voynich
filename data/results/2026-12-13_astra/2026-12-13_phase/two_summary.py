"""Report coverage and smallest conflicting subsets among repeated strings."""

import re
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

rows = Path(sys.argv[1]).read_text().splitlines()
words = re.findall("'([a-z]+)'", rows[0])
for atom in ["sign", "unit"]:
    data = np.array([list(map(int, l.split()[1:])) for l in rows[1:] if l.startswith(atom)])
    if not len(data):
        continue
    print(atom, len(data))
    for k in (8, 9, len(words)):
        a = data[:, 2 : k + 2]
        best = a.sum(axis=1)
        print(k, int(best.max()), int((best == best.max()).sum()), data[best == best.max(), :2][:6].tolist())
        if k != 8:
            continue
        print(a.sum(axis=0))
        for size in range(1, 9):
            fail = [tuple(words[i] for i in ids) for ids in combinations(range(k), size) if not a[:, ids].all(1).any()]
            if fail:
                print(fail[:6])
                break
    print("best missing", [w for w, v in zip(words, data[best.argmax(), 2:]) if not v])
