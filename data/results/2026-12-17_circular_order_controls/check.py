"""Exact circular adjacent-pair control, with no third-party dependencies."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]


def rotations(s):
    return (s[i:] + s[:i] for i in range(len(s)))


def pairs(s):
    return Counter(zip(s, s[1:] + s[:1]))


def distinct_orders(s):
    count = Counter(s)
    anchor = min(count, key=lambda x: (count[x], x))
    edges = defaultdict(dict)
    for (a, b), c in pairs(s).items():
        edges[a][b] = c
    found = set()
    path = [anchor]

    def visit():
        row = edges[path[-1]]
        if len(path) == len(s):
            if row.get(anchor, 0):
                copy = tuple(path)
                found.add(min(t for t in rotations(copy) if t[0] == anchor))
            return
        for b, c in row.items():
            if c:
                row[b] -= 1
                path.append(b)
                visit()
                path.pop()
                row[b] += 1

    visit()
    assert min(t for t in rotations(s) if t[0] == anchor) in found
    assert all(pairs(t) == pairs(s) for t in found)
    return found


def matches(s, k):
    return sum(a == b for a, b in zip(s, s[k:] + s[:k]))


def score(s):
    return matches(s, 17), max(matches(s, k) for k in range(2, len(s) // 2 + 1))


def fields(file, locus):
    line, = [line for line in (ROOT / file).read_text().splitlines()
             if line.startswith(f"<{locus},")]
    return tuple(re.sub(r"<[^>]+>", "", line).strip().split("."))


def check():
    measured = ROOT / "scripts/box/wheel/data/angle_rings.json"
    ring = tuple(json.loads(measured.read_text())["rings"]["2"]["texts"])
    assert len(ring) == 68
    circles = distinct_orders(ring)
    scores = sorted(score(s) for s in circles)
    assert score(ring) == (66, 66) and scores == [(64, 68), (66, 66)]
    for s in sorted(circles):
        s = max(t for t in rotations(s) if t[:8] == ring[:8])
        print("wheel:", "".join(s[k] for k in (8, 25, 42, 59)), score(s))

    raw = fields("data/ZL3b-n.txt", "f57v.3")
    assert len(raw) == 68 and raw.count("[d:j]") == 1
    for branch, expected in [("d", (210, 64, 4, 10)), ("j", (840, 62, 16, 40))]:
        s = tuple(branch if t == "[d:j]" else t for t in raw)
        ref = score(s)
        c = distinct_orders(s)
        result = (len(c), ref[0],
                  sum(score(t)[0] >= ref[0] for t in c),
                  sum(score(t)[1] >= ref[1] for t in c))
        assert result == expected and ref[0] == ref[1]
        print("ZL", branch, "orders, matches at 17, tails at 17 and max:", result)

    # Recreate the published nine-field recut from the native IT2a fields.
    # This is a regression for rotation, not a second transcription oracle.
    n = before = after = 0
    for locus, expected in [("f68v1.1", 8), ("f68v1.2", 2)]:
        s = fields("data/IT2a-n.txt", locus)
        assert len(s) == 38
        recut = s[9:] + s[:9]
        assert pairs(s) == pairs(recut)
        assert distinct_orders(s) == distinct_orders(recut)
        assert len(distinct_orders(s)) == expected
        before += sum(a == b for a, b in zip(s, recut))
        after += sum(a == b for a, b in zip(s, recut[-9:] + recut[:-9]))
        n += len(s)
    assert (n, before, after) == (76, 1, 76)
    print("f68v1: same-position agreement before/after restoring the cut:", before, after, "/", n)


if __name__ == "__main__":
    check()
