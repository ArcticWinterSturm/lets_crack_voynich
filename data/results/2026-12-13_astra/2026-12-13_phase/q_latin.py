"""One mapping for the qokeedy, qokedy, qokeey keys shared between windows."""

from collections import Counter

from latin_probe import Lexicon, spell, vocab
from qchain import Discs, Split, cut, f75, f77, f108, layout, triples
from words17 import signature


def main():
    c = vocab()
    lex = Lexicon(c, 1)
    A = (0, 0, 8, 2, 13, 11, 1)
    print("shape", [(spell(w), n) for w, n in c.most_common() if signature(w) == signature(A)])
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (32, 32))
    pool = triples(r)
    bs = sorted(b for b in f75(r, A) if tuple((i - b[0]) % 17 for i in b) in pool)
    cs = sorted(f77(r, A, f108(r, A)))
    print("keys", bs, cs)
    for targets in [[(A, b) for b in bs], [(A, u) for u in cs], [(A, b, u) for b in bs for u in cs]]:
        found = Counter()
        for qs in targets:
            for m in lex.search(qs, {}):
                words = tuple(tuple(m[i] for i in q) for q in qs)
                found[tuple(map(spell, words))] = min(c[w] for w in words)
        print(len(found), found.most_common(6), flush=True)


if __name__ == "__main__":
    main()
