"""Counterfactual substitutions at qok and qot. Both remote edges can be clipped."""

import re
import subprocess
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from joined import corpus
from qoty_core import arcs, fragments

FULL = (1 << 136) - 1


def reader(t):
    # For each emission and destination store a bit mask of its sources.
    def build(reverse):
        matrix = defaultdict(lambda: defaultdict(int))
        for (u, _), ls in t.items():
            for v, d, z in ls:
                if reverse:
                    matrix[z[::-1]][u] |= 1 << v
                else:
                    matrix[z][v] |= 1 << u
        ready = defaultdict(int)
        for z, rows in matrix.items():
            for n in range(1, len(z) + 1):
                for bits in rows.values():
                    ready[z[:n]] |= bits
        maximum = max(map(len, matrix))

        @lru_cache(maxsize=200000)
        def reach(x):
            if not x:
                return FULL
            mask = ready.get(x, 0)
            for i in range(1, min(maximum + 1, len(x))):
                rows = matrix.get(x[:i])
                if not rows:
                    continue
                targets = reach(x[i:])
                if targets:
                    for v, m in rows.items():
                        if (targets >> v) & 1:
                            mask |= m
                if mask == FULL:
                    break
            return mask

        return reach

    left = build(True)
    right = build(False)
    return left, right


def measure(offsets, sites, windows, path):
    left, right = reader(arcs(offsets))
    for n in windows:
        cnt = Counter()
        ex = []
        queries = []
        expected = []
        switches = Counter()
        for loc, a, c, b in sites:
            before = a[::-1][:n]
            tail = b[:n]
            src = left(before)
            k = bool(src & right("qok" + tail))
            t = bool(src & right("qot" + tail))
            cnt[c, k, t] += 1
            if offsets == (13, 32) and n is None:
                for form, expected_hit in [("qok", k), ("qot", t)]:
                    queries.append(f"{loc} {a}{form}{b}")
                    expected.append(expected_hit)
            if k != t:
                ex.append((loc, before[::-1], "qo" + c, tail, "k" if k else "t"))
            if offsets == (13, 32) and src >> 81 & 1 and right(tail) >> 44 & 1:
                assert k and t
                switches[c] += 1
        print(
            "offsets",
            offsets,
            "width",
            n,
            "both",
            cnt["k", True, True] + cnt["t", True, True],
            "differ",
            len(ex),
            "switch",
            *([dict(switches), sum(switches.values())] if offsets == (13, 32) else ["unmeasured"]),
            flush=True,
        )
        print("counts", cnt)
        if queries:
            text = (path / "unit00").read_text() + "\n".join(queries) + "\n"
            raw = subprocess.check_output([path / "qoty_batch"], input=text, text=True)
            assert [int(r.split()[0]) >= 0 for r in raw.splitlines()] == expected
            print("separate forward checks passed", len(expected))
        for row in ex[:8]:
            print(*row)
    if offsets == (13, 32):
        for tail in ("ef", "eadch", "eadchy"):
            print("right extension", tail, [(w, bool(right(w + tail))) for w in ("qok", "qot")])
        for c in "dslpf":
            ct = Counter()
            for loc, a, q, b in sites:
                src = left(a[::-1])
                ct[bool(src & right("qo" + q + b)), bool(src & right("qo" + c + b))] += 1
            print("replace with", c, ct, flush=True)


def main(path):
    for reading in ("remotefox", "zl"):
        for loc, _, z in corpus(reading):
            if loc in ("f53v.7", "f82v.8", "f104v.4", "f99v.23"):
                print(reading, loc, *z)
    sites = [(l, x[: m.start()], m[0][-1], x[m.end() :]) for l, x in fragments() for m in re.finditer("qo[kt]", x)]
    print("sites", len(sites), Counter(c for l, a, c, b in sites), flush=True)
    for offsets in [(13, 32), (19, 32), (32, 32), (15, 15), (52, 52)]:
        measure(offsets, sites, [3, 8, None] if offsets == (13, 32) else [None], path)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
