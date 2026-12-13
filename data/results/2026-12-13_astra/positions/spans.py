from spaces import flat, ROOT, pairs
import pickle
from collections import Counter, defaultdict
from itertools import combinations


def all_spans(records):
    seen = defaultdict(list)
    for n, (p, h, loc, seq) in enumerate(records):
        for start in range(len(seq)):
            key = ()
            for end in range(start, len(seq)):
                key += seq[end][0]
                if len(key) < 10:
                    continue
                for j, a, b in seen[key]:
                    if records[j][0] == p:
                        continue
                    yield len(key), j, a, b, n, start, end + 1
                seen[key].append((n, start, end + 1))


def compact(records):
    valid = {}
    for length, j, a, b, n, c, d in all_spans(records):
        s, t = records[j], records[n]
        if s[1] not in "12345" or t[1] not in "12345":
            continue
        one = " ".join(x[2] for x in s[-1][a:b])
        two = " ".join(x[2] for x in t[-1][c:d])
        if max(b - a, d - c) < 3:
            continue
        if (j, n) not in valid or valid[j, n][0] < length:
            valid[j, n] = length, s[2], t[2], one, two
    return sorted(valid.values(), reverse=True)


if __name__ == "__main__":
    records = pickle.load(open(ROOT / "lines.pkl", "rb"))
    hits = compact(records)
    print(len(hits))
    for group in [True, False]:
        for row in [r for r in hits if (r[3] == r[4]) == group][:14]:
            print(*row, sep=" | ")
    splits = Counter()
    for j, t, n, i, other, here in pairs(records):
        if other != here:
            x, g = flat(records[n][-1])
            splits[x[i - 1], x[i]] += 1
    print(splits)
