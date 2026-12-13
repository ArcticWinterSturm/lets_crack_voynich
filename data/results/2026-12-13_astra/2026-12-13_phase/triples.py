"""Find shifts permitting equal inputs over each threefold repetition."""

from both import copies
from phase_order import Discs, Quarter, cut, fragments, layout
from same_input import paths


def cases():
    for l, s in fragments():
        for i in range(len(s) - 2):
            a = s[i]
            if a == s[i + 1] == s[i + 2]:
                yield l, a, s[max(i - 1, 0) : i], s[i + 3 : i + 4]


def evaluate(r, rings, shift, word, before, after):
    walk = paths(rings, shift, "either", r.start, word)
    starts = r.run("".join(before), r.start)
    status = int(bool(r.run(word * 3, r.start)))
    for s, t, _ in copies(walk, word, r.start, 3):
        status = 2
        if s in starts and r.run("".join(after), [t]):
            return 3
    return status


def main():
    rows = list(cases())
    for l, x, a, b in rows:
        print(l, x, *a, *b)
    for atom in (cut.SIGN, cut.UNIT):
        rings = layout(Discs.drawn(), atom, True)
        for shift in range(68):
            r = Quarter(rings, shift, False, "either")
            print(atom, shift, *[evaluate(r, rings, shift, w, a, b) for l, w, a, b in rows], flush=True)


if __name__ == "__main__":
    main()
