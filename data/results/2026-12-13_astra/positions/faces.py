from collections import defaultdict, Counter
import re
import numpy as np
from box.sources import manuscript
import pickle
from pathlib import Path
from spaces import flat

ps = {p.name: p for p in manuscript.pages()}


def postings(p):
    for i, line in enumerate(p.lines()):
        for j, w in enumerate(line):
            x = []
            g = []
            for z in line[j:]:
                if z.part != w.part or z.uncertain or (x and z.before == ","):
                    break
                if x:
                    g.append(len(x))
                x.extend(z.readings()[0])
                if "?" in x:
                    break
                if len(x) >= 8:
                    yield tuple(x), tuple(g), i, j, w.locus
                if len(x) > 40:
                    break


def calc(names):
    n = len(names)
    a = np.zeros((n, n, 5))
    index = defaultdict(list)
    for i, p in enumerate(names):
        for x, g, line, j, l in postings(ps[p + "r"]):
            index[x].append((i, g, line, j, l))
    matches = []
    for b, p in enumerate(names):
        for x, h, row, k, m in postings(ps[p + "v"]):
            for i, g, line, j, l in index.get(x, ()):
                same = abs(row - line) <= 1 and j == k
                a[i, b] += [1, same, g != h, same and g != h, same and len(x) >= 10]
                if same and i == b:
                    matches.append((l, m, j + 1, "".join(x), g, h))
    return a, matches


groups = defaultdict(list)
for name, p in ps.items():
    if not re.fullmatch("f[0-9]+r", name):
        continue
    q = ps.get(name[:-1] + "v")
    if not q or (p.hand, p.language) != (q.hand, q.language):
        continue
    n = int(name[1:-1])
    groups[p.hand, p.language, 0 if n < 75 else 1 if n <= 84 else 2 if n < 103 else 3].append(name[:-1])

rng = np.random.default_rng(66)
grand = np.zeros((5001, 5))
for group, names in groups.items():
    if len(names) < 3:
        continue
    a, m = calc(names)
    print(group, len(names), "matches", m[:12])
    keep = [i for i, f in enumerate(names) if f != "f83"]
    a = a[keep][:, keep]
    size = len(keep)
    idx = np.arange(size)
    perms = np.vstack([idx, rng.permuted(np.tile(idx, (5000, 1)), axis=1)])
    scores = a[idx, perms].sum(1)
    grand += scores
    print("held", scores[0], scores[1:].mean(0).round(2))
print("total", grand[0], grand[1:].mean(0), np.quantile(grand[1:], [0.025, 0.975], axis=0))
