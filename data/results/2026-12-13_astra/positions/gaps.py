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


from spaces import ROOT, flat, pairs
import pickle

records = pickle.load(open(ROOT / "lines.pkl", "rb"))
miss = Counter()
fixed = Counter()
new = Counter()


def boundaries(line):
    parts = [(a, b, name) for w, b, name in line for a in cut_after_l(w)]
    assert flat(parts)[0] == flat(line)[0]
    return flat(parts)[1]


gaps = [boundaries(line) for *_, line in records]
for j, t, n, i, other, here in pairs(records):
    x, g = flat(records[n][-1])
    key = x[i - 1], x[i]
    same = (i in gaps[n]) == (t in gaps[j])
    if other != here:
        (fixed if same else miss)[key] += 1
    elif not same:
        new[key] += 1
print("fixed", fixed, "miss", miss, "new", new)
edges = []
for j, t, n, i, other, here in pairs(records):
    if here != other:
        edges.append(((j, t), (n, i), (i in gaps[n]) == (t in gaps[j])))
for group in [True, False]:
    sets = []
    for a, b, hit in edges:
        if hit != group:
            continue
        connected = [component for component in sets if a in component or b in component]
        sets = [component for component in sets if component not in connected] + [set.union({a, b}, *connected)]
    print(group, len(sets), sorted(map(len, sets)), sum(map(len, sets)))
