"""Cross-check the optimized search against every split of small synthetic tables."""

from previous import compile_lib, np, ct, Random, product, tempfile


def cost(table):
    x = table[0].copy()
    loss = 0
    for j, row in enumerate(table[1:]):
        d = sum(sorted(row, reverse=True)[17:])
        x[j] -= d
        assert x[j] >= 0
        loss += d
    return loss + sum(sorted(x, reverse=True)[17:])


def run(f):
    rng = Random(571)
    for it in range(120):
        g = rng.randint(3, 9)
        n = rng.randint(1, 4)
        counts = np.zeros((g, n, 64), dtype=np.int32)
        for i in range(g):
            for j in range(n):
                for _ in range(rng.randint(1, 48)):
                    counts[i, j, rng.randrange(27)] += rng.randint(1, 4)
                if j:
                    counts[i, 0, j - 1] += counts[i, j].sum()
        result = ct.c_uint64()
        a = f(g, n, np.arange(-1, n - 1, dtype=np.int32), counts, ct.byref(result))

        def evaluate(s):
            mask = np.asarray(s, dtype=bool)
            return cost(counts[mask].sum(axis=0)) + cost(counts[~mask].sum(axis=0))

        assert a == evaluate([(result.value >> j) & 1 for j in range(g)])
        assert a == min(evaluate((0,) + s) for s in product(range(2), repeat=g - 1))
    print("exhaustive binary checks", 120)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        run(compile_lib(tmp))
