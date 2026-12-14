"""Reopen the qoty assignment before imposing any word list."""

import json
import subprocess
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from join_hold import alternatives
from joined import compact, corpus, solve


def sites(known):
    rows = defaultdict(list)
    for loc, _, z in corpus():
        ws = [compact(w) for w in z]
        for a, b, c in zip(ws, ws[1:], ws[2:]):
            if not (a.startswith("q") and b.startswith("q") and c.startswith("q")):
                continue
            if ("q" in a[1:] or "q" in b[1:]) or ((a in known) == (b in known)):
                continue
            x, y, side = (a, b, 1) if a in known else (b, a, 0)
            if len(y) <= 8:
                rows[y].append((loc, x, side))
    return {w: obs for w, obs in rows.items() if len(obs) >= 2}


def absolute(path, h, word, obs, groups):
    requests = []
    for loc, x, side in obs:
        a, b = (x, word) if side else (word, x)
        for key in [None] + sorted(groups[x]):
            k = "".join(chr(65 + l) for l in key) if key else "-"
            requests.append(f"{a} {b} {1 - side} {k}")
    raw = subprocess.check_output(
        [path / "join_abs", str(h)], input=(path / "unit00").read_text() + "\n".join(requests) + "\n", text=True
    )
    lines = iter(raw.splitlines())

    def take():
        return {tuple(ord(c) - 65 for c in s) for s in next(lines).split()}

    free = []
    for loc, x, side in obs:
        free.append(take())
        for key in sorted(groups[x]):
            assert take() == groups[x][key]
    assert next(lines, None) is None
    print("free normalized", list(map(len, free)), "intersection", len(set.intersection(*free)), flush=True)


def main(path):
    data = json.loads((path / "joined.json").read_text())
    rows = sites(set(data[0][4]))
    print("new repeated groups", len(rows), "sites", sum(map(len, rows.values())), flush=True)
    for h in [13, 19]:
        print("offsets", h, 32, flush=True)
        get = alternatives(h, 1)
        records = [(i, r) for i, r in enumerate(data) if r[0] == [h, 32]]
        for w, obs in rows.items():
            options = {}
            groups = {}
            for loc, x, s in obs:
                keys = {tuple(k) for _, (p, b, op, _, _) in records for k in (op[x] if x in op else [b[x]])}
                tab = {k: get(x, k, w)[s] for k in keys}
                options[loc] = set.union(*tab.values())
                if w == "qoty":
                    assert x not in groups
                    groups[x] = tab
                    print("context", loc, x, s, len(keys), len(options[loc]), flush=True)
                    if h == 19:
                        print("input set", loc, sorted(options[loc]))
            print(w, len(obs), len(set.intersection(*options.values())), flush=True)
            if w != "qoty":
                continue
            absolute(path, h, w, obs, groups)
            conflicts = []
            for n in range(1, len(options) + 1):
                for siteset in combinations(options, n):
                    if not set.intersection(*(options[t] for t in siteset)) and not any(
                        s.issubset(siteset) for s in conflicts
                    ):
                        print("minimal conflict", *siteset)
                        conflicts.append(set(siteset))
            totals = Counter()
            for i, (p, b, op, edges, wit) in records:
                op = {v: list(map(tuple, ks)) for v, ks in op.items()}
                edges = {(x, y): {(tuple(k), tuple(l)) for k, l in pairs} for x, y, pairs in edges}
                opts = set.intersection(*(set.union(*(v[k] for k in op[x])) for x, v in groups.items()))
                count = 0
                for k in opts:
                    use = op | {x: [l for l in op[x] if k in d[l]] for x, d in groups.items()}
                    c, _ = solve(use, edges)
                    if c:
                        count += 1
                        totals["solutions"] += c
                print("base", i, "candidates", len(opts), "joint", count)
                totals["passing"] += int(count > 0)
            print("pass", totals["passing"], "of", len(records), "tables", totals["solutions"], flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
