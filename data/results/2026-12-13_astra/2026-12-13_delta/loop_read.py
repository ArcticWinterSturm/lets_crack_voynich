"""Replay the closed relative path and try every division into one or two Latin words."""

from collections import Counter
from itertools import pairwise

from doublet import PAIR
from flanks import borders
from latin_probe import Lexicon, corpora, fold, vocab
from lex import LINES, fragments, joint
from shared import KEYS, machine, options, sets

LOOP = "qokeeyrcheey"
PATH = (37, 17, 11, 11, 12, 1, 35, 31, 11, 30)


def show(k):
    r = machine(k)
    start = (0, 4, 56)
    s = start
    route = []
    for d in PATH:
        s, w = r.step(s, d)
        route.append((d, w))
    print(k, "path", route, "end", s)
    assert "".join(w for d, w in route) == LOOP
    assert tuple((v - s[0]) % 68 for v in s) == start
    assert r.replay(PATH * 17, start) == (start, LOOP * 17)
    for x in (LOOP, PAIR):
        paths = [(s, t, z) for s in r.history for t, z in r.walk(s, x)]
        keys = {tuple(d % 17 for d in z) for s, t, z in paths}
        print(k, x, len(paths), len(keys), sum(s == t for s, t, z in paths))


def main():
    for k in KEYS:
        show(k)
    seq = tuple(d % 17 for d in PATH)
    print("input", seq)
    freq = vocab()
    print("folded tokens", freq.total())
    bigrams = Counter(
        (tuple(fold(a)), tuple(fold(b)))
        for row in corpora.words("latin", tokenizer="model")
        for a, b in pairwise(row)
        if len(a) <= 10 and len(b) <= 10
    )
    print("bigrams", bigrams.total())
    for minimum in [1, 3]:
        lex = Lexicon(freq, minimum)
        for i in range(len(seq)):
            words = [seq[:i], seq[i:]] if i else [seq]
            pairs = {tuple(tuple(m[z] for z in w) for w in words) for m in lex.search(words, {})}
            print(minimum, i, len(pairs), sum(bigrams[p] for p in pairs))
    lex = Lexicon(freq, 1)
    rows = dict(fragments())
    rows[LINES[2]] = rows[LINES[2]][:5] + ["saiin", "al"]
    for k in KEYS:
        r = machine(k)
        left, right = borders(r)
        _, paths = sets(r)
        walks = paths("qokeey")

        def choices(x, left=left, right=right, walks=walks):
            a, b = x.split("qokeey")
            return options(walks, left(a), right(b[::-1]))[0]

        local = choices(PAIR)
        full = choices("".join(rows["f113v.5"]))
        third = choices("".join(rows["f77r.42"]))
        print("free qokeey", k, len(local), len(full), len(third), sorted(local & full & third))
        anchors = joint(r, rows)
        consistent = [a for a in anchors if a[2] == seq[:5]]
        print(
            "six anchors",
            k,
            len(anchors),
            len(consistent),
            sum(1 for a in consistent for _ in lex.search(a + (seq[5:],), {})),
            flush=True,
        )


if __name__ == "__main__":
    main()
