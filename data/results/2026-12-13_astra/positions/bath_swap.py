from near_lib import *

pages = ["f" + str(n) + s for n in range(75, 85) for s in "rv"]
rows = [[w for row in raw(p) for w in row] for p in pages]
bags = [[set(w[3:] for w in row if w[:3] == ("q", "o", t)) for t in "kt"] for row in rows]


def cosine(x, y):
    return len(x & y) / np.sqrt(len(x) * len(y))


def exact(x, y):
    return len(x & y)


def array(fn):
    return np.array([[[[fn(a, b) for b in y] for a in x] for y in bags[1::2]] for x in bags[::2]])


for i in range(10):
    print(
        i + 75,
        *[("".join(sorted(x[0][0] for x in b if x == ("o", "l"))) or "-") for b in bags[2 * i] + bags[2 * i + 1]],
        " ".join("".join(x) for x in sorted((bags[2 * i][0] - bags[2 * i + 1][0]) & bags[2 * i + 1][1])),
    )
rng = np.random.default_rng(411)
perms = rng.permuted(np.tile(np.arange(10), (50000, 1)), axis=1)
for fn in [exact, cosine]:
    a = array(fn)
    t = a[np.arange(10), np.arange(10)].sum(0)
    v = a[np.arange(10), perms].sum(1)
    print(fn.__name__, t, v.mean(0), np.quantile(v, [0.025, 0.975], axis=0))
    swaps = v[:, 0, 1] + v[:, 1, 0]
    print("both swaps", t[0, 1] + t[1, 0], swaps.mean(), np.quantile(swaps, [0.025, 0.975]))
    z = (
        a[np.arange(10), np.arange(10)][:9]
        + a[np.arange(1, 10), np.arange(1, 10)]
        - a[np.arange(1, 10), np.arange(9)]
        - a[np.arange(9), np.arange(1, 10)]
    )
    print((z < 0).sum(0))
