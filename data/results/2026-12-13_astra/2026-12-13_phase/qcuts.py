"""Exploit q as a forced step boundary without relying on spaces."""

from collections import Counter

from cut_check import prefix
from same_word import copies, relative
from split import Discs, Split, cut, fragments, layout


def contexts(rows):
    for l, s in rows:
        x = "".join(s)
        chunks = x.split("q")
        for i in range(1, len(chunks) - 1):
            if chunks[i] != "okeedy":
                continue
            yield l, ("q" + chunks[i - 1] if i > 1 else ""), ("q" + chunks[i + 1] + "q" if i < len(chunks) - 2 else "q")


def test(r, rows):
    assert not any("q" in w[1:] for options in r.edges.values() for w, t in options)
    keys = {relative(z) for s, t, z in copies(r.walk, "qokeedy", r.start, 3)}
    moves = {k: set() for k in keys}
    moves[None] = set()
    for s in r.start:
        for path, t, a in r.walk(s, "qokeedy"):
            k = relative([path])
            if k in keys:
                moves[k].add((s, t))
            moves[None].add((s, t))
    counted = Counter()
    common = keys.copy()
    examples = []
    for l, before, after in contexts(rows):
        if not before and after == "q":
            continue
        left = r.run(before, r.start)
        right = {s for s in r.start if prefix(r, [s], after)}
        possible = {k for k, pairs in moves.items() if any(s in left and t in right for s, t in pairs)}
        if None not in possible:
            continue
        counted.update(possible)
        if not common <= possible:
            common &= possible
            examples.append((l, before, after, sorted(common)))
    print("support", counted, "common", common)
    print("examples", examples)


def main():
    rows = list(fragments())
    print("contexts", len(list(contexts(rows))))
    for pair in [(43, 52), (46, 52)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
        test(r, rows)


if __name__ == "__main__":
    main()
