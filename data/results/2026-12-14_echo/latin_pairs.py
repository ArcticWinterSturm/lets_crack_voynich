"""Reapply the ten fitted words as they stand in other adjacent pairs."""

import itertools
import json
import re
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from echo_data import compact, corpus
from latin_next import ORIGIN, read_graph


def matcher(pair):
    arcs = read_graph(*pair)

    @lru_cache(None)
    def advance(starts, word, key, clip=False):
        if not starts:
            return frozenset()
        dp = [set() for _ in range(len(word) + 1)]
        for s, j in starts:
            dp[0].add((s, j, 0))
        for i, c in enumerate(word):
            for s, j, k in dp[i]:
                if k >= len(key):
                    continue
                for v, d, z in arcs[s, c]:
                    r = (j + d) % 17
                    if r != key[k]:
                        continue
                    n = min(len(word) - i, len(z)) if clip else len(z)
                    if word[i : i + n] == z[:n]:
                        dp[i + n].add((v, r, k + 1))
        return frozenset((v, r) for v, r, k in dp[-1] if k == len(key))

    def hit(w, k, t, l, closed):
        out = advance(advance(ORIGIN, w, k), t, l, not closed)
        return bool(out) and (not closed or any(arcs[s, "q"] for s, j in out))

    return hit


def main():
    directory = Path(sys.argv[1])
    solutions = json.loads((directory / "extensions.json").read_text())
    known = set(solutions[0][2])
    excluded = {
        "f77r.19",
        "f77r.42",
        "f77v.8",
        "f79v.12",
        "f83r.25",
        "f108v.40",
        "f116r.35",
        "f75r.13",
        "f75r.38",
        "f108r.6",
        "f111r.29",
        "f111v.30",
        "f77v.42",
    }
    trials = defaultdict(list)
    for loc, _, z in corpus():
        if loc in excluded:
            continue
        text = compact("".join(z))
        pos = [m.start() for m in re.finditer("q", text)]
        for i, j, k in zip(pos, pos[1:], pos[2:]):
            w, t = text[i:j], text[j:k]
            if w in known and t in known:
                trials["closed", w, t].append(loc)
        words = [compact(w) for w in z]
        for w, t in itertools.pairwise(words):
            if w in known and t in known:
                trials["groups", w, t].append(loc)
    machines = {}
    for kind in ["closed", "groups"]:
        samples = {k: v for k, v in trials.items() if k[0] == kind}
        print(kind, "pairs", len(samples), "sites", sum(map(len, samples.values())))
        totals = Counter()
        failures = Counter()
        good = []
        for pair, keys, words, plain in solutions:
            pair = tuple(pair)
            if pair not in machines:
                machines[pair] = matcher(pair)
            labels = {w: tuple(k) for w, k in zip(words, keys)}
            misses = []
            for (_, w, t), sites in samples.items():
                if not machines[pair](w, labels[w], t, labels[t], kind == "closed"):
                    failures[w, t] += 1
                    misses.extend(sites)
            totals[len(misses)] += 1
            if not misses:
                good.append((pair, keys, words, plain))
        print("solutions by failed sites", totals, "all sites", len(good))
        for (w, t), n in failures.most_common(10):
            print(w, t, "failed solutions", n, "locations", *samples[kind, w, t][:6])
        (directory / f"{kind}.json").write_text(json.dumps(good))


if __name__ == "__main__":
    main()
