from near_lib import *
import math


def bag(n, s):
    return Counter("".join(w) for row in raw("f" + str(n) + s) for w in row if w[:3] == ("q", "o", "k"))


def sim(a, b):
    common = len(a.keys() & b.keys())
    return np.array(
        [
            common / math.sqrt(len(a) * len(b)),
            common / len(a.keys() | b.keys()),
            sum(a[k] * b[k] for k in a) / math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values())),
            sum(min(a[k] / a.total(), b[k] / b.total()) for k in a),
        ]
    )


ns = list(range(75, 85))
r = [bag(n, "r") for n in ns]
v = [bag(n, "v") for n in ns]
for i in range(len(r)):
    print(ns[i], r[i].total(), len(r[i]), v[i].total(), len(v[i]), r[i].most_common(3), v[i].most_common(3))
table = np.array([[sim(a, b) for b in v] for a in r])
for i in range(9):
    print(ns[i], ns[i + 1], np.round(table[i, i] + table[i + 1, i + 1] - table[i, i + 1] - table[i + 1, i], 3))
print(np.round(table[:, :, 0], 2))
rng = np.random.default_rng(42)
for idx in [list(range(8)) + [9], list(range(10))]:
    n = len(idx)
    x = table[idx][:, idx]
    perms = rng.permuted(np.tile(np.arange(n), (50000, 1)), axis=1)
    pairs = np.arange(7 if n == 9 else 9)
    z = (
        x[pairs, perms[:, pairs]]
        + x[pairs + 1, perms[:, pairs + 1]]
        - x[pairs, perms[:, pairs + 1]]
        - x[pairs + 1, perms[:, pairs]]
    )
    print(n, (z < 0).all(axis=1).mean(0))
