"""Small counterexamples with free outside boundaries, using a labelled path count."""

from collections import Counter, defaultdict
from functools import lru_cache

from spoke_length import KEYS, fragments, machine, normal

# Raw transcription around the target. Normalise before positioning the target.
PAIRS = [
    [("f113v.43", "eeesoraiinotaiinchk", "ain", "olar"), ("f114v.32", "eeycheo", "aiin", "chetaiinshee")],
    [("f107r.33", "yaiinchek", "ain", "cheokaiinch"), ("f113r.50", "cheeoslk", "aiin", "cheyotainchee")],
]


def events(r):
    starts = defaultdict(list)
    for (s, c), opts in r.edges.items():
        for d, w, t in opts:
            for j, h in enumerate(w):
                starts[h].append((s, d, w, t, j))

    def solve(left, form, right):
        x = normal(left + form + right)
        at = len(normal(left)) + 3
        assert x[at] == "n"

        # Routes with the same three movements around the n are counted together.
        def extend(i, s, d, w, t):
            j = i + len(w)
            if j < len(x):
                suffix = walk(j, t)
            else:
                suffix = {(None, None, None): 1}
            if i <= at < j:
                assert j == at + 1 and w.endswith("aiin")
                return Counter({(None, (s, d, w), k): n for (a, b, k), n in suffix.items()})
            if i == at + 1:
                return Counter({(None, None, d): sum(suffix.values())})
            if j <= at:
                out = Counter()
                for (prev, target, nxt), n in suffix.items():
                    out[(d if prev is None else prev), target, nxt] += n
                return out
            return Counter({(None, None, None): sum(suffix.values())})

        @lru_cache(None)
        def walk(i, s):
            out = Counter()
            for d, w, t in r.edges.get((s, x[i]), ()):
                if x.startswith(w, i) or w.startswith(x[i:]):
                    out.update(extend(i, s, d, w, t))
            return out

        result = Counter()
        for s, d, w, t, j in starts[x[0]]:
            if x.startswith(w[j:]) or w[j:].startswith(x):
                result.update(extend(-j, s, d, w, t))
        return +result

    return solve


def main():
    rows = list(fragments())
    for k in KEYS:
        r = machine(k)
        solve = events(r)
        for loc, left, form, right in PAIRS[int(k == 35272)]:
            assert any(loc == l and left + form + right in "".join(z) for l, z in rows)
            routes = solve(left, form, right)
            print(k, loc, left, form, right, routes.total())
            print("previous, target, next", sorted(routes.items())[:12])
            assert len({v for a, v, b in routes}) == 1
            s, d, w = next(iter(routes))[1]
            path = r.history[s] + (d,)
            end, text = r.replay(path)
            print(
                "reachable via",
                path[:-1],
                s,
                "move",
                d,
                "ring",
                r.select(d),
                "text",
                w,
                "end",
                tuple((a - end[0]) % 68 for a in end[1:]),
            )
            assert text.endswith(w)


if __name__ == "__main__":
    main()
