"""Can the surviving partial mappings read additional whole fragments?"""

import sys
from itertools import groupby
from pathlib import Path

from cross_read import extension, tree
from external import TIED
from latin_probe import Lexicon, vocab
from mirror import Mirror, fragments


def constrained(r, words):
    dp = {(s, ()) for s in r.history}
    for w, g in groupby(words):
        n = len(list(g))
        out = set()
        for state, path in dp:
            for t, steps in r.walk(state, w, TIED.get(w)):
                key = tuple(d % 17 for d in steps)
                ends = {t}
                for _ in range(1, n):
                    ends = {v for u in ends for v, k in r.walk(u, w, key)}
                for v in ends:
                    out.add((v, path + (key,)))
        dp = out
    return {path for s, path in dp}


def main():
    lex = Lexicon(vocab(), 1)
    r = Mirror()
    rows = dict(fragments())
    codes = sorted({s.split()[0] for s in Path(sys.argv[1]).read_text().splitlines()})
    mappings = [{i: ord(x) - 65 for i, x in enumerate(z) if x != "-"} for z in codes]
    for l in ["f77r.29", "f86v3.3", "f75r.13"]:
        opts = constrained(r, rows[l])
        print(l, len(opts), flush=True)
        if not opts:
            continue
        root = tree(opts)
        fits = []
        for m in mappings:
            res = extension(lex, root, m, len(rows[l]))
            fits.append(bool(res))
        print("mapping hits", sum(fits), flush=True)


if __name__ == "__main__":
    main()
