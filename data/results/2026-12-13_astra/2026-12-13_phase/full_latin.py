"""Extend a single bijection from the repeated middle words to both ends."""

import sys

from latin_probe import Lexicon, defaultdict, groups, spell, vocab


def solve(stream):
    c = vocab()
    mid, aligned = groups()
    allprefix = defaultdict(lambda: defaultdict(set))
    for x in aligned:
        allprefix[x[2], x[5], x[6]][x[:2]].add(x[-2:])
    print("prefixes", len(allprefix), sum(map(len, allprefix.values())), flush=True)
    threshold = int(sys.argv[1])
    lex = Lexicon(c, threshold)
    n = passed = total = 0
    best = None
    for q in sorted(mid):
        for mapping in lex.search(q, {}):
            n += 1
            for prefix, tails in allprefix[q].items():
                for m in lex.search(prefix, mapping):
                    passed += 1
                    for tail in tails:
                        for f in lex.search(tail, m):
                            total += 1
                            if stream is not None:
                                print(
                                    "".join(chr(65 + f[i]) if i in f else "-" for i in range(17)),
                                    *(spell(tuple(f[i] for i in w)) for w in prefix + q + tail),
                                    file=stream,
                                )
                            words = tuple(tuple(f[i] for i in w) for w in prefix + q + tail)
                            score = min(c[w] for w in words)
                            if best is None or score > best[0]:
                                best = (score, list(map(spell, words)))
                                print("example", best, flush=True)
        if n > 0:
            print("running", n, passed, total, flush=True)
    print("final", threshold, n, passed, total, best)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as stream:
            solve(stream)
    else:
        solve(None)
