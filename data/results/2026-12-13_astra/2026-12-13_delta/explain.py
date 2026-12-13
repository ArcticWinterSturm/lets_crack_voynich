"""Small combinations jointly impossible under a symbol-to-disc function."""

from functools import reduce
from itertools import combinations
from operator import and_

from delta_lines import ALL, TRAIN, Difference, Discs, blocks, cut, fragments, layout, merge, run
from disc_map import MASK


def forced(mask):
    return {i: k for i in range(17) for k in (3, 4) if mask and not mask & ~MASK[i, k]}


def main():
    rows = dict(fragments())
    for runs in [True, False]:
        r = Difference(layout(Discs.drawn(), cut.UNIT, runs), 15)
        m = {w: merge(r.repeat(w, 2 if w in TRAIN[-2:] else 3)) for w in TRAIN}
        print("all", forced(reduce(and_, m.values())), flush=True)
        for l in ["f108v.40", "f86v3.3", "f75r.38", "f77r.42", "f77r.29"]:
            m[l] = run(r, blocks(rows[l]), dict.fromkeys(r.start, ALL))[0]
        for name, value in m.items():
            print(name, value.bit_count(), forced(value))
        for n in range(2, 7):
            conflicts = [group for group in combinations(m, n) if not reduce(and_, (m[x] for x in group))]
            if conflicts:
                print("smallest", conflicts[:10])
                break
        print("lines", reduce(and_, [m[l] for l in m if l.startswith("f")]).bit_count())


if __name__ == "__main__":
    main()
