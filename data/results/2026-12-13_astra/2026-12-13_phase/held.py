"""Apply surviving disc assignments to repeat types outside the training set."""

from constraints import constrain, orbit
from disc_map import ALL, merge, repeat
from prediction import data, match


def reps(mask):
    while mask:
        k = (mask & -mask).bit_length() - 1
        yield k
        mask &= ~orbit(1 << k)


def main():
    r, mask = constrain()
    keys = list(reps(mask))
    starts = {(s, 0): ALL for s in r.start}
    c, doubles, vocab = data()
    controls = match(c, doubles, vocab)
    tests = list(dict.fromkeys([*doubles, *[b for a, b in controls]]))
    scores = {w: orbit(merge(repeat(r, starts, w, 2))) for w in tests}
    print(
        "impossible under any surviving assignment",
        [(w, n) for w, n in doubles.items() if not scores[w] & mask and scores[w]],
    )
    for k in keys:
        passed = {w for w in tests if scores[w] >> k & 1}
        print(
            format(k, "017b")[::-1],
            len(passed & doubles.keys()),
            sum(doubles[w] for w in passed),
            sum(a in passed and b not in passed for a, b in controls),
            sum(b in passed and a not in passed for a, b in controls),
            flush=True,
        )


if __name__ == "__main__":
    main()
