"""Recognize complete strings, ignoring all internal word boundaries."""

import random
from collections import Counter, defaultdict
from functools import lru_cache

from mirror import Mirror, fragments


def recognizer(r):
    edges = defaultdict(lambda: defaultdict(set))
    # Pending text is the unconsumed suffix of one movement.
    for (state, c), opts in r.edges.items():
        for d, w, t in opts:
            for i, ch in enumerate(w):
                a = (state, "") if not i else (t, w[i:])
                edges[ch][a].add((t, w[i + 1 :]))

    @lru_cache(12000)
    def advance(states, c):
        lookup = edges.get(c, {})
        return frozenset(v for s in states for v in lookup.get(s, ()))

    free = frozenset((s, "") for s in r.history)

    def accepts(x, aligned=False):
        states = frozenset([((0, 0), "")]) if aligned else free
        for c in x:
            states = advance(states, c)
            if not states:
                return False
        return any(not suffix for s, suffix in states)

    return accepts


def main():
    for runs in [True, False]:
        rng = random.Random(920)
        r = Mirror(runs)
        ok = recognizer(r)
        counts = Counter()
        failures = []
        for l, words in fragments():
            x = "".join(words)
            if len(x) < 20:
                continue
            y = list(words)
            rng.shuffle(y)
            a = ok(x)
            b = ok("".join(y))
            counts[a, b] += 1
            counts["zero"] += ok(x, True)
            if not a:
                failures.append((len(x), l, x))
        print(runs, len(r.history), counts, sorted(failures)[:3], flush=True)


if __name__ == "__main__":
    main()
