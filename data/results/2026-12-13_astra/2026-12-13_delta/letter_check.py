"""Look for Latin three-letter statistics never used to fit the key or choose the path."""

import sys
from collections import Counter
from pathlib import Path

import numpy as np
from box.plaintext import latin17
from letter_report import SOURCES


def measure(rows, model):
    triples = np.zeros((17, 17, 17))
    length = Counter()
    examples = []
    for i, chunk in rows:
        for x in chunk.split("."):
            if not x:
                continue
            length[len(x)] += 1
            if len(x) < 3:
                continue
            examples.append((len(x), int(i), x))
            seq = latin17.fold(x)
            assert len(x) == len(seq)
            for a, b, c in zip(seq, seq[1:], seq[2:]):
                triples[a, b, c] += 1
    # Hold the two outside-letter distributions fixed for each middle letter.
    independent = (
        triples.sum(axis=2)[:, :, None]
        * triples.sum(axis=0)[None, :, :]
        / np.maximum(triples.sum(axis=(0, 2))[None, :, None], 1)
    )
    assert np.allclose(independent.sum(axis=2), triples.sum(axis=2))
    inc = model.trigram - model.bigram[None, :, :]
    gain = (triples * inc).sum() / triples.sum()
    excess = ((triples - independent) * inc).sum() / triples.sum()
    print(
        "letters, runs, triples, gain, excess",
        sum(k * v for k, v in length.items()),
        length.total(),
        int(triples.sum()),
        round(gain, 6),
        round(excess, 6),
    )
    print("longest", sorted(examples, key=lambda u: (-u[0], u[1]))[:2])


def main():
    directory = Path(sys.argv[1])
    model = latin17.LatinModel.trained(latin17.PLANT_TEXT)
    for src in SOURCES:
        if src.startswith("plant"):
            print("truth", src)
            measure(enumerate((directory / src.replace("plant-", "truth-")).read_text().splitlines()), model)
        for case in ["first", "learn", "local"]:
            print(case, src)
            samples = []
            for fold in [0, 1]:
                path = directory / f"decoded-{case}-{src}-{fold}"
                for row in path.read_text().splitlines():
                    i, _f, _x, out, *_ = row.split()
                    samples.append((i, out))
            measure(samples, model)


if __name__ == "__main__":
    main()
