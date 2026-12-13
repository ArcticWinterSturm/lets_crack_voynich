"""Summarise Latin alphabet estimates and the actual recovery of a blind control."""

import sys
from pathlib import Path

from box.plaintext import latin17

SOURCES = ["plant-0", "plant-10", "graph-3272-0", "graph-3528-0", "graph-35272-0"]


def accuracy(directory, case, src):
    truth = (directory / src.replace("plant-", "truth-")).read_text().splitlines()
    result = [None] * len(truth)
    for i in [0, 1]:
        stream = (directory / f"decoded-{case}-{src}-{i}").read_text().splitlines()
        for row in stream:
            idx, _, _, plain, _, *steps = row.split()
            assert len(plain) == len(steps)
            assert result[int(idx)] is None
            result[int(idx)] = plain.replace(".", "")
    assert all(x is not None for x in result)
    return latin17.letters_back(result, truth), sum(a == b for a, b in zip(result, truth))


def score(directory, case, src, iteration):
    width = 0
    bits = 0
    noise = []
    keys = []
    for i in [0, 1]:
        rows = (directory / f"{case}-{src}-{i}").read_text().splitlines()
        _, _, _, _, n, w, err, key = next(z.split() for z in rows if z.startswith(f"round {iteration} "))
        width += int(n)
        bits += int(n) * float(w)
        noise.append(round(float(err), 4))
        keys.append(key)
    assert width == 158812
    return round(bits / width, 6), noise, keys


def main():
    directory = Path(sys.argv[1])
    print(
        "case, source, free bits, Latin bits, escape fractions, keys, matching positions, letter recovery, exact fragments"
    )
    for case in sys.argv[2:] or ["first", "reset", "learn", "forget"]:
        for src in (["graph-3272-0", "plant-10"] if case in ["random", "paired", "backward", "single"] else SOURCES):
            free, _, _ = score(directory, case, src, 5)
            bits, eps, keys = score(directory, case, src, 9)
            same = sum(a == b for a, b in zip(*keys))
            extra = []
            if src.startswith("plant") and case in ["first", "learn", "local"]:
                back, hits = accuracy(directory, case, src)
                extra = [round(back, 6), hits]
            print(case, src, free, bits, *eps, *keys, same, *extra)


if __name__ == "__main__":
    main()
