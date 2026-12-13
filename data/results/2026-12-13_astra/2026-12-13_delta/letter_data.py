"""Supply the Latin model, a concealed alphabet and a continuous held-out Latin control."""

import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from box.plaintext import latin17
from box.sources import corpora
from flow_data import graph, machine, rows, write


def sample(r, letters, alphabet, source, error, seed):
    inv = {x: i for i, x in enumerate(alphabet)}
    rng = random.Random(seed)
    arcs = defaultdict(list)
    for a, b, d, w in graph(r, 0):
        arcs[a, d % 17].append((b, w))
    n = len(r.history)
    assert len(arcs) == 17 * n
    freq = Counter("abcdefghijklmnopqrstuvwxyzN")
    for f, fold, x in source:
        if fold == 0:
            freq.update(x)
    symbols = list(freq)
    weights = list(freq.values())
    stream = iter(letters)
    for f, fold, x in source:
        raw = ""
        plain = ""
        s = rng.randrange(n)
        while len(raw) < len(x):
            if rng.random() < error:
                raw += rng.choices(symbols, weights=weights)[0]
                s = rng.randrange(n)
                continue
            c = next(stream)
            s, w = rng.choice(arcs[s, inv[c]])
            plain += latin17.LETTERS17[c]
            raw += w
        yield (f, fold, raw[: len(x)]), plain


def main():
    directory = Path(sys.argv[1])
    held = latin17.PLANT_TEXT
    model = latin17.LatinModel.trained(held)
    np.savetxt(directory / "latin17", np.exp2(np.vstack([model.bigram, model.unigram])))
    print("training", model.texts, model.letters)
    if len(sys.argv) > 2:
        return
    letters = [
        i for line in corpora.words("latin", tokenizer="model", only=held) for w in line for i in latin17.fold(w)
    ]
    alphabet = list(range(17))
    random.Random(570017).shuffle(alphabet)
    print("held out", held, len(letters), "answer", "".join(latin17.LETTERS17[j] for j in alphabet))
    samples = list(rows())
    r = machine(3528)
    for noise in [0, 10]:
        synthetic = list(sample(r, letters, alphabet, samples, noise / 100, 570068))
        print("noise percent", noise, "used", sum(len(p) for x, p in synthetic))
        with (directory / f"plant-{noise}").open("w") as stream:
            write(stream, r, 0, [x for x, p in synthetic])
        (directory / f"truth-{noise}").write_text("".join(f"{p}\n" for x, p in synthetic))


if __name__ == "__main__":
    main()
