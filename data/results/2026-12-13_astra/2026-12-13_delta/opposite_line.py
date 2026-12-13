"""Can the complete qokeedy example ever force the double-letter rule to do anything?"""

from collections import defaultdict

from delta_lines import Discs, cut, layout
from same_word import relative
from split import Split, copies, fragments


class Constrained(Split):
    def __init__(self, r, h, mode):
        self.edges = defaultdict(list)
        self.options = defaultdict(list)
        self.start = {(s, None) for s in r.start}
        for (s, c), moves in r.options.items():
            for last in [None, 3, 4]:
                if last is not None and (s[1] - h - (0 if last == 3 else s[0])) % 68:
                    continue
                for w, t, p, a, k in moves:
                    d = (p - s[1] + h) % 68
                    if last is not None and d % 17 == 0:
                        if mode == "none":
                            continue
                        if mode != "free" and d != 34:
                            continue
                        if mode == "switch" and last == k:
                            continue
                        if mode == "stay" and last != k:
                            continue
                    self.edges[(s, last), c].append((w, (t, k)))
                    self.options[(s, last), c].append((w, (t, k), p, a, k))


def routes(r, row):
    prefix = "".join(row[:2])
    triple, bridge, double = row[2], row[5], row[6]
    suffix = "".join(row[8:])
    assert prefix + triple * 3 + bridge + double * 2 + suffix == "".join(row)
    starts = r.run(prefix, r.start)
    if not starts:
        return set()
    ends = {t for _, t, _ in copies(r.walk, triple, starts, 3)}
    if not ends:
        return set()
    middle = r.run(bridge, ends)
    good = {s for s, t, z in copies(r.walk, double, middle, 2) if r.run(suffix, [t])}
    valid = {s for s in ends if r.run(bridge, [s]) & good}
    return {relative(z) for s, t, z in copies(r.walk, triple, starts, 3) if t in valid}


def main():
    row = next(z for l, z in fragments() if l == "f108v.40" and z.count("qokeedy") >= 3)
    print(row)
    for atom, runs in [(cut.UNIT, False), (cut.UNIT, True), (cut.SIGN, True)]:
        rings = layout(Discs.drawn(), atom, runs)
        for h in range(68):
            r = Split(rings, (h, h))
            if not r.run("".join(row), r.start):
                continue
            base = routes(r, row)
            if not base:
                continue
            print(atom, runs, h, "free", sorted(base), flush=True)
            for mode in ["free", "opposite", "switch", "stay", "none"]:
                z = routes(Constrained(r, h, mode), row)
                assert z <= base
                if mode == "free":
                    assert z == base
                print(mode, len(z), sorted(z), flush=True)


if __name__ == "__main__":
    main()
