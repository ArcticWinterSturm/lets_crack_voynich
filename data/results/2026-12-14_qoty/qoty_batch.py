"""Count compatible switches and replay the full set of variants on a single fragment."""

import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

from joined import compact, corpus
from qoty_core import arcs


def replay(table, start, steps, mask):
    u = start
    p = 0
    out = ""
    switches = []
    absolute = []
    for j, (d, k) in enumerate(steps):
        if (
            u == 113
            and d == 0
            and j
            and steps[j - 1] == (16, 4)
            and steps[j + 1 : j + 2] == [(46, 3)]
            and out.endswith("q")
        ):
            if mask >> len(switches) & 1:
                k = 7 - k
            switches.append(j)
        p = (p + d) % 68
        absolute.append(p)
        [(u, z)] = [(v, z) for v, b, z in table[u] if b == d and 3 + v % 2 == k]
        out += z
    return out, switches, absolute, u


def replay_absolute(slot, start, steps, mask, switches):
    # Replay from actual inner positions, initially setting the last pointer to zero.
    g, last = divmod(start, 2)
    a = [(-g) % 68, 0] if last else [0, g]
    text = ""
    for j, (d, k) in enumerate(steps):
        if j in switches and mask >> switches.index(j) & 1:
            k = 7 - k
        k -= 3
        p = (a[last] + d) % 68
        h = slot[(d - [13, 32][last]) % 68][0]
        b = slot[(k + 1) * 68 + (p - a[k]) % 68][int(h != "-")]
        text += (h + b).replace("-", "")
        a[k] = p
        last = k
    return text, tuple(a), last


def run(path, raw, locus):
    rows = []
    for loc, _, z in corpus():
        x = "".join(z) if raw else compact("".join(z))
        m = len(re.findall("qo[kt]", x))
        if m:
            rows.append((loc, x, m))
    witnesses = [x for loc, x, m in rows if loc == locus]
    assert len(witnesses) == 1
    table_file = path / ("unit01" if raw else "unit00")
    slots = [l.split() for l in table_file.read_text().splitlines()]
    print("table", table_file.name)
    payload = table_file.read_text() + "".join(f"{loc} {x}\n" for loc, x, m in rows) + "witness " + witnesses[0] + "\n"
    raw = subprocess.check_output([path / "qoty_batch"], input=payload, text=True).splitlines()
    assert len(raw) == len(rows) + 1
    print("total fragments", len(rows), "sites", sum(r[2] for r in rows))
    scores = [list(map(int, l.split())) for l in raw[:-1]]
    for i, tag in enumerate(("clipped", "exact", "tied")):
        counts = Counter()
        for (loc, x, m), r in zip(rows, scores):
            assert m >= r[0] >= r[1] >= r[2]
            k = r[i]
            if k >= 0:
                counts["readable"] += 1
                counts["sites"] += m
                counts["switches"] += k
                counts["one or more"] += k > 0
                counts["all"] += k == m
        print(tag, dict(counts), "maximum", max(r[i] for r in scores))
    label, start, *codes = raw[-1].split()
    assert label == "path"
    steps = [tuple(map(int, s.split(","))) for s in codes]
    graph = arcs()
    table = [[] for _ in range(136)]
    for (u, _), ls in graph.items():
        table[u].extend(ls)
    original, switches, absolute, final = replay(table, int(start), steps, 0)
    assert len(switches) == 4
    x, pointers, last = replay_absolute(slots, int(start), steps, 0, switches)
    assert x == witnesses[0] and original == compact(x)
    print("original", x, "final pointers", pointers, last + 3)
    print(locus, "start state", start, "final", final, "zero-based switch moves", switches)
    print("steps and rings", *codes)
    print("spokes", *absolute)
    print("residues", *(p % 17 for p in absolute))
    variants = set()
    for mask in range(1 << len(switches)):
        out, ix, spokes, u = replay(table, int(start), steps, mask)
        assert (ix, spokes, u) == (switches, absolute, final)
        assert len(out) == len(original) and sum(a != b for a, b in zip(out, original)) == mask.bit_count()
        assert all(a == b or {a, b} == {"k", "t"} for a, b in zip(out, original))
        actual, a, k = replay_absolute(slots, int(start), steps, mask, switches)
        assert compact(actual) == out and (a, k) == (pointers, last)
        assert len(actual) == len(x) and sum(c != d for c, d in zip(actual, x)) == mask.bit_count()
        print(mask, actual)
        variants.add(actual)
    print("distinct outputs", len(variants))
    assert len(variants) == 16


if __name__ == "__main__":
    run(Path(sys.argv[1]), False, "f82v.8")
    run(Path(sys.argv[1]), True, "f104v.4")
