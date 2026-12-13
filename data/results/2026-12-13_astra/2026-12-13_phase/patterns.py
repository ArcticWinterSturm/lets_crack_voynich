"""Export the aligned paths and local Latin counts for a fast permutation test."""

import sys
from collections import Counter

from latin_probe import groups, vocab


def encode(word):
    return "".join(chr(65 + s) for s in word)


def main():
    _mid, aligned = groups()
    c = vocab()
    with open(sys.argv[1], "w") as f:
        print(len(c) - int(() in c), len(aligned), file=f)
        for word, n in sorted(c.items()):
            if word:
                print(encode(word), n, file=f)
        for z in sorted(aligned):
            print(*(encode(z[i]) for i in [2, 5, 6, 0, 1, 8, 9]), file=f)
    print(Counter(tuple(len(w) for w in z[:2]) for z in aligned), flush=True)


if __name__ == "__main__":
    main()
