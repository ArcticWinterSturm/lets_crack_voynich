"""One counterexample even when either disc can be selected at each step."""

from choice import Choice
from cuts import Discs, Factors, Reader, cut, fragments, layout


def main():
    word = "qokeedy"
    triple = word * 3
    block = "keedyqokeedyqokee"
    rows = list(fragments())
    assert any(l == "f108v.40" and s[2:5] == [word] * 3 for l, s in rows)
    for l, s in rows:
        if block in "".join(s):
            print(l, *s)
    contexts = [(s[i - 1], s[i + 1]) for _, s in rows for i in range(1, len(s) - 1) if s[i] == word]
    for atom in (cut.SIGN, cut.UNIT):
        for runs in (False, True):
            r = Reader(Choice(layout(Discs.drawn(), atom, runs)), "either")
            f = Factors([r])
            assert list(f.minimal(triple)) == [block]
            assert not f.accepts(block) and f.accepts(block[1:]) and f.accepts(block[:-1])
            states = r.start
            counts = []
            for _ in range(3):
                states = r.run(word, states)
                counts.append(len(states))
            assert counts[1] and not counts[2]
            print(atom, runs, len(r.start), counts, sum(f.accepts(a + word + b) for a, b in contexts), len(contexts))


if __name__ == "__main__":
    main()
