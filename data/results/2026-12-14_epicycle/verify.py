"""Small direct searches for the clock and band solvers, plus manuscript cross-checks."""

import subprocess
import sys
from functools import lru_cache
from pathlib import Path

from band_report import read
from orbit_data import clock
from orbit_grid import write

ARCS = [
    (0, 0, 66, "q"),
    (0, 1, 3, "qo"),
    (1, 0, 0, "qy"),
    (0, 0, 38, "o"),
    (1, 1, 15, "e"),
    (0, 1, 2, "oe"),
    (0, 0, 67, "e"),
    (1, 0, 52, "a"),
]
WORDS = ["q", "qo", "qoe", "qoea", "qee", "qy", "qoqoe", "qoz"]


def edges(x, i, s):
    for u, v, d, w in ARCS:
        if s is not None and u != s:
            continue
        if i == len(x):
            if w.startswith("q"):
                yield v, d, i + 1
        elif x.startswith(w, i):
            yield v, d, i + len(w)


def brute(x, steps):
    def visit(i, s, t, j):
        if i > len(x):
            return True
        for v, d, n in edges(x, i, s):
            k = (j + d - steps[t]) % 68
            if k < 17 and visit(n, v, (t + 1) % 68, k):
                return True
        return False

    return sum(visit(0, None, t, j) for t in range(68) for j in range(17))


def band(x, origin, width):
    @lru_cache(None)
    def visit(i, s, j):
        if i > len(x):
            return True
        for v, d, n in edges(x, i, s):
            for step in range(origin, origin + width + 1):
                k = (j + d - step) % 68
                if k < 17 and visit(n, v, k):
                    return True
        return False

    return any(visit(0, None, j) for j in range(17))


def main():
    directory = Path(sys.argv[1])
    subprocess.run([directory / "verify", directory], check=True)
    table = directory / "tiny"
    with table.open("w") as stream:
        for a in ARCS:
            print(*a, file=stream)
    items = directory / "examples"
    with items.open("w") as stream:
        for i, x in enumerate(WORDS):
            print(i, 1, x, file=stream)
    rules = {"fixed": clock(3), "back": clock(67), "variable": clock(31, 13, 0.75), "reversal": clock(1, 7, 0.5)}
    write(directory / "toy-rules", rules.items())
    result = subprocess.check_output([directory / "orbit", table, items, directory / "toy-rules"], text=True)
    assert len(result.splitlines()) == len(WORDS) * len(rules)
    for line in result.splitlines():
        key, i, _, _, _, hit, mass = line.split()
        expected = brute(WORDS[int(i)], rules[key])
        assert int(mass) == expected and bool(int(hit)) == bool(expected)
    print("direct schedule checks", len(result.splitlines()))
    test = subprocess.check_output([directory / "band", table, items, "0"], text=True)
    count = 0
    for a in [0, 2, 12, 17, 31, 52, 63, 67]:
        for w in [0, 1, 5, 11, 22, 32, 52]:
            mask = max(int(s) for _, v, b, s in map(str.split, test.splitlines()) if int(v) == a and int(b) <= w)
            for i, x in enumerate(WORDS):
                assert bool(mask >> i & 1) == band(x, a, w)
                count += 1
    print("direct band checks", count)
    _, words, bands = read(directory)
    with (directory / "replay").open("w") as stream:
        for w in words:
            print(w, file=stream)
    result = subprocess.check_output(
        [directory / "gap", directory / "slots", directory / "replay", directory / "gap-rules"], text=True
    )
    for line in result.splitlines():
        i, *support = map(int, line.split())
        if i not in (0, 40, 41):
            continue
        key = {0: (32, 13), 40: (32, 12), 41: (52, 27)}[i]
        bits = bands[key][0][1]
        assert len(support) == len(words)
        assert all(bool(n) == bool(bits >> j & 1) for j, n in enumerate(support))
        print("forward and backward", key, "agree on", len(words), "types")


if __name__ == "__main__":
    main()
