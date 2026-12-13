"""A concrete sequence of physical displacements, no reset inside a fragment."""

from external import TIED
from mirror import LINES, ZERO, Mirror, Q, fragments

MOVES = dict(zip(Q, [(37, 17, 11, 11, 18, 30), (37, 17, 11, 47), (37, 17, 11, 11, 30)]))


def witnesses(r):
    rows = dict(fragments())
    for l in LINES:
        words = rows[l]
        if l == LINES[2]:
            assert words[5:] == ["s", "aiin", "al"]
            words = words[:5] + ["saiin", "al"]
        z = min(z for z in r.trace(words).values() if all(w not in Q or MOVES[w] == p for w, p in zip(words, z)))
        state = ZERO
        for word, moves in zip(words, z, strict=True):
            state, w = r.replay(moves, state)
            assert w == word
            if word in Q:
                assert tuple(d % 17 for d in moves) == TIED[word]
        yield l, words, z


if __name__ == "__main__":
    for l, words, z in witnesses(Mirror()):
        print(l, *zip(words, z))
