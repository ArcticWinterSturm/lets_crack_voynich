"""Fit without two pages, then try their q-groups with no cut required after the last group."""

from itertools import product

from shared import KEYS, data, machine, options, sets


def prefix(r, states, x, key=None):
    if not x:
        return bool(states) and not key
    if key == ():
        return False
    for s in states:
        for d, w, t in r.edges.get((s, x[0]), ()):
            if key and d % 17 != key[0]:
                continue
            if w.startswith(x) and (not key or len(key) == 1):
                return True
            if x.startswith(w) and prefix(r, [t], x[len(w) :], key[1:] if key else None):
                return True
    return False


def main():
    hits = data()
    for model in KEYS:
        r = machine(model)
        ends, paths = sets(r)
        dom = {}
        for w in ["qotey", "qokar", "qokal", "yteey"]:
            p = paths(w)
            eligible = [
                ks
                for l, a, b in hits[w]
                if l.split(".")[0] not in ("f104r", "f86v3") and (ks := options(p, ends(a)[1], ends(b)[0])[0])
            ]
            dom[w] = set.intersection(*eligible)
            print(model, w, len(eligible), sorted(dom[w]))
        for line, tail in [(["qotey", "qokar"], "chedy"), (["qokal", "yteey", "qokar"], "am")]:
            for keys in product(*(dom[w] for w in line)):
                states = r.history
                for w, k in zip(line[:-1], keys[:-1]):
                    states = {t for s in states for t, z in r.walk(s, w, k)}
                final = {t for s in states for t, z in r.walk(s, line[-1], keys[-1])}
                subs = {
                    x
                    for s in states
                    for t, z in r.walk(s, line[-1] + tail)
                    for x in [tuple(d % 17 for d in z)]
                    if x[: len(keys[-1])] == keys[-1]
                }
                print(
                    line,
                    keys,
                    len(states),
                    len(final),
                    [prefix(r, final, tail[:j]) for j in range(len(tail) + 1)],
                    len(subs),
                )


if __name__ == "__main__":
    main()
