"""Write ring-2 input by absolute place. Only differences are directly observable."""

import random
import sys
from collections import defaultdict
from pathlib import Path

from box.plaintext import latin17
from box.sources import corpora
from flow_data import compact, rows
from mirror import Mirror
from split import Split


def edges(shift, rings):
    reader = Split(rings, (shift, shift))
    ids = {s: i for i, s in enumerate(sorted(reader.start))}
    out = defaultdict(list)
    for (s, c), moves in sorted(reader.options.items()):
        for w, t, p, _, k in moves:
            d = (p - s[1] + shift) % 68
            out[ids[s], d % 17].append((ids[t], d + 68 * (k - 3), compact(w)))
    assert len(out) == 17 * len(ids)
    return out


def save(path, options, samples):
    with path.open("w") as stream:
        print(len(options) // 17, sum(map(len, options.values())), file=stream)
        for (s, _), arcs in options.items():
            for t, d, w in arcs:
                print(s, t, d, w, file=stream)
        for f, i, x in samples:
            print(f, i, x, file=stream)


def encode(options, samples, alphabet, plain, seed):
    inv = {x: i for i, x in enumerate(alphabet)}
    rng = random.Random(seed)
    stream = iter(plain)
    for f, fold, x in samples:
        a = rng.randrange(len(options) // 17)
        last = rng.randrange(17)
        text = ""
        truth = ""
        while len(text) < len(x):
            c = next(stream)
            t = inv[c]
            a, step, word = rng.choice(options[a, (t - last) % 17])
            assert (last + step) % 17 == t
            text += word
            truth += latin17.LETTERS17[c]
            last = t
        yield (f, fold, text[: len(x)]), truth


def main():
    directory = Path(sys.argv[1])
    plain = [
        i
        for line in corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
        for word in line
        for i in latin17.fold(word)
    ]
    samples = list(rows())
    rings = Mirror(False).rings
    for shift in [15, 32, 52]:
        opts = edges(shift, rings)
        alphabet = list(range(17))
        random.Random(1700 + shift).shuffle(alphabet)
        while alphabet[0] != 0:
            alphabet = alphabet[1:] + alphabet[:1]
        answer = "".join(latin17.LETTERS17[c] for c in alphabet)
        planted = list(encode(opts, samples, alphabet, plain, 5701 + shift))
        print(shift, len(opts) // 17, sum(map(len, opts.values())), answer, sum(len(t) for _, t in planted))
        save(directory / f"free-{shift}", opts, samples)
        save(directory / f"sim-{shift}", opts, [x for x, y in planted])
        (directory / f"answer-{shift}").write_text("".join(f"{y}\n" for x, y in planted))


if __name__ == "__main__":
    main()
