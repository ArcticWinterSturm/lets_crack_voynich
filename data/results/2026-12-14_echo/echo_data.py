"""Generate cut tables and check the manuscript fragments by locus without spaces."""

import itertools
import re
import sys
from collections import Counter
from pathlib import Path

from flow_data import compact, corpus
from mirror import Discs, cut, layout

A, B, C = "qokeedy", "qokedy", "qokeey"


def blocks(reading="remotefox"):
    for l, _, z in corpus(reading):
        x = compact("".join(z))
        pos = [m.start() for m in re.finditer("q", x)]
        for a, b in itertools.pairwise(pos):
            w = x[a:b]
            if w in [A, B, C]:
                yield l, x[:a], w, x[b:]


def main():
    directory = Path(sys.argv[1])
    (directory / "routes").mkdir(exist_ok=True)
    for atom in [cut.UNIT, cut.SIGN, cut.GLYPH]:
        for runs in [0, 1]:
            table = layout(Discs.drawn(), atom, runs)
            for raw in [0, 1]:
                path = directory / f"{atom}{runs}{raw}"
                with path.open("w") as stream:
                    for k in [1, 3, 4]:
                        for pair in table[k]:
                            print(*[(s if raw else compact(s)) or "-" for s in pair], file=stream)
    (directory / "slots").write_text((directory / "unit00").read_text().replace("-", "_"))
    expected = {
        "f108r.6": C * 2 + A,
        "f108v.40": A * 3 + "qotey" + C * 2,
        "f111r.29": "keeochralar" + A + "q",
        "f111v.30": C + "qetN",
        "f77v.42": C + "qokallched",
        "f75r.13": B * 3 + "q",
        "f75r.38": A * 2 + B * 2 + A,
        "f77r.42": A + "qotedy" + A * 2 + C,
    }
    for reading in ("remotefox", "zl"):
        seen = set()
        for loc, _, z in corpus(reading):
            if loc in expected and expected[loc] in compact("".join(z)):
                print(reading, loc, " ".join(z))
                seen.add(loc)
        assert seen == set(expected)
    rows = list(blocks())
    freq = Counter(w for l, a, w, b in rows)
    print("intervals", len(rows), "counts", freq.most_common())
    with (directory / "repeats").open("w") as stream:
        for w in [A, B, C]:
            twice = [l for l, a, v, b in rows if v == w and b.startswith(w)]
            closed = [l for l, a, v, b in rows if v == w and b.startswith(w + "q")]
            print(w, len(twice), file=stream)
            print(w, "adjacent", len(twice), "closing q", len(closed), "locations", *closed)
    print(
        "pairs with clipped end",
        Counter(w + "-" + t for l, a, w, b in rows for t in (A, B, C) if b.startswith(t)).most_common(),
    )


if __name__ == "__main__":
    main()
