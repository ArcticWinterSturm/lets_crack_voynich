"""Upper bounds when selection of the moving disc is relaxed."""

from cuts import Discs, Factors, Last, Reader, cut, layout, samples
from motion import distance


class Choice(Last):
    def moves(self, delta, prev, first, tie):
        for p in range(68):
            a, b = distance(0, p), distance(delta, p)
            for k, offset in ((3, 0), (4, delta)):
                if tie == "either-tie" and (a if k == 3 else b) < max(a, b):
                    continue
                outer = self.r[1][(p - prev) % 68][0]
                inner = self.r[k][(p - offset) % 68][bool(outer)]
                w = outer + inner
                if w and w.startswith(first) and "@" not in w:
                    yield p, w, k

    def __init__(self, rings):
        self.r = rings


def main():
    pairs = samples()
    for atom, runs in [(cut.SIGN, False), (cut.SIGN, True), (cut.UNIT, False)]:
        m = Choice(layout(Discs.drawn(), atom, runs))
        for mode in ("either-tie", "either"):
            r = Reader(m, mode)
            f = Factors([r])
            print(
                atom,
                runs,
                mode,
                len(r.start),
                [x for x in ["daiin", "okee", "qokeey", "qokeedy", "tee", "cth", "dam"] if f.accepts(x)],
                flush=True,
            )
            print(sum(f.accepts(x) for x, y in pairs), sum(f.accepts(y) for x, y in pairs), flush=True)
            f.step.cache_clear()


if __name__ == "__main__":
    main()
