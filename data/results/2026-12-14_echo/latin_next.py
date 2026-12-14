"""Lexical follow-up using exact movement boundaries at the two q bridges."""

import ast
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from echo_data import A, C
from latin_probe import Lexicon, spell, vocab
from orbit_data import Mirror, states


def read_graph(h, g):
    by = defaultdict(list)
    for k, offset in enumerate([h, g]):
        for (u, _), arcs in states(Mirror(False).rings, offset).items():
            if u % 2 != k:
                continue
            for v, d, z in arcs:
                by[u, z[0]].append((v, d % 17, z))
    return by


ORIGIN = frozenset((s, j) for s in range(136) for j in range(17))


def reader(h, g):
    by = read_graph(h, g)

    @lru_cache(None)
    def advance(starts, word, key, clip=False):
        if not starts:
            return frozenset()
        dp = [set() for _ in range(len(word) + 1)]
        for s, j in starts:
            dp[0].add((s, j, 0))
        for i, c in enumerate(word):
            for s, j, l in dp[i]:
                if l >= len(key):
                    continue
                for v, d, z in by[s, c]:
                    r = (j + d) % 17
                    if r != key[l]:
                        continue
                    n = min(len(word) - i, len(z)) if clip else len(z)
                    if word[i : i + n] == z[:n]:
                        dp[i + n].add((v, r, l + 1))
        return frozenset((v, r) for v, r, l in dp[-1] if l == len(key))

    @lru_cache(None)
    def valid(s, j, after):
        loc = frozenset({(s, j)})
        for i, (w, k) in enumerate(after):
            loc = advance(loc, w, k, i == len(after) - 1)
            if not loc:
                return False
        return True

    @lru_cache(None)
    def paths(before, x, after):
        loc = ORIGIN
        for w, k in before:
            loc = advance(loc, w, k)
        dp = [set() for _ in range(len(x) + 1)]
        for s, j in loc:
            dp[0].add((s, j, ()))
        for i, c in enumerate(x):
            for s, j, k in dp[i]:
                for v, d, z in by[s, c]:
                    r = (j + d) % 17
                    if x.startswith(z, i):
                        dp[i + len(z)].add((v, r, k + (r,)))
        return sorted({key for s, j, key in dp[-1] if valid(s, j, after)})

    return paths


def main():
    directory = Path(sys.argv[1])
    counts = vocab()
    lex = Lexicon(counts, 1)
    records = defaultdict(list)
    for line in (directory / "splitctx").read_text().splitlines():
        if line.startswith("survivor "):
            _, h, g, *_ = line.split()
            records[int(h), int(g)].append(tuple(map(ast.literal_eval, re.findall(r"\([0-9, ]+\)", line))))
    sums = Counter()
    for pair, trials in records.items():
        get = reader(*pair)
        for a, b, c in trials:
            maps = list(lex.search((a, b, c), {}))
            if not maps:
                continue
            f108 = get(((A, a),) * 3, "qotey", ((C, c),) * 2)
            f77 = get(((A, a),), "qotedy", ((A, a), (A, a), (C, c)))
            assert f108 and f77
            print("input", pair, a, b, c, "maps", len(maps), "bridges", len(f108), len(f77), flush=True)
            for m in maps:
                triple = tuple(spell([m[i] for i in key]) for key in [a, b, c])

                def options(keys, m=m):
                    for key in keys:
                        for ext in lex.search([key], m):
                            yield key, ext

                x = list(options(f108))
                y = list(options(f77))
                both = False
                for p, u in x:
                    for q in f77:
                        if next(lex.search([q], u), None):
                            both = True
                            break
                    if both:
                        break
                sums[tuple(map(bool, (x, y, both)))] += 1
                if triple == ("omnia", "omnes", "omnis"):
                    print("bridge inputs", f108, f77)
                    print("top", pair, "key", [(i, spell([v])) for i, v in sorted(m.items())], flush=True)
                    for w, opts in [("qotey", x), ("qotedy", y)]:
                        vals = Counter()
                        for k, ext in opts:
                            word = tuple(ext[i] for i in k)
                            vals[spell(word)] = counts[word]
                        print(w, len(opts), "extensions", len(vals), "words", vals.most_common(10), flush=True)
                    print("shared extension", both)
    print(sums, sum(sums.values()))


if __name__ == "__main__":
    main()
