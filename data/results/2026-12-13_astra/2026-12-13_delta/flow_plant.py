"""Generate a positive control on the same fragment lengths from physical table 3528."""

import random
import sys
from collections import Counter, defaultdict
from itertools import accumulate
from pathlib import Path

from flow_data import graph, machine, write
from flow_report import split


def simulate(r, samples, theta, noise, seed):
    rng = random.Random(seed)
    arcs = defaultdict(list)
    for a, b, d, w in graph(r, 0):
        arcs[a].append((b, d, w))
    cdf = {s: list(accumulate(theta[d] for b, d, w in v)) for s, v in arcs.items()}
    uniform = range(len(r.history))
    base = Counter("abcdefghijklmnopqrstuvwxyzN")
    for _, fold, x in samples:
        if fold == 0:
            base.update(x)
    alphabet = list(base)
    freq = list(accumulate(base.values()))
    for f, i, x in samples:
        s = rng.choice(uniform)
        out = ""
        while len(out) < len(x):
            if rng.random() < noise:
                s = rng.choice(uniform)
                out += rng.choices(alphabet, cum_weights=freq)[0]
            else:
                s, _, w = rng.choices(arcs[s], cum_weights=cdf[s])[0]
                out += w
        yield f, i, out[: len(x)]


def main():
    directory = Path(sys.argv[1])
    target = Path(sys.argv[2])
    samples = list(split(directory / "graph-3528-0"))
    model = (directory / "output-3528-0-0-68-1").read_text().splitlines()
    theta = list(map(float, model[-1].split()[1:]))
    noise = float(next(z for z in model if z.startswith("step 25 ")).split()[-1])
    r = machine(3528)
    artificial = list(simulate(r, samples, theta, noise, 5713))
    for seed in range(4):
        with (target / f"graph-3528-{seed}").open("w") as stream:
            write(stream, r, seed, artificial)


if __name__ == "__main__":
    main()
