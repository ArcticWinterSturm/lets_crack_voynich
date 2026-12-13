"""Model an explicit change of inner ring on a repeated absolute input letter."""

import random
import sys
from collections import defaultdict
from pathlib import Path

from box.plaintext import latin17
from box.sources import corpora
from fixed_data import Mirror, Split, compact
from flow_report import split


def states(rings, shift):
    reader = Split(rings, (shift, shift))
    lookup = defaultdict(list)
    for (s, _), arcs in sorted(reader.options.items()):
        g, l = s
        for last in [3, 4]:
            if (l - shift - (0 if last == 3 else g)) % 68:
                continue
            u = g * 2 + last - 3
            for w, t, p, _, k in arcs:
                d = (p - l + shift) % 68
                v = t[0] * 2 + k - 3
                assert (v % 2 != u % 2) == (k != last)
                lookup[u, d % 17].append((v, d, compact(w)))
    assert len(lookup) == 136 * 17
    return lookup


def save(path, graph, data):
    with path.open("w") as stream:
        print(136, sum(map(len, graph.values())), file=stream)
        for (u, _), arcs in graph.items():
            for v, d, w in arcs:
                print(u, v, d, w, file=stream)
        for row in data:
            print(*row, file=stream)


def encode(opts, samples, key, plain, seed):
    inv = {latin17.LETTERS17.index(c): i for i, c in enumerate(key)}
    rng = random.Random(seed)
    stream = iter(plain)
    doubles = special = 0
    for f, fold, x in samples:
        a = rng.randrange(136)
        last = rng.randrange(17)
        text = ""
        while len(text) < len(x):
            t = inv[next(stream)]
            arcs = opts[a, (t - last) % 17]
            if t == last and text:
                doubles += 1
                possible = [z for z in arcs if z[1] == 34]
                change = [z for z in possible if z[0] % 2 != a % 2]
                if not change:
                    special += 1
                arcs = change or possible
                assert arcs
            a, step, word = rng.choice(arcs)
            assert (last + step) % 17 == t
            text += word
            last = t
        yield f, fold, text[: len(x)]
    print("doubles, fallback", doubles, special)


def main():
    directory = Path(sys.argv[1])
    plain = [
        i
        for line in corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
        for word in line
        for i in latin17.fold(word)
    ]
    rings = Mirror(False).rings
    for line in (directory / "fixed_info").read_text().splitlines():
        index, _, _, key, _ = line.split()
        h = int(index)
        opts = states(rings, h)
        blocked = [a for (a, d), v in opts.items() if not d and not any(b % 2 != a % 2 and z == 34 for b, z, w in v)]
        print(h, "blocked settings", sorted(blocked))
        real = list(split(directory / f"free-{h}"))
        sim = list(split(directory / f"sim-{h}"))
        changed = list(encode(opts, real, key, plain, 5701 + h))
        for name, data in [("real", real), ("free", sim), ("switch", changed)]:
            save(directory / f"opp-{name}-{h}", opts, data)


if __name__ == "__main__":
    main()
