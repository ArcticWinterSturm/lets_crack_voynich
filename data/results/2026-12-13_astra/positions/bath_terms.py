from near_lib import *
import math

pages = ["f" + str(n) + s for n in range(75, 85) for s in "rv"]
rows = [[w for row in raw(p) for w in row] for p in pages]


def score(bags):
    by = sorted(set.union(*bags))
    present = np.array([[int(w in bag) for w in by] for bag in bags])
    a = present / np.sqrt(np.maximum(1, present.sum(1, keepdims=True)))
    return np.diff(a[::2], axis=0) * np.diff(a[1::2], axis=0), present, by


def test(bags):
    vals, p, by = score(bags)
    return (vals.sum(1) < -1e-8).sum(), round(vals.sum(), 3)


q = [Counter("".join(w) for w in row if w[:3] == ("q", "o", "k")) for row in rows]
bags = list(map(set, q))
vals, p, by = score(bags)
for i in np.argsort(vals.sum(0))[:11]:
    print(
        by[i],
        p[:, i].sum(),
        round(vals[:, i].sum(), 3),
        " ".join("B" if x and y else "r" if x else "v" if y else "." for x, y in p[:, i].reshape(10, 2)),
        test([s - {by[i]} for s in bags]),
    )
print("two or more", test([{w for w in bag if bag[w] >= 2} for bag in q]))
print("no singletons in corpus", test([{w for w in bag if sum(x[w] for x in q) > 1} for bag in q]))
print("collapse ee", test([{w.replace("eee", "e").replace("ee", "e") for w in bag} for bag in q]))
for size in [1, 2, 3]:
    keys = Counter(w[:size] for row in rows for w in row if len(w) > size)
    tests = []
    for prefix, count in keys.items():
        if count < 100:
            continue
        bags = [{w for w in row if w[:size] == prefix} for row in rows]
        if min(map(len, bags)) < 2:
            continue
        tests.append((*test(bags), "".join(prefix)))
    print(size, len(tests), sorted(tests, reverse=True)[:12])
