"""One to twelve characters of context on both sides of each complete q interval."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from echo_data import A, B, C, blocks
from latin_probe import Lexicon, spell, vocab
from orbit_data import Mirror, states


def make(h, g):
    left = defaultdict(list)
    right = defaultdict(list)
    by = defaultdict(list)
    for (u, _), arcs in states(Mirror(False).rings, g).items():
        if u % 2 == 0:
            continue
        for v, d, z in arcs:
            left[z[-1]].append((v, u, z[::-1]))
            right[z[0]].append((u, v, z))
            by[u, z[0]].append((v, d, z))
    for (u, _), arcs in states(Mirror(False).rings, h).items():
        if u % 2:
            continue
        for v, d, z in arcs:
            left[z[-1]].append((v, u, z[::-1]))
            right[z[0]].append((u, v, z))
            by[u, z[0]].append((v, d, z))

    @lru_cache(None)
    def eligible(x, before):
        if not x:
            return set(range(136))
        table = left if before else right
        return {
            s
            for s, v, z in table[x[0]]
            if (z.startswith(x) or (x.startswith(z) and v in eligible(x[len(z) :], before)))
        }

    @lru_cache(None)
    def relations(word, key):
        key = tuple((a - key[0]) % 17 for a in key) if key else None
        dp = [set() for _ in range(len(word) + 1)]
        for u in range(136):
            dp[0].add((u, u, 0))
        for i, c in enumerate(word):
            for start, s, k in dp[i]:
                for v, d, z in by[s, c]:
                    if key and (k >= len(key) or k and d % 17 != (key[k] - key[k - 1]) % 17):
                        continue
                    if word.startswith(z, i):
                        dp[i + len(z)].add((start, v, k + 1))
        return {(s, v) for s, v, k in dp[-1] if not key or k == len(key)}

    @lru_cache(None)
    def ok(a, w, b, key):
        ls = eligible(a[::-1], True)
        rs = eligible(b, False)
        return any(s in ls and v in rs for s, v in relations(w, key))

    return ok


def words(trials):
    ref = vocab()
    lex = Lexicon(ref, 1)
    results = Counter()
    for h, g, trial in trials:
        targets = list(trial.values())
        for mapping in lex.search(targets, {}):
            strings = tuple(tuple(mapping[i] for i in key) for key in targets)
            results[h, g, *map(spell, strings)] = min(ref[w] for w in strings)
    print("offset and folded word triples", len(results), "distinct word triples", len({row[2:] for row in results}))
    print("top by minimum token count", results.most_common(5))


def main():
    d = Path(sys.argv[1])
    rows = list(blocks())
    candidates = defaultdict(list)
    for row in (d / "narrow").read_text().splitlines():
        a, b, x, y, z, extra, hits = row.split()
        if extra == "1" and hits == "9":
            candidates[int(a), int(b)].append(
                {w: tuple(ord(c) - 65 for c in key) for w, key in zip((A, B, C), (x, y, z))}
            )
    survivors = []
    print("tested offsets", len(candidates), "assignments", sum(map(len, candidates.values())), "intervals", len(rows))
    for h, g in sorted(candidates):
        ok = make(h, g)
        for n in [1, 2, 3, 4, 6, 8, 12]:
            eligible = [(loc, a[-n:], w, b[: n + 1]) for loc, a, w, b in rows if ok(a[-n:], w, b[: n + 1], None)]
            by = []
            for trial in candidates[h, g]:
                bad = [(loc, w) for loc, a, w, b in eligible if not ok(a, w, b, trial[w])]
                by.append((len(bad), bad))
                if n == 12 and not bad:
                    survivors.append((h, g, trial))
            print(h, g, n, len(eligible), len(by), sum(a == 0 for a, b in by), min(by)[0], min(by)[1][:3], flush=True)

    print("at 12 characters offsets", len({(a, b) for a, b, t in survivors}), "assignments", len(survivors))
    for h, g, trial in survivors:
        print("survivor", h, g, *trial.values())
    words(survivors)


if __name__ == "__main__":
    main()
