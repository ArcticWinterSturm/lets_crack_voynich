"""Follow the surviving free-start triple through the rest of f108v.40."""

from collections import defaultdict
from functools import lru_cache

from excerpts import adjust, search
from join import read_book, shifted
from repair import differences
from exits import sites


def longest(g, text, joins, shift, seq):
    # The first q must begin a move. Any incoming state and letter are legal.
    arcs = defaultdict(list)
    for s, row in g.items():
        for _, t, d, w, _ in row:
            assert "q" not in w[1:]
            arcs[s, d % 17, w[0]].append((t, w))
    delta = differences([0] + seq)
    starts = set()
    for s in g:
        for d in range(17):
            for t, w in arcs[s, d, "q"]:
                if text.startswith(w):
                    starts.add((t, len(w)))

    @lru_cache(None)
    def advance(states, d):
        out = set()
        best = 0
        for s, i in states:
            for t, w in arcs[s, d, text[i]]:
                j = i
                for c in w:
                    if j == len(text) or text[j] != c:
                        break
                    j += 1
                best = max(best, j)
                if j == i + len(w) and j < len(text):
                    out.add((adjust(t, shift) if j in joins else t, j))
        return frozenset(out), best

    starts = frozenset(starts)
    top = 0
    for start in range(len(seq)):
        states = starts
        i = start + 1
        best = max(j for s, j in starts)
        while states and i < len(seq):
            states, hit = advance(states, delta[i])
            best = max(best, hit)
            i += 1
        if best > top:
            top = best
            witness = start
    return top, witness


if __name__ == "__main__":
    form = "qokeedy"
    text = next(form+r for p,l,left,end,d,r in sites()
                if (p,l)==("f108v","40") and r.startswith(form*2))
    assert text.startswith(form*3+"qotey"+"qokeey"*2)
    joins = {7, 14, 21+5+6}
    name = "latin_bernard_gordon_de_crisi"
    g = shifted(25, 32)
    seq = read_book(name)
    triple = search(g, form, 27, seq)
    assert not triple[1] and len(triple[2]) == 1
    print(name, "25 32 shift 27, free first move, target", text)
    n, start = longest(g, text, joins, 27, seq)
    assert n >= 21
    print("first best zero-based start", start, "length", n,
          "prefix", text[:n], "remaining", text[n:])
