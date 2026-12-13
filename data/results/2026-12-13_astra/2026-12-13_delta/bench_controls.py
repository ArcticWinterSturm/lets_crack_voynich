"""Move markers within fragments while keeping the other canonical units in order."""

import random
import sys

from bench import pattern
from bench_lines import LABELS, graph, run
from box.sources import manuscript
from mirror import fragments
from shared import KEYS, machine


def units():
    for page in manuscript.pages():
        for line in page.lines():
            prev = None
            row = []
            for w in line:
                seq = w.readings()[0]
                good = seq and "?" not in seq and not w.uncertain
                if row and (prev != w.part or not good):
                    yield row
                    row = []
                if good:
                    row.extend(seq)
                prev = w.part
            if row:
                yield row


def shuffle(row, rng):
    marked = [u for u in row if u in LABELS]
    ordinary = [u for u in row if u not in LABELS]
    sites = set(rng.sample(range(len(row)), len(marked)))
    a = iter(marked)
    b = iter(ordinary)
    return [next(a) if j in sites else next(b) for j in range(len(row))]


def encode(row):
    return "".join("ABCD"[LABELS.index(u)] if u in LABELS else u for u in row)


def main():
    rows = [row for row in units() if any(u in LABELS for u in row)]
    texts = [encode(row) for row in rows]
    check = [
        "".join(pattern.sub(lambda m: "ABCD"[LABELS.index(m[0])], w) for w in s)
        for l, s in fragments()
        if any(pattern.search(w) for w in s)
    ]
    assert texts == check
    rng = random.Random(5717)
    pools = [texts] + [[encode(shuffle(row, rng)) for row in rows] for _ in range(99)]
    for key in KEYS:
        r = machine(key)
        variants = [(k, graph(r, [k] * 4)) for k in ("idle", "any")]
        results = dict(run(sys.argv[1], pools, variants))
        for name, v in [
            ("idle", results["idle"]),
            ("any", results["any"]),
            ("gain", results["any"] & ~results["idle"]),
            ("loss", results["idle"] & ~results["any"]),
        ]:
            c = v.sum(axis=1)
            print(
                key,
                name,
                int(c[0]),
                int(min(c[1:])),
                round(float(c[1:].mean()), 2),
                int(max(c[1:])),
                int(sum(c[1:] >= c[0])),
                flush=True,
            )


if __name__ == "__main__":
    main()
