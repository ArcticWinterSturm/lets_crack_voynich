"""A fresh set of within-ring permutations for two fixed readers."""

import numpy as np
from bipartition import words
from class_forecast import RINGS, TRIALS, model, report, shuffle, tables, transitions
from mirror import Discs, cut


def main():
    device = Discs.drawn()
    items = {r: cut.ring_atoms(r, cut.UNIT) for r in RINGS}
    rng = np.random.default_rng(140617)
    controls = [items] + [shuffle(items, rng) for _ in range(TRIALS)]
    target = transitions(w for _, w in words())
    print("threshold at most 9 of", TRIALS, "per reading, noise 0.01")
    for whole in (False, True):
        name = "whole" if whole else "unit"
        matrices = np.stack([tables(device, draw, whole=whole)[1] for draw in controls])
        report(name, target, matrices, 0.01)
        truth = model(matrices[0], 0.01)
        plant = np.array([rng.multinomial(int(n), p) for n, p in zip(target.sum(axis=1), truth)])
        report("planted-" + name, plant, matrices, 0.01)


if __name__ == "__main__":
    main()
