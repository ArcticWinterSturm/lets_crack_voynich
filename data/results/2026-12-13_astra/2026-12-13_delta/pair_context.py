"""Can context choose the ending between qokal and qokar? Test the inferred exact movements."""

from collections import Counter

from compare_context import corpus
from shared import KEYS, data, machine, sets


def main():
    hits = data()
    pool, _ = corpus()
    for key in KEYS:
        r = machine(key)
        ends, paths = sets(r)
        routes = {}
        for w, last in [("qokal", 43), ("qokar", 1)]:
            routes[w] = [(s, t) for s, t, z, k in paths(w) if z == (38, 23, last)]

        def support(a, b, routes=routes, ends=ends):
            left = ends(a)[1]
            right = ends(b)[0]
            return tuple(w for w, p in routes.items() if any(s & left and t & right for s, t in p))

        for w in routes:
            c = Counter(support(a, b) for l, a, b in hits[w])
            print(key, w, c)
        allowed = [(a, b) for group, opts in pool.items() for a, b in opts if a and b and ends(a)[1] and ends(b)[0]]
        print("both neighbours individually possible", len(allowed), Counter(support(a, b) for a, b in allowed))
        for w in routes:
            fail = [(a, b) for a, b in allowed if w not in support(a, b)]
            print(
                w,
                "miss",
                len(fail),
                "left",
                sum(w not in support(a, "") for a, b in fail),
                "right",
                sum(w not in support("", b) for a, b in fail),
            )
            print(
                "previous",
                Counter(a for a, b in fail).most_common(8),
                "next",
                Counter(b for a, b in fail).most_common(8),
            )


if __name__ == "__main__":
    main()
