"""Refit after reordering the neighbours. Keep the line used to select the example."""

import random
import sys
from collections import Counter

from seam_link import Chain, Discs, Split, close, cut, fragments, layout


def shuffled(rng, book):
    for i, words in book.items():
        row = list(words)
        if i != 4:
            pos = [j for j, x in enumerate(words) if x not in ("chedy", "qokaiin")]
            values = [row[j] for j in pos]
            rng.shuffle(values)
            for j, x in zip(pos, values):
                row[j] = x
        yield row


def main():
    book = {int(loc.split(".")[1]): w for loc, w in fragments() if loc in {f"f83r.{i}" for i in [1, 2, 3, 4, 6]}}
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    _, pairs = close(r, book[4])
    rng = random.Random(830452)
    cache = {}
    counts = Counter()
    for trial in range(40):
        records = list(book.values()) if not trial else list(shuffled(rng, book))
        if len(sys.argv) > 1 and trial not in range(int(sys.argv[1]), int(sys.argv[2])):
            continue
        chain = Chain(r, records, cache=cache)
        if len(sys.argv) > 3:
            if sys.argv[3] == "adjacent":
                from seam_adjacent import collapse

                collapse(chain, "qotal")
            else:
                chain.priority = tuple(sys.argv[3:])
        result = "none"
        if any(not arcs for row in chain.rows for w, arcs in row):
            result = "unreadable"
        else:
            for q, k in sorted({(q, k) for ch, q, k in pairs}):
                chs = {ch: 1 for ch, b, i in pairs if (b, i) == (q, k)}
                domains = {"chedy": chs, "qekaiin": {q: 1 << k}, "qokaiin": {q: 1 << k}}
                try:
                    ans = chain.solve(chain.rows, domains)
                except RuntimeError as err:
                    if str(err) != "search limit":
                        raise
                    result = "undecided"
                    break
                if ans:
                    result = "AAB" if len(q) == 3 else "ABBC"
                    break
        if trial:
            counts[result] += 1
        print(trial, result, chain.visits, flush=True)
    print("controls", sorted(counts.items()))


if __name__ == "__main__":
    main()
