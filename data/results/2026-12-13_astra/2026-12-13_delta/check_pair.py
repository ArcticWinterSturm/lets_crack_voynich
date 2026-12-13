"""Recompute the locally common input sets after the attested qotar alternative."""

from collections import Counter

from coexist import checker
from shared import KEYS, data, machine, options, sets


def main():
    hits = data()
    for model in KEYS:
        r = machine(model)
        run = checker(r)
        ends, paths = sets(r)
        for alt in (False, True):
            domains = {}
            counts = {}
            for w in ("qokal", "yteey", "qokar", "qotey", "qotar", "choty", "qokchy"):
                p = paths(w)
                valid = []
                for l, a, b in hits[w]:
                    if alt and l == "f86v3.34":
                        if w == "qokar":
                            continue
                        if b == "qokar":
                            b = "qotar"
                    k, _ = options(p, ends(a)[1], ends(b)[0])
                    if k:
                        valid.append(k)
                if alt and w == "qotar":
                    k, _ = options(p, ends("yteey")[1], ends("am")[0])
                    if k:
                        valid.append(k)
                domains[w] = sorted(set.intersection(*valid))
                counts[w] = Counter(t for h in valid for t in h)
            print(model, alt, [(w, len(d), d[:2]) for w, d in domains.items()], flush=True)
            for x in [
                ["chedy", "qokal", "yteey", "qotar" if alt else "qokar", "am"],
                ["olkeeody", "qotey", "qokar", "chedy"],
                ["okchey", "deeeese", "choty", "qokchy"],
            ]:
                fixed = {w: domains[w][0] for w in x if len(domains.get(w, [])) == 1}
                if not fixed:
                    continue
                print(
                    x,
                    [
                        (i, j)
                        for n in range(2, len(x) + 1)
                        for i in range(len(x) - n + 1)
                        if (j := i + n) and run(x[i:j], {}) and not run(x[i:j], fixed)
                    ],
                    flush=True,
                )
                if not alt and x[1] == "qotey":
                    for w in fixed:
                        best = max(counts[w].values())
                        rank = counts[w].most_common()
                        print("recover", w, [(v, best - n) for v, n in rank if run(x, fixed | {w: v})][:2])


if __name__ == "__main__":
    main()
