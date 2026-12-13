"""Can the outer inscription alone decide when the nearer disc moves?"""

from choice import Choice
from cuts import Discs, Factors, Reader, cut, fragments, layout
from motion import distance


class Trigger(Choice):
    def __init__(self, rings, near):
        super().__init__(rings)
        self.near = near

    def moves(self, delta, prev, first, tie):
        for p, w, k in super().moves(delta, prev, first, "either"):
            a, b = distance(0, p), distance(delta, p)
            outer = self.r[1][(p - prev) % 68][0]
            if a == b:
                if k == tie:
                    yield p, w, k
            elif (k == 3) == ((a < b) if self.near(outer, (p - prev) % 68) else (a > b)):
                yield p, w, k


def main():
    rows = list(fragments())
    contexts = [(l, s[i - 1], s[i + 1]) for l, s in rows for i in range(1, len(s) - 1) if s[i] == "qokeedy"]
    print("both neighbors", len(contexts))
    rings = layout(Discs.drawn(), cut.SIGN, True)
    triggers = {
        "far": lambda x, _: False,
        "qo": lambda x, _: x == "qo",
        "q*": lambda x, _: x.startswith("q"),
        "nonempty": lambda x, _: bool(x),
        "near": lambda x, _: True,
    }
    for name, pred in triggers.items():
        readers = [Reader(Trigger(rings, pred), k) for k in (3, 4)]
        f = Factors(readers)
        hits = [(l, a, b) for l, a, b in contexts if f.accepts(a + "qokeedy" + b)]
        print(
            name,
            [len(r.start) for r in readers],
            [w for w in ["tol", "qotol", "qokeedy", "qokeey", "qokedy", "daiin"] if f.accepts(w, True)],
            len(hits),
            hits[:3],
            flush=True,
        )
        for t in ["qokeedy", "qokedy", "qokeey"]:
            print(
                t,
                sum(f.accepts(a + t + b) for _, a, b in contexts),
                sum(f.accepts(a + t) for _, a, b in contexts),
                sum(f.accepts(t + b) for _, a, b in contexts),
                flush=True,
            )
        f.step.cache_clear()


if __name__ == "__main__":
    main()
