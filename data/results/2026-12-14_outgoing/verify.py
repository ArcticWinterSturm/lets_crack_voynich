"""Plant half-turn joins and compare every shift against forward search."""

from itertools import accumulate
from pathlib import Path
import subprocess
import sys

import numpy as np
from excerpts import search, transitions
from join import letters, shifted, paths
from plain import rings


def plant(g, form, table):
    right = {}
    for p in paths(g, form):
        right.setdefault(p[0][0], p)
    for p in paths(g, form):
        if "".join(e[3] for e in p) != form:
            continue
        q = right.get((p[-1][1] + 68) % 136)
        if q:
            ds = [e[2] % 17 for e in (*p, *q)]
            seq = [x % 17 for x in accumulate(ds, initial=0)]
            if len(p) + 1 not in search(g, form, 0, seq, table)[0]:
                return seq, len(p) + 1
    raise AssertionError("no plant")


def verify(exe, root, form, a, b):
    g = shifted(a, b)
    table = transitions(g, form)
    seq, center = plant(g, form, table)
    samples = [seq, seq[1:], seq[:-1], seq[::-1], seq + seq, [0], [1, 2]]
    r = next(rings())
    data = [h or "-" for h, _ in r[1]]
    data.extend(v or "-" for k in (3, 4) for pair in r[k] for v in pair)
    data.extend(map(letters, samples))
    out = root / (form + ".test")
    k = a * 68 + b
    subprocess.run([exe, form, "2", str(k), str(k+1), out],
                   input="\n".join(data)+"\n", check=True, text=True,
                   stdout=subprocess.PIPE)
    counts = np.fromfile(out, dtype=np.uint32).reshape(len(samples), 71)
    for j, sample in enumerate(samples):
        hits = [search(g, form, h, sample, table)[0] for h in range(68)]
        assert list(counts[j, :68]) == list(map(len, hits))
        assert counts[j, 68] == len(hits[0] | hits[34])
        assert counts[j, 69] == len(set.union(*hits))
        if j in (0, 1):
            assert center-j in hits[34]
        if j == 0:
            print(form, a, b, "input indices", seq, "second q", center,
                  "at 0", sorted(hits[0]), "at 34", sorted(hits[34]))
    print(len(samples), "samples agree at all 68 shifts and both unions")


if __name__ == "__main__":
    for case in [("qokeey", 49, 52), ("qokeedy", 32, 32)]:
        verify(sys.argv[1], Path(sys.argv[2]), *case)
