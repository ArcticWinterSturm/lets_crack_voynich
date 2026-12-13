"""Which parts of a repeated trajectory can be held fixed?"""

from collections import Counter

from split import Discs, Split, cases, copies, cut, layout


def keys(r, word, n):
    counts = Counter()
    shapes = set()
    sample = None
    for s, t, series in copies(r.walk, word, r.start, n):
        r.verify(s, t, series)
        shape = tuple((p - series[0][0][0]) % 17 for p, w, k in series[0])
        shapes.add(shape)
        if sample is None:
            sample = (s, series)
        counts["any"] += 1
        if len({tuple(k for p, w, k in steps) for steps in series}) == 1:
            counts["discs"] += 1
        if len({tuple(p for p, w, k in steps) for steps in series}) == 1:
            counts["spokes"] += 1
        if len({tuple((p, k) for p, w, k in steps) for steps in series}) == 1:
            counts["both"] += 1
        if len({(p % 17, k) for steps in series for p, w, k in steps}) == len(set(shape)):
            counts["function"] += 1
    return counts, shapes, sample


def main():
    words = list(dict.fromkeys(w for l, w, a, b in cases())) + ["qokeey"]
    for pair in [(43, 52), (46, 52)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
        for word in words:
            counts, shapes, _sample = keys(r, word, 2 if word == "qokeey" else 3)
            print(
                pair,
                word,
                *[counts[x] for x in ("any", "discs", "spokes", "both", "function")],
                len(shapes),
                sorted(shapes)[:2],
                flush=True,
            )


if __name__ == "__main__":
    main()
