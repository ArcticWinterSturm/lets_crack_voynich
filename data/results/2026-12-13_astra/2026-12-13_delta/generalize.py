"""Fixed masks. Matched unseen repeat types versus equally long non-repeats."""

import sys
from itertools import pairwise
from pathlib import Path

from delta_lines import Difference, Discs, cut, layout, run
from fitted import reach
from prediction import data, match


def groups(filename):
    for line in Path(filename).read_text().splitlines():
        bits = line.split()
        runs, shift, flip = map(int, bits[:3])
        keys = list(map(int, bits[-1].split(",")))
        yield runs, shift, flip, keys


def compact(r, keys):
    r.masks = {
        (d, k): sum(1 << j for j, key in enumerate(keys) if 3 + ((key >> d) & 1) == k)
        for d in range(17)
        for k in (3, 4)
    }
    return reach(r, (1 << len(keys)) - 1)


def spec(key, flip):
    return "".join(str(3 + (((key >> (d % 17)) ^ (flip >> (d // 17))) & 1)) for d in range(68))


def cost(key, flip):
    s = spec(key, flip)
    return sum(a != b for a, b in pairwise(s + s[:1]))


def main():
    c, doubles, vocab = data()
    doubles.pop("qokchy")
    pairs = match(c, doubles, vocab)
    tests = list(dict.fromkeys([*doubles, *[b for a, b in pairs], "or", "dy"]))
    print("types events control", len(doubles), sum(doubles.values()), len(pairs), flush=True)
    for runs, shift, flip, keys in groups(sys.argv[1]):
        r = Difference(layout(Discs.drawn(), cut.UNIT, bool(runs)), shift, flip=flip)
        states = compact(r, keys)
        passed = {w: run(r, [(w, 3 if w in ("or", "dy") else 2)], states)[0] for w in tests}
        for j, key in enumerate(keys):
            ok = {w for w in tests if passed[w] >> j & 1}
            if "or" not in ok or "dy" not in ok:
                continue
            print(
                runs,
                shift,
                flip,
                key,
                cost(key, flip),
                len(ok & doubles.keys()),
                sum(doubles[w] for w in ok),
                sum(a in ok and b not in ok for a, b in pairs),
                sum(b in ok and a not in ok for a, b in pairs),
                flush=True,
            )


if __name__ == "__main__":
    main()
