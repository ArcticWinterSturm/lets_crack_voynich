from collections import defaultdict, Counter
from itertools import combinations
from box.sources import manuscript
from random import Random


def read():
    out = []
    for page in manuscript.pages():
        for line in page.lines():
            if len(line) < 4 or len({w.part for w in line}) != 1:
                continue
            row = tuple(w.readings()[0] for w in line)
            if any("?" in a or not a for a in row):
                continue
            out.append((page.name, line[0].locus, row))
    return out


def variants(lines):
    buckets = defaultdict(list)
    for i, (p, l, row) in enumerate(lines):
        last = row[-1]
        buckets[row[0], last[:-1] if last[-1] == "y" else last].append(i)
    for bucket in buckets.values():
        for i, j in combinations(bucket, 2):
            if lines[i][0] == lines[j][0]:
                continue
            a, b = lines[i][2], lines[j][2]
            s, t = map(lambda row: Counter(sum(row[1:-1], ())), (a, b))
            if s <= t:
                yield i, j
            elif t <= s:
                yield j, i


def match(a, b):
    s = sum(a[1:-1], ())
    paths = {0: ()}
    for n, t in enumerate(b[1:-1], 1):
        more = {i + len(t): path + (n,) for i, path in paths.items() if s[i : i + len(t)] == t}
        paths.update(more)
    return paths.get(len(s))


def fmt(row):
    return " ".join(map("".join, row))


def random_row(row, rng):
    mid = list(row[1:-1])
    rng.shuffle(mid)
    return (row[0], *mid, row[-1])


if __name__ == "__main__":
    lines = read()
    candidates = list(variants(lines))
    print(len(lines), len(candidates))
    hits = []
    for i, j in candidates:
        a, b = lines[i][2], lines[j][2]
        path = match(a, b)
        if path:
            hits.append((len(sum(a[1:-1], ())), lines[i][1], lines[j][1], fmt(a), fmt(b), path))
    for x in sorted(hits, reverse=True)[:14]:
        print(x)
    rng = Random(565)
    ids = set(i for pair in candidates for i in pair)
    maxima = Counter()
    for _ in range(5000):
        rows = {i: random_row(lines[i][2], rng) for i in ids}
        maxima[max([len(sum(rows[i][1:-1], ())) for i, j in candidates if match(rows[i], rows[j])], default=0)] += 1
    print(maxima)
