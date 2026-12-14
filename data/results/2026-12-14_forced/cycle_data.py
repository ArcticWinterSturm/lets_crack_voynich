"""Outer heads forced by adjacent and next-to-adjacent letters in +8 order."""

import sys
from collections import Counter
from itertools import pairwise
from pathlib import Path

import numpy as np
from opposite import Discs, corpora, corpus, cut, inventory, latin17, layout, minimum


def capacity():
    table = layout(Discs.drawn(), cut.UNIT, False)
    for d, mark in [(-1, "dk"), (25, "shk")]:
        head = table[1][(d - 32) % 68][0]
        print("displacement", d, "slot", (d - 32) % 68, "outer head", head)
        assert head == mark
    vocab = inventory([table])
    records = ["".join(pieces) for _, _, pieces in corpus()]
    moves = [minimum(x, vocab) for x in records]
    inside = sum(max(0, n - 2) for n in moves)
    print("fragments", len(records), "minimum moves", sum(moves), "interior pairs at least", inside)
    limits = [sum(x.count(w) for x in records) for w in ["dk", "shk"]]
    print("dk, shk, both", *limits, sum(limits), "maximum per 10000", round(10000 * sum(limits) / inside, 6))
    return inside, sum(limits)


def source(doc):
    for line in corpora.words("latin", tokenizer="model", only=doc.name):
        for word in line:
            x = latin17.fold(word)
            if x:
                yield x


def matrix(tape):
    t = np.arange(len(tape) - 1, dtype=np.int64) % 17
    x = np.array(tape, dtype=np.int64)
    return np.bincount((t * 17 + x[:-1]) * 17 + x[1:], minlength=17**3).reshape((17, 17, 17))


def main():
    directory = Path(sys.argv[1])
    n, limit = capacity()
    print("alphabet", latin17.LETTERS17)
    pooled = np.zeros((17, 17, 17), dtype=np.int64)
    inside = Counter()
    with (directory / "phase_pairs").open("w") as stream:
        print(n, limit, file=stream)
        for doc in corpora.texts("latin"):
            tape = []
            for x in source(doc):
                tape.extend(x)
                inside.update(pairwise(x))
            counts = matrix(tape)
            pooled += counts
            print(doc.name, len(tape) - 1)
            print(doc.name, *counts.ravel(), file=stream)
        print("pooled", *pooled.ravel(), file=stream)
        print("pooled", pooled.sum(), "within", sum(inside.values()))
        print("within", *[inside[i, j] for i in range(17) for j in range(17)], file=stream)


if __name__ == "__main__":
    main()
