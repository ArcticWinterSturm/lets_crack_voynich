"""Common input of qokeedy at multiple loci from the same initial setting."""

from itertools import groupby

from decode import Discs, Split, candidates, cut, emit, key, layout
from split import fragments


def grouped(r, words):
    dp = {((0, 0, 0), ())}
    for word, g in groupby(words):
        n = len(list(g))
        cache = {}
        nxt = set()
        for state, path in dp:
            a, b, l = state
            if state not in cache:
                cache[state] = []
                s = ((b - a) % 68, (l - a) % 68)
                for z in candidates(r, s, word, n):
                    moves = tuple(((a + p) % 68, k) for p, v, k in z)
                    t, out = emit(r, state, moves)
                    assert "".join(out) == word * n
                    cache[state].append((t, key(moves)[: len(moves) // n]))
            for t, letters in cache[state]:
                nxt.add((t, path + (letters,)))
        dp = nxt
    return {path for state, path in dp}


def main():
    rows = dict(fragments())
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    possible = None
    for l in ["f108v.40", "f77r.29", "f75r.38", "f77r.42"]:
        words = rows[l]
        if l == "f108v.40":
            words = words[:8]
        paths = grouped(r, words)
        ids = [i for i, (w, g) in enumerate(groupby(words)) if w == "qokeedy"]
        keys = {path[ids[0]] for path in paths if len({path[i] for i in ids}) == 1}
        possible = keys if possible is None else possible & keys
        print(l, len(paths), len(keys), len(possible), sorted(keys)[:4], flush=True)


if __name__ == "__main__":
    main()
