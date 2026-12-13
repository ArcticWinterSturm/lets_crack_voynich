from box.sources import manuscript
from itertools import groupby
from collections import defaultdict, Counter
import pickle
from pathlib import Path
import numpy as np

ROOT = Path(__file__).parent


def read_lines():
    parts = []
    for page in manuscript.pages():
        for line in page.lines():
            for _, group in groupby(line, key=lambda w: w.part):
                seq = []
                for w in group:
                    a = w.readings()[0]
                    if not a or "?" in a or w.uncertain:
                        if seq:
                            parts.append((page.name, page.hand, w.locus, seq))
                        seq = []
                    else:
                        seq.append((a, w.before, w.written))
                if seq:
                    parts.append((page.name, page.hand, w.locus, seq))
    return parts


def flat(seq):
    units = []
    gaps = {}
    for word, before, raw in seq:
        if units:
            gaps[len(units)] = before
        units.extend(word)
    return tuple(units), gaps


def pairs(records, k=6):
    samples = defaultdict(list)
    for index, (p, h, loc, seq) in enumerate(records):
        x, g = flat(seq)
        for i in range(k, len(x) - k + 1):
            if g.get(i) == ",":
                continue
            yield_from = samples[x[i - k : i + k]]
            for j, t, other in yield_from:
                if records[j][0] == p:
                    continue
                yield j, t, index, i, other, i in g
            yield_from.append((index, i, i in g))


def marked(x, g, i):
    return "".join(
        ("|" if t == i and t in g else "*" if t == i else " " if t in g else "") + a for t, a in enumerate(x)
    )


def examples(records):
    by = Counter()
    hits = []
    for j, t, index, i, other, here in pairs(records):
        by[other + here] += 1
        if here == other:
            continue
        y, f = flat(records[j][-1])
        x, g = flat(records[index][-1])
        l = 0
        while l < min(t, i) and y[t - l - 1] == x[i - l - 1]:
            l += 1
        r = 0
        while r < min(len(y) - t, len(x) - i) and y[t + r] == x[i + r]:
            r += 1
        hits.append((l + r, min(l, r), records[j][2], records[index][2], marked(y, f, t), marked(x, g, i)))
    print(by)
    for hit in sorted(hits, reverse=True)[:40]:
        print(*hit, sep="  ")


if __name__ == "__main__":
    records = read_lines()
    pickle.dump(records, open(ROOT / "lines.pkl", "wb"))
    print(Counter(b for *_, seq in records for a, b, w in seq))
    examples(records)
