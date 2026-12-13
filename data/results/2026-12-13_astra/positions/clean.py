import math
from near_lib import *
import sys

sys.path.extend(str(p) for p in sorted(__import__("pathlib").Path("../workbench/b0").glob("2026-*"), reverse=True))
from unit_common import cut_after_l


def vocab(p, cut, strict):
    c = Counter()
    for line in p.lines():
        for j, w in enumerate(line):
            x = w.readings()[0]
            if w.uncertain or "?" in x:
                continue
            if strict and (w.before == "," or j + 1 < len(line) and line[j + 1].before == ","):
                continue
            for y in cut_after_l(x) if cut else [x]:
                if y[:3] == ("q", "o", "k"):
                    c[y] += 1
    return c


def measure(a, b):
    if not a or not b:
        return 0
    return len(a.keys() & b.keys()) / math.sqrt(len(a) * len(b))


for reading in ["remotefox", "zl"]:
    pages = [manuscript.page(f"f{i}{s}", reading=reading) for i in range(75, 85) for s in "rv"]
    for cut in [False, True]:
        for strict in [False, True]:
            b = [vocab(p, cut, strict) for p in pages]
            x = np.array([[measure(a, c) for c in b[1::2]] for a in b[::2]])
            z = [x[i, i] + x[i + 1, i + 1] - x[i + 1, i] - x[i, i + 1] for i in range(9)]
            print(reading, cut, strict, sum(t < 0 for t in z), np.round(z, 2), sum(map(len, b)))
print(cut_after_l(("q", "o", "k", "al", "o", "l")), cut_after_l(("o", "l", "ch", "e", "d", "y")))
