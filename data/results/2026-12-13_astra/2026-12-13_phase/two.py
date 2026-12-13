"""Feed the two-offset search and verify against the single-offset experiment."""

import subprocess
import sys
from collections import Counter
from itertools import pairwise
from pathlib import Path

import numpy as np
from phase_order import Discs, cut, fragments, layout
from triples import cases


def solve(binary, rings, queries, diag=False):
    data = [" ".join(s or "-" for s in slot) for k in (1, 3, 4) for slot in rings[k]]
    data.append(f"{len(queries)} {int(diag)}")
    data.extend(f"{w} {n}" for w, n in queries)
    out = subprocess.check_output([binary], input="\n".join(data) + "\n", text=True)
    return np.array([list(map(int, l.split())) for l in out.splitlines()])


def main():
    binary = sys.argv[1]
    ref = Path(sys.argv[2]).read_text().splitlines()
    triples = list(dict.fromkeys(w for l, w, a, b in cases()))
    doubles = Counter(a for l, s in fragments() for a, b in pairwise(s) if a == b)
    qs = (
        [(w, 3) for w in triples]
        + [("qokeey", 2)]
        + [(w, 2) for w, n in doubles.most_common() if w not in triples and w != "qokeey" and n >= 3]
    )
    print("queries", *qs, flush=True)
    for atom in (cut.SIGN, cut.UNIT):
        rings = layout(Discs.drawn(), atom, True)
        a = solve(binary, rings, qs)
        diag = a[a[:, 0] == a[:, 1], 2 : 2 + len(triples)]
        prev = np.array([list(map(int, l.split()[2:])) for l in ref if l.startswith(atom)])
        assert np.array_equal(diag, prev[:, [0, 1, 2, 4, 5, 7, 8, 9]] >= 2)
        for row in a:
            print(atom, *row)


if __name__ == "__main__":
    main()
