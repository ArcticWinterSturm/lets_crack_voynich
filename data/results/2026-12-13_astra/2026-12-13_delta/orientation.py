"""Absolute spoke candidates and signed distances between neighbouring n units."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache

from box.sources import manuscript
from spoke_length import KEYS, PAT, machine, normal

FULL = (1 << 68) - 1


def rotate(value, d):
    d %= 68
    return ((value << d) & FULL) | (value >> (68 - d))


def mod(value, m):
    out = 0
    while value:
        out |= value & ((1 << m) - 1)
        value >>= m
    return out


def corpus(reading="remotefox"):
    for page in manuscript.pages(reading):
        for line in page.lines():
            start = True
            prev = None
            pieces = []
            for w in line:
                units = w.readings()[0]
                good = units and "?" not in units and not w.uncertain
                if pieces and (prev != w.part or not good):
                    yield line[0].locus, start, pieces
                    start = False
                    pieces = []
                if good:
                    pieces.append("".join(units))
                else:
                    start = False
                prev = w.part
            if pieces:
                yield line[0].locus, start, pieces


def records():
    for loc, initial, parts in corpus():
        x = "".join(parts)
        strokes = [len(z) for z in PAT.findall(x)]
        if not strokes or x.count("n") != len(strokes):
            continue
        yield loc, initial, x, strokes


def lattice(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}
    table = defaultdict(list)
    for (s, c), opts in r.edges.items():
        for d, w, t in opts:
            table[w].append((ids[s], ids[t], d))
    longest = max(map(len, table))

    @lru_cache(12000)
    def incoming(w, mask):
        out = 0
        kept = []
        for a, b, d in table.get(w, ()):
            if b & mask:
                out |= a
                kept.append((a, b, d))
        return out, kept

    def build(x):
        reach = [0] * (len(x) + 1)
        reach[-1] = sum(ids.values())
        edges = defaultdict(list)
        for j in range(len(x), 0, -1):
            if not reach[j]:
                continue
            for i in range(max(j - longest, 0), j):
                w = x[i:j]
                if w not in table:
                    continue
                m, opts = incoming(w, reach[j])
                if m:
                    reach[i] |= m
                    edges[i].append((j, opts))
        return edges

    return ids, build


def angles(x, ids, edges, mode):
    # The tracked angle is the last spoke. The virtual one before the first
    # movement is l-52. For a distance restart it at zero after every n.
    one = mode == "aligned"
    last = mode == "distance"
    table = [defaultdict(int) for _ in range(len(x) + 1)]
    for s, i in ids.items():
        if one and s != (0, 0):
            continue
        start = 16 if one else 0
        table[0][i] = 1 << start
    for i, c in enumerate(x):
        prev = table[i]
        if not prev:
            continue
        reset = last and i > 0 and x[i - 1] == "n"
        for j, opts in edges[i]:
            for a, b, d in opts:
                mask = prev.get(a)
                if mask:
                    table[j][b] |= rotate(1 if reset else mask, d)
    if not table[-1]:
        return []
    out = []
    for i, c in enumerate(x):
        if c != "n":
            continue
        value = 0
        for mask in table[i + 1].values():
            value |= mask
        assert value
        out.append(value)
    return out


def dataset(r):
    ids, build = lattice(r)
    for loc, initial, raw, strokes in records():
        x = normal(raw)
        edges = build(x)
        delta = angles(x, ids, edges, "distance")
        if not delta:
            continue
        origin = angles(x, ids, edges, "origin")
        zero = angles(x, ids, edges, "aligned") if initial else []
        yield loc, initial, raw, strokes, delta, origin, zero


def report(rows):
    print("fragments", len(rows), "line starts", sum(s for l, s, *_ in rows), "aligned", sum(bool(v[-1]) for v in rows))
    for m in (68, 17, 4):
        for mode, idx in [("relative to first", 5), ("aligned", 6), ("distance", 4)]:
            widths = Counter()
            counts = defaultdict(Counter)
            example = defaultdict(list)
            errors = []
            for row in rows:
                loc, initial, _x, obs = row[:4]
                if idx != 4 and not initial:
                    continue
                for j, mask in enumerate(row[idx]):
                    if idx == 4 and not j:
                        continue
                    p = mod(mask, m)
                    widths[p.bit_count()] += 1
                    if p.bit_count() == 1:
                        h = p.bit_length() - 1
                        counts[h][obs[j]] += 1
                        example[h].append((loc, j, obs[j]))
                        if idx == 4 and not h and obs[j] != obs[j - 1]:
                            errors.append((loc, j, obs[j - 1], obs[j]))
            print(m, mode, widths.total(), widths[1], widths[m])
            if idx == 4:
                print("same, different lengths", counts[0].total(), len(errors), errors[:6])
            else:
                bad = [(k, v) for k, v in counts.items() if len(v) > 1]
                print("conflicting positions, min misses", len(bad), sum(v.total() - max(v.values()) for k, v in bad))
                if bad:
                    print("example", bad[0][0], example[bad[0][0]][:6])


def main():
    for k in list(map(int, sys.argv[1:])) or KEYS:
        print(k, flush=True)
        rows = list(dataset(machine(k)))
        report(rows)
        for l, s, x, n, d, o, z in rows:
            if l in ("f77r.36", "f77r.43", "f107r.33", "f113r.50", "f113v.43", "f114v.32"):
                print(l, n, [[v.bit_count() for v in u] for u in [d, o, z]], flush=True)


if __name__ == "__main__":
    main()
