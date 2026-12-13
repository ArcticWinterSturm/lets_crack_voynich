"""Require a single alphabet across four fragments, including the y triple."""

import sys
from collections import Counter
from functools import lru_cache

from cross_read import extension, tree
from extend import ANCHORS, parse
from generalize import spec
from lex import LINES, Lexicon, Mirror, fragments, joint, spell, vocab
from next_latin import constrained


def main():
    key = int(sys.argv[1])
    flip = 2 if key == 35272 else 10
    rule = spec(key, flip)
    r = Mirror(False, lambda d: int(rule[d]))
    s = dict(fragments())
    s[LINES[2]] = s[LINES[2]][:5] + ["saiin", "al"]
    words = ANCHORS + ("qotaiin",)
    lex = Lexicon(vocab(), 1)
    other = constrained(r, s["f86v3.3"])
    assert {q[1] for q in other} == {(13, 14, 7)}
    y = tree(other)

    @lru_cache(None)
    def contexts(l, anchors):
        return parse(r, s[l], dict(anchors))

    stats = Counter()
    for q in sorted(joint(r, s)):
        if q[0] == q[2]:
            continue
        targets = dict(zip(words, q))
        stages = []
        for m in lex.search(q + ((13, 14, 7),), {}):
            stats["anchors+y"] += 1
            if not extension(lex, y, m, 6):
                continue
            stats["plus full y"] += 1
            if not stages:
                for l in [LINES[1], LINES[2], LINES[0]]:
                    stages.append(contexts(l, tuple((w, targets[w]) for w in words if w in s[l])))
            for a in stages[0]:
                for m1 in lex.search(a, m):
                    for b in stages[1]:
                        for m2 in lex.search(b, m1):
                            for c in stages[2]:
                                for m3 in lex.search(c, m2):
                                    stats["three aligned"] += 1
                                    result = extension(lex, y, m3, 6)
                                    if result:
                                        stats["all"] += 1
                                        if stats["all"] <= 3:
                                            p, f = result
                                            print(
                                                [spell(tuple(f[i] for i in v)) for v in q + a + b + c + p], flush=True
                                            )
    print(key, stats, flush=True)


if __name__ == "__main__":
    main()
