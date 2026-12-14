"""Generate quadrants, q-to-q windows and two known-answer controls from data/."""

import itertools
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

from box.plaintext import latin17
from box.sources import corpora
from flow_data import rows
from opposite_data import Mirror, states


def clock(speed, beat=0, radius=0):
    # The only fitted angle is the initial phase. Units are 1/68 turn.
    c = []
    for t in range(69):
        a = math.tau * beat * t / 68
        c.append(speed * t + round(68 / math.tau * math.atan2(radius * math.sin(a), 1 + radius * math.cos(a))))
    return tuple((b - a) % 68 for a, b in itertools.pairwise(c))


def qwindows(x):
    last = None
    for i, c in enumerate(x):
        if c == "q":
            if last is not None:
                yield x[last:i]
            last = i


def synth(graph, text, period, seed):
    # Random legal ring, uniform rotation at the start. Restart after a letter
    # without any legal ring. Never join around such a break.
    options = defaultdict(list)
    for (s, _), arcs in graph.items():
        for u, d, w in arcs:
            options[s, d].append((u, w))
    rng = random.Random(seed)
    alphabet = list(range(17))
    rng.shuffle(alphabet)
    n = miss = 0
    start = True
    for letter in text:
        if start:
            s = rng.randrange(136)
            t = rng.randrange(68)
            a = rng.randrange(17)
            x = ""
            # Absolute clock window on the preceding move.
            base = rng.randrange(68)
            start = False
        step = period[t]
        base = (base + step) % 68
        b = (alphabet[letter] - base) % 17
        d = (step + b - a) % 68
        if not options[s, d]:
            if x:
                yield x
            miss += 1
            start = True
            continue
        s, w = rng.choice(options[s, d])
        x += w
        a = b
        t = (t + 1) % 68
        n += 1
    if not start and x:
        yield x
    print("planted", seed, "moves", n, "missing", miss, "alphabet", alphabet)


def main():
    directory = Path(sys.argv[1])
    real = [(f, fold, x) for f, fold, x in rows()]
    print("corpus", len(real), sum(len(x) for f, k, x in real))
    for h in (8, 15, 32, 52):
        graph = states(Mirror(False).rings, h)
        lookup = Counter(d for a in graph.values() for _, d, w in a if w.startswith("q"))
        assert not any("q" in w[1:] for a in graph.values() for _, _, w in a)
        print(h, "q displacements", sorted(lookup.items()))
        with (directory / f"graph{h}").open("w") as out:
            for (s, _), arcs in sorted(graph.items()):
                for v, d, w in arcs:
                    print(s, v, d, w, file=out)
    with (directory / "windows").open("w") as out:
        for i in [0, 1]:
            q = [(f, w) for f, fold, x in real if fold == i for w in qwindows(x)]
            print("manuscript", i, len(q), len({x for _, x in q}), len({f for f, x in q}))
            for f, w in q:
                print(i, f, w, file=out)
        text = [
            c
            for row in corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT)
            for word in row
            for c in latin17.fold(word)
        ]
        for label, period, seed in [(2, clock(34), 5710), (4, clock(31, 13, 0.75), 5711)]:
            tape = list(synth(graph, text, period, seed))
            q = [w for x in tape for w in qwindows(x)]
            print("control", label, len(q), len(set(q)))
            for i, w in enumerate(q[:2600]):
                print(label + int(i >= 1300), 0, w, file=out)


if __name__ == "__main__":
    main()
