"""Compare quarter offsets with the other 64 shifts."""

import itertools
from random import Random

from quarter import Discs, Factors, Quarter, cut, fragments, layout


def main():
    q = "qokeedy"
    rows = list(fragments())
    contexts = [a + q + b for l, s in rows if not l.startswith("f108v.") for a, w, b in zip(s, s[1:], s[2:]) if w == q]
    repeats = {
        a + b for l, s in rows if not l.startswith("f108v.") for a, b in itertools.pairwise(s) if a == b and a != q
    }
    words = next(s for l, s in rows if l == "f108v.40")
    original = "".join(words)
    rng = Random(17070)
    samples = []
    for _ in range(100):
        mid = words[1:-1]
        rng.shuffle(mid)
        samples.append("".join([words[0], *mid, words[-1]]))
    print("runs policy shift triple exactTriple line exactLine shuffled contexts otherTypes")
    for runs, policy in [(True, "either"), (False, "far3")]:
        rings = layout(Discs.drawn(), cut.SIGN, runs)
        for shift in range(68):
            f = Factors([Quarter(rings, shift, False, policy)])
            print(
                int(runs),
                policy,
                shift,
                *[int(f.accepts(x, exact)) for x in (q * 3, original) for exact in (False, True)],
                *[sum(f.accepts(x) for x in pool) for pool in (samples, contexts, repeats)],
                flush=True,
            )
            f.step.cache_clear()


if __name__ == "__main__":
    main()
