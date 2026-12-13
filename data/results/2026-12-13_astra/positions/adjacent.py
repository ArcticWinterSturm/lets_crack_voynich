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


rng = Random(87)
for group, names in groups.items():
    if group not in [("2", "B", 1), ("3", "B", 3)]:
        continue
    nums = sorted(int(n[1:]) for n in names if n != "f83")
    pages = ["f" + str(n) + side for n in nums for side in "rv"]
    locs = [2 * n + int(side == "v") for n in nums for side in "rv"]
    rows = [raw(p) for p in pages]
    same = [(i, i + 1) for i in range(0, len(pages), 2)]
    adjacent = [(i, i + 1) for i in range(1, len(pages) - 1, 2) if locs[i + 1] == locs[i] + 1]
    near = [(i, j) for i, j in combinations(range(len(locs)), 2) if locs[j] - locs[i] in (2, 3)]

    def test(mode):
        cnt = [counts(row, mode, rng) for row in rows]
        return [sum(compare(cnt[i], cnt[j]) for i, j in block) / len(block) for block in (same, adjacent, near)]

    cnt = [counts(row, "real", rng) for row in rows]
    print(group, [(pages[i], compare(cnt[i], cnt[j])) for i, j in same])
    print("observed", test("real"))
    for mode in ("line", "page", "seam"):
        v = np.array([test(mode) for _ in range(100)])
        print(mode, v.mean(0).round(2), np.quantile(v, [0.025, 0.975], axis=0).round(2))
    hits = Counter()
    for i, j in same:
        hits.update({k: v * cnt[j][k] for k, v in cnt[i].items() if k in cnt[j]})
    print([("".join(k), v) for k, v in hits.most_common(9)], flush=True)
