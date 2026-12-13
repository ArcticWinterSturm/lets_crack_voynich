"""Enumerate every single outer slot where the distance rule could reverse."""

from trigger import Discs, Factors, Reader, Trigger, cut, fragments, layout


def main():
    rows = list(fragments())
    target = "qokeedy"
    contexts = [(s[i - 1], s[i + 1]) for _, s in rows for i in range(1, len(s) - 1) if s[i] == target]
    print("both neighbors", len(contexts))
    for runs in (False, True):
        rings = layout(Discs.drawn(), cut.SIGN, runs)
        for slot in range(68):
            m = Trigger(rings, lambda _, i, s=slot: i == s)
            readers = [Reader(m, k) for k in (3, 4)]
            f = Factors(readers)
            if f.accepts(target):
                print(
                    runs,
                    slot,
                    rings[1][slot][0],
                    f.accepts(target, True),
                    sum(f.accepts(a + target + b) for a, b in contexts),
                    sum(f.accepts(a + target) for a, b in contexts),
                    sum(f.accepts(target + b) for a, b in contexts),
                    flush=True,
                )
            f.step.cache_clear()


if __name__ == "__main__":
    main()
