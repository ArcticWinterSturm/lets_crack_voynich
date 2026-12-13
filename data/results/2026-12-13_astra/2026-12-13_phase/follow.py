"""Common following strings without transcribed spaces. Match all input residues."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache

from all_q import TRAIN
from split import Discs, Split, cut, fragments, layout
from windows import scan


def suffixes():
    w = "qokeedy"
    for l, s in fragments():
        if l in TRAIN:
            continue
        x = "".join(s)
        for i in range(len(x) - len(w)):
            if x.startswith(w, i):
                yield x[i + len(w) :]


def extensions(r, targets):
    out = defaultdict(set)
    prefixes = {k[:i] for k in targets for i in range(1, len(k) + 1)}

    def walk(s, w, key, a, base):
        for z, t, p, d, k in r.options.get((s, w[0]), ()):
            b = base if key else p
            seq = key + ((a + p - b) % 17,)
            if seq not in prefixes:
                continue
            if seq in targets and z.startswith(w):
                out[seq].add((z[len(w) :], t))
            if len(z) < len(w) and w.startswith(z):
                walk(t, w[len(z) :], seq, (a + d) % 17, b)

    for s in r.start:
        walk(s, "qokeedy", (), 0, 0)
    return out


def matches(r, ex, tests):
    @lru_cache(None)
    def prefix(s, x):
        if not x:
            return True
        return any(
            w.startswith(x) or (x.startswith(w) and prefix(t, x[len(w) :])) for w, t in r.edges.get((s, x[0]), ())
        )

    out = {}
    for key, pairs in ex.items():
        out[key] = {
            x for x in tests if any(z.startswith(x) or (x.startswith(z) and prefix(t, x[len(z) :])) for z, t in pairs)
        }
    prefix.cache_clear()
    return out


def main():
    signals = list(suffixes())
    # All prefixes occurring at least three times, at lengths 1 to 5.
    counts = Counter(x[:n] for n in range(1, 6) for x in signals if len(x) >= n)
    tests = sorted((x for x in counts if counts[x] >= 3), key=lambda x: (len(x), -counts[x], x))
    print(len(signals), len(tests), tests, flush=True)
    for runs in [True, False]:
        rings = layout(Discs.drawn(), cut.UNIT, runs)
        candidates = defaultdict(set)
        for pair, both, che, key in scan(sys.argv[1], rings):
            if both:
                candidates[pair].add(key)
        for pair, keys in candidates.items():
            r = Split(rings, pair)
            ex = extensions(r, keys)
            assert set(ex) == keys
            for key, passed in matches(r, ex, tests).items():
                print(
                    int(runs),
                    *pair,
                    ",".join(map(str, key)),
                    len(passed),
                    "".join("1" if x in passed else "0" for x in tests),
                    flush=True,
                )


if __name__ == "__main__":
    main()
