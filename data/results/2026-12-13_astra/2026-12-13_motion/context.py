"""Check the nominal tol/qotol path against real neighbouring words."""

from collections import Counter, defaultdict
from functools import lru_cache

from box.sources import manuscript
from reach import Discs, Last, measured, reachable


def fragments():
    for page in manuscript.pages():
        for line in page.lines():
            prev = None
            frag = []
            for w in line:
                units = w.readings()[0]
                good = units and "?" not in units and not w.uncertain
                if frag and (prev != w.part or not good):
                    yield line[0].locus, frag
                    frag = []
                if good:
                    frag.append("".join(units))
                prev = w.part
            if frag:
                yield line[0].locus, frag


class Reader:
    def __init__(self, m, tie):
        self.start = reachable(m, tie)
        self.ends = lru_cache(maxsize=20000)(self.ends)
        self.edges = defaultdict(list)
        for g, l in self.start:
            for p, w, k in m.moves(g, l, "", tie):
                assert w
                a, b = (p, g) if k == 3 else (0, p)
                nxt = ((b - a) % 68, (p - a) % 68)
                assert nxt in self.start
                self.edges[(g, l), w[0]].append((w, nxt))

    def ends(self, x):
        return self.run(x, self.start)

    def run(self, x, starts):
        dp = [set() for _ in range(len(x) + 1)]
        dp[0].update(starts)
        for i, c in enumerate(x):
            for state in dp[i]:
                for w, nxt in self.edges[state, c]:
                    if x.startswith(w, i):
                        dp[i + len(w)].add(nxt)
        return dp[-1]


def main():
    m = Last(measured(Discs.drawn()))
    rows = list(fragments())
    for tie in (3, 4):
        r = Reader(m, tie)
        print("tie", tie, len(r.start), r.start[11, 11], r.start[22, 0])
        for target, needed in [("tol", (11, 11)), ("qotol", (22, 0))]:
            counts = Counter()
            hits = []
            for locus, line in rows:
                for i, x in enumerate(line):
                    if x != target:
                        continue
                    counts["all"] += 1
                    if i == 0:
                        continue
                    counts["with previous"] += 1
                    if needed in r.ends(line[i - 1]):
                        counts["prev fits"] += 1
                        if needed in r.ends("".join(line[:i])):
                            counts["prefix fits"] += 1
                        if i + 1 < len(line) and r.run(line[i + 1], [(11, 0)]):
                            counts["both fit"] += 1
                        hits.append((locus, line[i - 1], line[i + 1 : i + 2]))
            print(target, counts, hits[:14])


if __name__ == "__main__":
    main()
