"""Find forbidden substrings even if a movement crosses either end."""

from collections import Counter, defaultdict
from functools import lru_cache

from mirror import Mirror, fragments
from order_check import Fixed, Split


def factors(reader):
    edges = defaultdict(lambda: defaultdict(set))
    initial = {(s, "") for s in reader.start}
    for (s, c), opts in reader.edges.items():
        for w, t in opts:
            for i, ch in enumerate(w):
                source = (s, "") if not i else (t, w[i:])
                initial.add(source)
                edges[ch][source].add((t, w[i + 1 :]))

    @lru_cache(None)
    def states(x):
        if not x:
            return initial
        lookup = edges.get(x[-1], {})
        return {v for s in states(x[:-1]) for v in lookup.get(s, ())}

    return states


def main():
    texts = ["".join(s) for l, s in fragments() if len("".join(s)) >= 20]
    r = Mirror()
    for reader in [Fixed(r), Split(r.rings, (52, 52)), Split(r.rings, (15, 15))]:
        states = factors(reader)
        bad = Counter()
        hits = 0
        for line in texts:
            seen = set()
            for n in range(1, 5):
                for i in range(len(line) - n + 1):
                    x = line[i : i + n]
                    if not states(x) and states(x[:-1]) and states(x[1:]):
                        seen.add(x)
            bad.update(seen)
            hits += bool(seen)
        print(hits, bad.most_common(16), flush=True)
        states.cache_clear()


if __name__ == "__main__":
    main()
