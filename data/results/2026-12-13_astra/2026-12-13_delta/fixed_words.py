"""Read the repeated qokeedy as one whole word under the fixed position-32 alphabet."""

import sys
from collections import Counter
from pathlib import Path

from latin_probe import spell, vocab
from mirror import Mirror
from qchain import relative
from split import Split, copies


def main():
    directory = Path(sys.argv[1])
    keys = {(directory / f"circle-free-32-{fold}").read_text().split()[0] for fold in [0, 1]}
    words = Counter({spell(w): n for w, n in vocab().items()})
    r = Split(Mirror(False).rings, (32, 32))
    for w in ["qokeedy", "qokedy", "ytaiin", "chol", "okaiin", "sheol"]:
        shapes = {relative(z) for s, t, z in copies(r.walk, w, r.start, 3)}
        print(w, "relative routes", len(shapes))
        for key in sorted(keys):
            candidates = {"".join(key[(c + i) % 17] for c in shape) for shape in shapes for i in range(17)}
            valid = Counter({x: words[x] for x in candidates if words[x]})
            print(key, "strings", len(candidates), "words", len(valid), "most frequent", valid.most_common(5))
            if w == "qokeedy":
                for a in [(0, 0, 8, 2, 13, 11, 1), (0, 0, 8, 2, 13, 1)]:
                    if a in shapes:
                        print("route", a, *["".join(key[(c + i) % 17] for c in a) for i in range(17)])


if __name__ == "__main__":
    main()
