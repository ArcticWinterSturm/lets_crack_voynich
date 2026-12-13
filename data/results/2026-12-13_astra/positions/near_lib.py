from itertools import combinations
from faceslib import *
from itertools import groupby
from random import Random


def raw(p):
    rows = []
    for line in ps[p].lines():
        for _, it in groupby(line, key=lambda w: w.part):
            sub = []
            for w in it:
                x = w.readings()[0]
                if w.uncertain or "?" in x or w.before == ",":
                    if sub:
                        rows.append(sub)
                    sub = []
                if not w.uncertain and "?" not in x:
                    sub.append(x)
            if sub:
                rows.append(sub)
    return rows


def counts(rows, mode, rng):
    seq = [w for row in rows for w in row]
    if mode == "page":
        rng.shuffle(seq)
    if mode == "seam":
        buckets = defaultdict(list)
        for w in seq:
            buckets[w[0], w[-1]].append(w)
        for group in buckets.values():
            rng.shuffle(group)
        seq = [buckets[w[0], w[-1]].pop() for w in seq]
    out = Counter()
    offset = 0
    for row in rows:
        words = seq[offset : offset + len(row)]
        offset += len(row)
        if mode == "line":
            rng.shuffle(words)
        for i in range(len(row)):
            x = ()
            for word in words[i:]:
                x += word
                if len(x) >= 8:
                    out[x] += 1
                if len(x) > 40:
                    break
    return out


def compare(a, b):
    return sum(n * b[x] for x, n in a.items() if x in b)
