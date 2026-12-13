"""Allow a final emission of a repeated string to continue into following text."""

from cut_check import prefix
from same_word import copies, origin, relative
from split import Discs, Split, cut, layout


def spill(r, s, w, a, required, x):
    # The given input must cover w. Its final step can overshoot w.
    for z, t, p, d, k in r.options[s, w[0]]:
        j = (p + a) % 17
        if required[0] != j:
            continue
        if len(required) == 1:
            if z.startswith(w):
                rest = z[len(w) :]
                if rest.startswith(x) or (x.startswith(rest) and prefix(r, [t], x[len(rest) :])):
                    return True
        elif w.startswith(z) and len(w) > len(z) and spill(r, t, w[len(z) :], (a + d) % 17, required[1:], x):
            return True
    return False


def screen(r):
    # Discard both prefixes. Require only the visible beginnings of the tails.
    good = set()
    for s in r.start:
        for path, t, a in r.walk(s, "qokeey"):
            if spill(r, t, "qokeey", a, tuple(p % 17 for p, w, k in path), "otedyq"):
                good.add(s)
                break
    a = {relative(z) for s, t, z in copies(r.walk, "qokeedy", r.start, 3) if r.run("qotey", [t]) & good}
    b = set()
    cache = {}
    for s, t, z in copies(r.walk, "qokeedy", r.start, 2):
        k = relative(z)
        if k not in a or k in b:
            continue
        base = origin(z)
        if t not in cache:
            cache[t] = list(copies(r.walk, "qokedy", [t], 2))
        for _, u, y in cache[t]:
            off = next(((p + base) % 68 for steps in reversed(y) for p, w, d in reversed(steps) if d == 3), base)
            if spill(r, u, "qokeedy", off, tuple(p % 17 for p, w, d in z[0]), "ldy"):
                b.add(k)
                break
    passed = {
        k
        for k in b
        if any(spill(r, s, "qokeedy", 0, tuple((p + i) % 17 for p in k), "che") for s in r.start for i in range(17))
    }
    return a, b, passed


if __name__ == "__main__":
    for runs in (False, True):
        for pair in ((43, 52), (46, 52)):
            r = Split(layout(Discs.drawn(), cut.UNIT, runs), pair)
            print(runs, pair, screen(r), flush=True)
