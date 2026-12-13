"""Does the number of i strokes in final ai+n vary with the two edges of the group?"""

import re
from collections import Counter, defaultdict

import numpy as np
from initial_units import read
from lines import GLYPHS


def sites(rows):
    for i, r in enumerate(rows):
        if r["noise"] != "-":
            continue
        hit = re.fullmatch(r"(.*?)a(i{1,3})n", r["written"])
        if not hit:
            continue
        a, b = hit.groups()

        def flank(delta, r=r, i=i):
            if r["before" if delta < 0 else "after"] == "|":
                return "|"
            if (i + delta) < 0 or i + delta >= len(rows):
                return None
            other = rows[i + delta]
            if other["noise"] != "-" or any(r[k] != other[k] for k in ("page", "locus", "part")):
                return None
            return GLYPHS.findall(other["written"])[-1 if delta < 0 else 0]

        yield (r["page"], a, len(b), flank(-1), flank(1))


def evaluate(data, side, keep_ends, contrast):
    cells = defaultdict(list)
    for p, a, n, l, r in data:
        if n not in contrast or l is None or r is None:
            continue
        if not keep_ends and "|" in (l, r):
            continue
        cells[p, a].append((n == contrast[1], l if side == "before" else r))
    cells = [
        v for v in cells.values() if len(set(v)) > 1 and len({x for x, c in v}) == 2 and len({c for x, c in v}) >= 2
    ]
    chars = sorted({c for v in cells for _, c in v})
    trials = 4999
    rng = np.random.default_rng(864)
    scores = np.zeros((trials + 1, len(chars)))
    totals = Counter()
    for v in cells:
        m = np.tile([x for x, c in v], (trials + 1, 1))
        m[1:] = rng.permuted(m[1:], axis=1)
        for c in sorted({c for x, c in v}):
            ix = [i for i, (x, k) in enumerate(v) if k == c]
            scores[:, chars.index(c)] += m[:, ix].sum(axis=1) - len(ix) * m[0].mean()
        totals.update(v)
    # Symmetric sum of squared deviations, standardised by permutation variance.
    z = scores / np.maximum(scores.std(axis=0), 0.00001)
    statistic = (z * z).sum(axis=1)
    best = np.argsort(-abs(z[0]))[:4]
    print(
        contrast,
        side,
        "ends" if keep_ends else "inside",
        len(cells),
        sum(map(len, cells)),
        int(np.sum(statistic[1:] >= statistic[0] - 1e-8)),
        [
            (
                chars[i],
                totals[False, chars[i]],
                totals[True, chars[i]],
                round(float(scores[0, i]), 1),
                round(float(z[0, i]), 2),
            )
            for i in best
        ],
    )


if __name__ == "__main__":
    data = list(sites(read()))
    print("all", Counter(n for p, a, n, l, r in data))
    for contrast in [(1, 2), (2, 3)]:
        for keep in [True, False]:
            for side in ["before", "after"]:
                evaluate(data, side, keep, contrast)
