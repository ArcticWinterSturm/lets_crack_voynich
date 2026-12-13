from blind import *
from collections import defaultdict


def scores(v, seq, tags, words, k, m, starts, mode):
    rows = [r for r, (n, _) in zip(seq, tags) if n % 2]
    pages = [n for n, _ in tags if n % 2]
    flat = np.concatenate(rows)
    positions = v @ k % 17
    matrix = np.tile(positions[flat], (201, 1))
    cells = defaultdict(list)
    i = 0
    for j, row in enumerate(rows):
        for item in row:
            x = words[item]
            cell = {"line": (j,), "seam": (pages[j], x[0], x[-1]), "anchor": (pages[j], v[item, 0])}[mode]
            cells[cell].append(i)
            i += 1
    rng = np.random.default_rng(411)
    for indices in cells.values():
        if len(indices) > 1:
            matrix[1:, indices] = rng.permuted(matrix[1:, indices], axis=1)
    keep = np.ones(len(flat) - 1, dtype=bool)
    keep[np.cumsum(list(map(len, rows)))[:-1] - 1] = False
    y = m[np.diff(matrix, axis=1)[:, keep] % 17]
    b = np.where(starts, 17, np.roll(y, 1, axis=1))
    a = np.where(starts, 17, np.roll(b, 1, axis=1))
    vals = (cost[a, b, y] - uni[y]).mean(1)
    return vals[0], np.quantile(vals[1:], [0, 0.5, 1])


def study(hand):
    v, rows, tags, words, _ = dataset(hand, "tall")
    orig = message()
    for seed in [42, 43, 44, 45, None]:
        if seed:
            rng = np.random.default_rng(seed + int(hand) * 200)
            abc = rng.permutation(17)
            sample, target, key = control(v, rows, rng, abc[orig[(seed - 42) * 21000 + 101000 :]], 0.05)
            truth = np.argsort(abc)[np.concatenate([t for t, (p, l) in zip(target, tags) if p % 2])]
        else:
            sample = rows
        k, m, pred, order, val, s, rankval = solve(v, sample, tags)
        print(
            hand,
            seed,
            k,
            "".join(ABC[i] for i in m),
            len(set(m)),
            len(pred),
            round(val, 3),
            round(rankval, 3),
            flush=True,
        )
        if seed:
            print("match", np.mean(pred == truth))
            assert np.mean(pred == truth) >= 0.75
        for mode in ["seam", "line", "anchor"]:
            score, null = scores(v, sample, tags, words, k, m, s, mode)
            print(mode, round(score, 3), null.round(3), flush=True)
            if seed:
                assert score > null[-1]
        print(
            " ".join("".join(ABC[x] for x in chain) for chain in np.split(pred, np.flatnonzero(s)[1:])[:12]), flush=True
        )


if __name__ == "__main__":
    for h in sys.argv[1:]:
        study(h)
