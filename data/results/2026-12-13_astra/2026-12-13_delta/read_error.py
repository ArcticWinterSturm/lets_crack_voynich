"""One edited canonical character in taiin ytaiin^3, retaining identical inputs."""

import sys
from collections import defaultdict
from pathlib import Path

from cross_read import extension, tree
from latin_probe import Lexicon, spell, vocab
from mirror import Mirror, fragments


def variants(x, alphabet):
    return {
        x[:i] + y + x[i + j :]
        for j in (0, 1)
        for i in range(len(x) + 1 - j)
        for y in (alphabet if not j else alphabet + [""])
    } - {x}


def options(r, s):
    alphabet = sorted({c for edges in r.edges.values() for _, w, _ in edges for c in w})
    _a, b = s[:2]
    assert s[1:4] == [b] * 3
    keys = {tuple(d % 17 for d in ds) for state in r.history for _, ds in r.walk(state, b)}

    def walk(state, x, key):
        for t, ds in r.walk(state, x, key):
            yield t, tuple(d % 17 for d in ds)

    paths = defaultdict(set)
    for i in range(4):
        for x in sorted(variants(s[i], alphabet)):
            words = list(s)
            words[i] = x
            front = {(t, k) for state in r.history for t, k in walk(state, words[0], None)}
            dp = {(u, h, k) for t, h in front for u, k in walk(t, words[1], None) if k in keys}
            for w in words[2:4]:
                dp = {(u, h, k) for t, h, k in dp for u, _ in walk(t, w, k)}
            for t, h, k in dp:
                paths[h, k].add((i, x, t))
    return paths


def main():
    r = Mirror()
    s = dict(fragments())["f86v3.3"]
    lex = Lexicon(vocab(), 1)
    codes = sorted({l.split()[0] for l in Path(sys.argv[1]).read_text().splitlines()})
    maps = [{i: ord(x) - 65 for i, x in enumerate(z) if x != "-"} for z in codes]
    paths = options(r, s)
    print("paths, repeat keys", len(paths), len({k for h, k in paths}), flush=True)
    repeat_keys = {k for h, k in paths}
    assert repeat_keys == {(13, 14, 7)}
    eligible = [m for m in maps if any(next(lex.search((k,), m), None) for k in repeat_keys)]
    print("compatible tables for the repeat alone", len(eligible), "of", len(maps), sorted(repeat_keys), flush=True)
    if not eligible:
        return
    for n in (4, 6, 8):
        out = {}
        for p, choices in paths.items():
            for i, x, t in choices:
                dp = {(t, p)}
                for w in s[4:n]:
                    dp = {(u, q + (tuple(d % 17 for d in ds),)) for state, q in dp for u, ds in r.walk(state, w)}
                for _, q in dp:
                    out[q] = (i, x)
        root = tree(out)
        hits = []
        for m in eligible:
            found = extension(lex, root, m, n) if root else None
            if found:
                seq, full = found
                hits.append((out[seq], [spell(tuple(full[d] for d in k)) for k in seq]))
        print(n, len(out), len(hits), hits[:2], flush=True)


if __name__ == "__main__":
    main()
