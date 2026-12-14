"""Write the cut wheel and disjoint frequency strata, preserving every q pair."""

import random
import sys
from collections import Counter
from pathlib import Path

from flow_data import compact
from orbit_data import Mirror, qwindows
from orientation import corpus


def strata(src):
    return Counter(w for _, _, z in corpus(src) for w in qwindows(compact("".join(z))))


def main():
    directory = Path(sys.argv[1])
    table = Mirror(False).rings
    with (directory / "slots").open("w") as stream:
        for i in [1, 3, 4]:
            for a, b in table[i]:
                print(compact(a) or "_", compact(b) or "_", file=stream)
    rng = random.Random(571468)
    pairs = [(0, 0)] + rng.sample([(i, j) for i in range(68) for j in range(68) if i or j], 39)
    with (directory / "turns").open("w") as stream:
        for p, (i, j) in enumerate(pairs):
            print(p, i, j, file=stream)
    x = strata("remotefox")
    y = strata("zl")
    for s, values in enumerate([x, y]):
        print("reading", s, "types", len(values), "windows", sum(values.values()))
        with (directory / f"strata{s}").open("w") as stream:
            for w in sorted(values, key=lambda w: (-values[w], w)):
                n = values[w]
                print(0 if n >= 5 else 1 if n >= 2 else 2, n, w, file=stream)
    print(
        "different counts",
        len((x - y) + (y - x)),
        "different frequent types",
        sorted({w for w in x if x[w] >= 5} ^ {w for w in y if y[w] >= 5}),
    )
    for loc, _, z in corpus():
        if "qockhey" in qwindows(compact("".join(z))):
            print("qockhey", loc)


if __name__ == "__main__":
    main()
