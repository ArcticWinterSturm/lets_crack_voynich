"""Word counts and neighbouring Latin forms for the partial alphabets."""

import sys
from collections import Counter
from itertools import pairwise
from pathlib import Path

from latin_probe import corpora, fold, spell


def main():
    rows = [z.split() for z in Path(sys.argv[1]).read_text().splitlines()]
    words = Counter()
    pairs = Counter()
    for doc in corpora.texts("latin"):
        prev = None
        for line in corpora.words("latin", tokenizer="model", only=doc.name):
            for raw in line:
                w = spell(fold(raw))
                if not w:
                    continue
                if prev:
                    pairs[prev, w] += 1
                words[w] += 1
                prev = w
    strings = {tuple(row[1:]) for row in rows}
    print("tables strings", len({r[0] for r in rows}), len(strings))
    print(
        "words",
        sum(words.values()),
        [(w, words[w]) for w in ["mirrha", "mira", "mirra", "mora", "mores", "morus", "mera", "meron"]],
    )
    print("min frequency", Counter(min(words[w] for w in row) for row in strings))
    print("single-letter tokens", [(i, sorted({w[i] for w in strings if len(w[i]) == 1})) for i in [6, 8]])
    scores = Counter()
    for a, b, c, t, u, last, sa, al, d, sh, ot, q in strings:
        seqs = [[d, sh, a, a, a, t, c, c, ot, q], [a, a, b, b, a, last], [a, u, a, a, c, sa, al]]
        links = [(x, y) for seq in seqs for x, y in pairwise(seq) if x != y]
        scores[sum(bool(pairs[p]) for p in links)] += 1
    print("non-identical adjacent pairs", len(links), scores)
    for w in ["mirrha", "mirra"]:
        print(w, [(a, b, n) for (a, b), n in pairs.items() if b == w][:16])


if __name__ == "__main__":
    main()
