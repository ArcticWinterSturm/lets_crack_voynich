"""Reconstruct complete movements and check them against the absolute pointers."""

from collections import Counter
from itertools import pairwise

from opposite_local import Discs, Split, cut, layout


def walks(reader, word):
    sizes = Counter()
    shapes = set()
    example = None
    for s in sorted(reader.start):
        for path, t, _ in reader.walk(s, word):
            reader.verify(s, t, [path])
            steps = tuple((b[0] - a[0]) % 68 for a, b in pairwise(path))
            forms = tuple((i, d) for i, d in enumerate(steps, 1) if d % 17 == 0)
            sizes[forms] += 1
            shape = tuple((p - path[0][0]) % 17 for p, w, k in path)
            shapes.add(shape)
            if example is None or len(path) < len(example[1]):
                example = s, path
    return sizes, shapes, example


def main():
    for h, words in [(52, ["qekaiin", "qokaiin", "qekain", "qekaiiin"]), (8, ["qokeechy", "qokeey", "qkeey"])]:
        for atom, runs in [(cut.UNIT, False), (cut.UNIT, True), (cut.SIGN, True)]:
            reader = Split(layout(Discs.drawn(), atom, runs), (h, h))
            for w in words:
                sizes, shapes, example = walks(reader, w)
                print(h, atom, runs, w, sum(sizes.values()), len(shapes), sizes[()], sizes.most_common(4), flush=True)
                if len(shapes) <= 10:
                    print("relative input", sorted(shapes))
                if w in ("qekaiin", "qokeechy", "qkeey", "qokaiin"):
                    print("example", example)


if __name__ == "__main__":
    main()
