"""Recognize substrings even when both ends cut through emitted pieces."""

from collections import Counter, defaultdict
from functools import lru_cache

from context import Reader, fragments
from reach import Discs, Last, measured


class Factors:
    def __init__(self, readers):
        ids = {}
        table = defaultdict(set)
        boundaries = set()

        def add(node):
            return ids.setdefault(node, len(ids))

        for mode, r in enumerate(readers):
            for state in r.start:
                boundaries.add(add((mode, state)))
            for (origin, _), outs in r.edges.items():
                for word, end in outs:
                    u = add((mode, origin))
                    for i, c in enumerate(word):
                        v = add((mode, end)) if i == len(word) - 1 else add((mode, end, word[i + 1 :]))
                        table[c, u].add(v)
                        u = v
        self.every = frozenset(ids.values())
        self.boundaries = frozenset(boundaries)
        self.table = defaultdict(dict)
        for (c, state), ends in table.items():
            self.table[c][state] = ends
        self.sources = {c: frozenset(d) for c, d in self.table.items()}
        self.step = lru_cache(24000)(self.step)

    def step(self, states, c):
        dest = set()
        by_state = self.table[c]
        for state in states & self.sources.get(c, frozenset()):
            dest.update(by_state[state])
        return frozenset(dest)

    def accepts(self, x, exact=False):
        states = self.boundaries if exact else self.every
        for c in x:
            states = self.step(states, c)
            if not states:
                return False
        return not exact or not states.isdisjoint(self.boundaries)

    def minimal(self, x):
        # If both the longest proper prefix and suffix are possible then
        # every proper substring is possible too.
        prev = -1
        for i in range(len(x)):
            states = self.every
            for j in range(i, len(x)):
                states = self.step(states, x[j])
                if not states:
                    if i > 0 and prev < j:
                        yield x[i - 1 : prev + 1]
                    prev = j
                    break
            else:
                if i:
                    yield x[i - 1 : prev + 1]
                break
        else:
            if x:
                yield x[-1:]


def main():
    m = Last(measured(Discs.drawn()))
    rows = [(l, "".join(s)) for l, s in fragments()]
    readers = [Reader(m, k) for k in (3, 4)]
    for group in ([readers[0]], [readers[1]], readers):
        f = Factors(group)
        xs = [x for _, x in rows if len(x) >= 20]
        print("full", len(xs), sum(f.accepts(x, True) for x in xs), sum(f.accepts(x) for x in xs))
        co = Counter(t for _, x in rows for t in f.minimal(x))
        print(len(co), sum(co.values()), co.most_common(24))
        assert all(not f.accepts(t) and f.accepts(t[1:]) and f.accepts(t[:-1]) for t in co)


if __name__ == "__main__":
    main()
