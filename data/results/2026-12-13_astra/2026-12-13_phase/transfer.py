"""Generate aligned input options for f86v3.3 independently of the Latin search."""

from decode import Discs, Split, candidates, cut, emit, key, layout
from split import fragments


def other():
    words = next(s for l, s in fragments() if l == "f86v3.3")
    assert words[1:4] == ["ytaiin"] * 3
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    dp = {((0, 0, 0), ())}
    for word, n in [(words[0], 1), (words[1], 3), *((w, 1) for w in words[4:])]:
        by_state = {}
        nxt = set()
        for state, path in dp:
            a, b, l = state
            if state not in by_state:
                s = ((b - a) % 68, (l - a) % 68)
                by_state[state] = []
                for z in candidates(r, s, word, n):
                    moves = tuple(((a + p) % 68, k) for p, v, k in z)
                    t, out = emit(r, state, moves)
                    assert "".join(out) == word * n
                    by_state[state].append((t, key(moves)[: len(moves) // n]))
            for t, letters in by_state[state]:
                nxt.add((t, path + (letters,)))
        dp = nxt
        print(word, len(dp), len({x for t, x in dp}), flush=True)
    return {path for state, path in dp}


if __name__ == "__main__":
    other()
