"""Upper bounds even after forgetting order, disc choice, offsets and state."""

from collections import Counter, defaultdict

from context import Reader
from forbidden import factors
from mirror import Discs, cut, fragments, layout


class Loose(Reader):
    def __init__(self, rings):
        self.edges = defaultdict(list)
        self.start = {0}
        pieces = {h + pair[int(bool(h))] for h, _ in rings[1] for k in (3, 4) for pair in rings[k]}
        for w in pieces:
            if w and "@" not in w:
                self.edges[0, w[0]].append((w, 0))


def main():
    rows = ["".join(s) for l, s in fragments() if len("".join(s)) >= 20]
    for atom in (cut.UNIT, cut.SIGN, cut.GLYPH):
        for runs in [True, False]:
            r = Loose(layout(Discs.drawn(), atom, runs))
            states = factors(r)
            counts = Counter()
            hit = 0
            for x in rows:
                bad = {
                    x[i : i + n]
                    for n in range(1, 5)
                    for i in range(len(x) - n + 1)
                    if not states(x[i : i + n]) and states(x[i : i + n - 1]) and states(x[i + 1 : i + n])
                }
                hit += bool(bad)
                counts.update(bad)
            print(atom, runs, sum(bool(r.run(x, r.start)) for x in rows), hit, counts.most_common(9), flush=True)
            states.cache_clear()


if __name__ == "__main__":
    main()
