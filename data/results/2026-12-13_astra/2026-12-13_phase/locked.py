"""Decode the attested line while retaining the two repeated inputs."""

from collision import Discs, Split, copies, cut, emit, example, layout


def choices(r, s, w, n, size):
    if n == 1:
        for path, t, _ in r.walk(s, w):
            if len(path) == size:
                yield path
    else:
        for _, t, z in copies(r.walk, w, [s], n):
            if n * len(z[0]) == size:
                yield sum(z, ())


def key(x):
    return tuple(p % 17 for p, k in x)


def test(r, reference, end, fixed):
    dp = {(0, 0, 0): (1, ())}
    start = 0
    for w, n, size in [
        ("daiinsheeal", 1, 5),
        ("qokeedy", 3, 18),
        ("qotey", 1, 5),
        ("qokeey", 2, 10),
        ("otedyqotaiin", 1, 7),
    ]:
        cache = {}
        nxt = {}
        for state, (count, path) in dp.items():
            a, b, l = state
            s = ((b - a) % 68, (l - a) % 68)
            if s not in cache:
                cache[s] = list(choices(r, s, w, n, size))
            for z in cache[s]:
                if fixed and any(k != reference[start + i][1] for i, (p, v, k) in enumerate(z)):
                    continue
                moves = tuple(((a + p) % 68, k) for p, v, k in z)
                t, out = emit(r, state, moves)
                assert "".join(out) == w * n
                old, prior = nxt.get(t, (0, ()))
                new = path + moves
                if prior and key(prior) != key(reference[: start + size]):
                    new = prior
                nxt[t] = (old + count, new)
        dp = nxt
        start += size
        print(w, len(dp), sum(c for c, path in dp.values()), flush=True)
    return dp[end]


def main():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    x, end, text = example()[0]
    for fixed in [True, False]:
        n, y = test(r, x, end, fixed)
        t, w = emit(r, (0, 0, 0), y)
        assert t == end and "".join(w) == text
        print("fixed", fixed, "paths", n, "different inputs", key(x) != key(y), flush=True)
        print("differences", [(i + 1, a, b) for i, (a, b) in enumerate(zip(x, y)) if a != b][:6])


if __name__ == "__main__":
    main()
