"""Find small incompatible sets of observations for a fixed routing table."""

from collections import Counter
from functools import reduce
from itertools import combinations
from operator import and_

from both import copies
from constraints import orbit
from disc_map import ALL, Discs, Split, blocks, cut, fragments, layout


def main():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    starts = {(s, 0): ALL for s in r.start}
    seqs = {w: [(w, 3)] for w in ["chol", "okaiin", "qokedy", "ytaiin", "sheol", "qokeedy"]}
    seqs["qokchy"] = [("qokchy", 2)]
    seqs["qokeey"] = [("qokeey", 2)]
    seqs["f79"] = [("shey", 1), ("qokedy", 3), ("dar", 1)]
    seqs["f104"] = [("shor", 1), ("sheol", 3), ("qokchedy", 1)]
    rows = dict(fragments())
    s = rows["f108v.40"]
    seqs["f108"] = [("".join(s[:2]), 1), (s[2], 3), (s[5], 1), (s[6], 2), ("".join(s[8:]), 1)]
    u = rows["f86v3.3"]
    seqs["f86"] = [(u[0], 1), (u[1], 3), ("".join(u[4:]), 1)]
    masks = {}
    for name, seq in seqs.items():
        masks[name] = orbit(blocks(r, starts, seq)[1])
    print("counts", {name: m.bit_count() for name, m in masks.items()})
    for k in range(1, len(seqs) + 1):
        fail = [s for s in combinations(seqs, k) if reduce(and_, (masks[n] for n in s)) == 0]
        if fail:
            print("smallest", fail[:6])
            for s in combinations(fail[0], k - 1):
                print(s, reduce(and_, (masks[n] for n in s), ALL).bit_count())
            break
    shapes = Counter()
    for s, t, z in copies(r.walk, "qokchy", r.start, 2):
        shapes[tuple("".join(str(k) for p, w, k in steps) for steps in z)] += 1
    print(shapes)


if __name__ == "__main__":
    main()
