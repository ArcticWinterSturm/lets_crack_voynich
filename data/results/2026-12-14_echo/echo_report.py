"""Repetition with an unrestricted choice of copies and with a moving window."""

import subprocess
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

from echo_data import A, B, C


def paths(directory, h, w, n):
    return [tuple(map(int, l.split())) for l in (directory / "routes" / f"{h}-{w}-{n}").read_text().splitlines()]


def normalized(seq, n):
    size = (len(seq) - 1) // n
    assert len(seq) == size * n + 1
    key = []
    current = 0
    for d in seq[:-1]:
        current = (current + d) % 17
        key.append((current - seq[0]) % 17)
    assert key == key[:size] * n
    return tuple(key[:size])


def fits(seq, speeds, opposite=False):
    x = 131071
    for i, d in enumerate(seq):
        if i and opposite and d % 17 == 0:
            if d != 34:
                return False
            continue
        tmp = 0
        for a in speeds:
            diff = (d - a + 102) % 68 - 34
            tmp |= x << diff if diff >= 0 else x >> -diff
        x = tmp & 131071
        if not x:
            return False
    return True


def main():
    directory = Path(sys.argv[1])
    rows = defaultdict(dict)
    raw = subprocess.check_output(
        [directory / "echo_scan", directory / "slots", directory / "repeats", directory / "routes"], text=True
    )
    for line in raw.splitlines():
        h, s, w, n, *fields = line.split()
        rows[int(h), int(s)][w] = tuple(map(int, fields))
    assert len(rows) == 68 * 69
    print("settings", 68 * 68, "free offsets", 68)
    for m, label in enumerate(["outputs", "same inputs", "outputs with q", "same inputs with q"]):
        for free in (False, True):
            subset = [z for (h, s), z in rows.items() if (s == -1) == free]
            print(
                label,
                "free" if free else "uniform",
                "A B C",
                *[sum(z[w][m] for z in subset) for w in [A, B, C]],
                "joint",
                sum(all(z[w][m] for w in [A, B, C]) for z in subset),
            )
    print("at offset 32 columns in same order")
    for s in [-1, 12, 13]:
        for w in [A, B, C]:
            print(s, w, *rows[32, s][w])
    for h in range(68):
        for w in [A, B, C]:
            seqs = paths(directory, h, w, 2)
            assert bool(seqs) == bool(rows[h, -1][w][3])
            for speed in range(68):
                assert bool(rows[h, speed][w][3]) == any(fits(seq, [speed]) for seq in seqs)
    print("independent fixed speed comparisons", 68 * 68 * 3)
    candidates = []
    for h in range(68):
        if paths(directory, h, A, 3) and paths(directory, h, C, 2):
            candidates.append(h)
    print("A three times and C twice with closing q", candidates)
    for h in candidates:
        groups = []
        for w, n in [(A, 2), (B, 2), (C, 2), (A, 3), (B, 3)]:
            seqs = paths(directory, h, w, n)
            keys = sorted({normalized(s, n) for s in seqs})
            print(h, w, n, "displacement sequences", len(seqs), "normalized", len(keys), keys)
            if w == A and n == 3:
                repeats = [s for s in seqs if s[1] % 17 == 0]
                print("triple A first input doubled", len(repeats), "second step", sorted({s[1] for s in repeats}))
            groups.append(seqs)
        for opposite in [False, True]:
            speedsets = list(combinations(range(68), 2))
            initial = len(speedsets)
            for seqs in sorted(groups[:4], key=len):
                speedsets = [ab for ab in speedsets if any(fits(seq, ab, opposite) for seq in seqs)]
            first = len(speedsets)
            speedsets = [ab for ab in speedsets if any(fits(seq, ab, opposite) for seq in groups[4])]
            print(
                h,
                "opposite override",
                opposite,
                "tested",
                initial,
                "with triple A",
                first,
                "also triple B",
                len(speedsets),
                "includes 0/17",
                (0, 17) in speedsets,
            )


if __name__ == "__main__":
    main()
