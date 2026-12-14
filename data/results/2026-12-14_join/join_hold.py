"""Score a new written q group followed by q, anchored on one neighbouring input."""

import json
import sys
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from join_lex import reduce_key
from joined import compact, corpus, read_graph


def alternatives(h=13, minimum=2):
    arcs = read_graph(h, 32)
    rev = defaultdict(list)
    src = set(range(136))
    ends = {u for u in src if arcs[u, "q"]}
    for (u, c), row in arcs.items():
        for v, d, z in row:
            rev[v, z[-1]].append((u, d, z[::-1]))

    @lru_cache(None)
    def options(x, key, y):
        # All possible (start state, required preceding index, end state) for the anchor.
        steps = [set() for _ in range(len(x) + 1)]
        for u in src:
            steps[0].add((u, None, u, 0))
        for i, c in enumerate(x):
            for s, j, u, k in steps[i]:
                if k == len(key):
                    continue
                for v, d, z in arcs[u, c]:
                    if k and (key[k - 1] + d) % 17 != key[k]:
                        continue
                    if x.startswith(z, i):
                        steps[i + len(z)].add((s, j if k else (key[0] - d) % 17, v, k + 1))
        left = set()
        right = set()
        for s, j, u, k in steps[-1]:
            if k == len(key):
                right.add((u, key[-1], ()))
                if u in ends:
                    left.add((s, j, ()))

        def search(start, reverse):
            table = rev if reverse else arcs
            w = y[::-1] if reverse else y
            dp = [set() for _ in range(len(w) + 1)]
            dp[0] = start
            for i, c in enumerate(w):
                for u, j, k in dp[i]:
                    for v, d, z in table[u, c]:
                        if not w.startswith(z, i):
                            continue
                        if reverse:
                            dp[i + len(z)].add((v, (j - d) % 17, (j,) + k))
                        else:
                            t = (j + d) % 17
                            dp[i + len(z)].add((v, t, k + (t,)))
            return {k for u, j, k in dp[-1] if len(k) >= minimum and (reverse or u in ends)}

        return search(left, True), search(right, False)

    return options


def main(path):
    data = json.loads((path / "sixteen.json").read_text())
    known = set(data[0][0])
    cases = defaultdict(list)
    for loc, _, z in corpus():
        ws = [compact(w) for w in z]
        for a, b, c in zip(ws, ws[1:], ws[2:]):
            if not (a.startswith("q") and b.startswith("q") and c.startswith("q")):
                continue
            if ("q" in a[1:] or "q" in b[1:]) or ((a in known) == (b in known)):
                continue
            x, y, side = (a, b, 1) if a in known else (b, a, 0)
            if len(y) <= 8:
                cases[x, y, side].append(loc)
    print(
        "pairs",
        len(cases),
        "sites",
        sum(map(len, cases.values())),
        "distinct new",
        len({y for x, y, s in cases}),
        flush=True,
    )
    options = alternatives()
    rows = []
    groups = defaultdict(list)
    for t, (x, y, side) in enumerate(cases):
        keys = {tuple(f[x]) for f, m in data}
        raw = set().union(*(options(x, k, y)[side] for k in keys))
        groups[y].append(raw)
        choices = {reduce_key(k, "second") for k in raw}
        print("row", x, y, side, len(keys), len(choices), *cases[x, y, side], flush=True)
        rows.append(sorted(choices))
    (path / "alternatives.json").write_text(json.dumps(rows))
    shared = []
    for y, occ in sorted(groups.items()):
        raw = set.intersection(*occ)
        if len(occ) > 1 or not raw:
            print("intersection", y, len(occ), len(raw))
        shared.append(sorted({reduce_key(k, "second") for k in raw}))
    print("shared input possible", sum(bool(v) for v in shared), "of", len(shared))
    (path / "shared.json").write_text(json.dumps(shared))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
