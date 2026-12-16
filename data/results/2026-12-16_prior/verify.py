"""Compare the overlap and interaction laws with exhaustive outcome assignments on a small example."""

import itertools
from collections import Counter

import numpy as np
from law import interaction
from law import conditioned


def enumerate_scores(cells: list[list[tuple[bool, bool]]]) -> list[int]:
    options = []
    for group in cells:
        outcomes = set(itertools.permutations([o for _, o in group]))
        options.append([sum(e and o for (e, _), o in zip(group, values, strict=True)) for values in outcomes])
    return [sum(choice) for choice in itertools.product(*options)]


def main() -> None:
    a = [[(True, True), (False, False), (False, True)], [(True, False), (False, True)]]
    b = [[(True, True), (True, False), (False, False)], [(True, True), (False, False)]]
    y = conditioned(a)
    other = conditioned(b)
    both = interaction(y, other)
    first, second = enumerate_scores(a), enumerate_scores(b)
    for scores, law in [(first, y), (second, other)]:
        assert np.allclose(law.mass, np.bincount(scores) / len(scores))
    count = Counter(x for x, z in itertools.product(first, second) if x + z == y.observed + other.observed)
    assert np.allclose(both.mass, [count[x] / count.total() for x in range(len(both.mass))])
    symmetric = conditioned([[(True, True), (True, False), (False, False), (False, True)]] * 10)
    assert np.isclose(symmetric.solve("estimate"), 1)
    assert np.isclose(symmetric.solve("lower") * symmetric.solve("upper"), 1)
    assert symmetric.tails()[symmetric.observed] == 1
    assert np.isclose(symmetric.tilted(np.log(symmetric.solve("lower")))[symmetric.observed :].sum(), 0.0125)
    print(len(first) * len(second), "assignments, conditional overlap and interaction verified")
    print("Symmetry and interval endpoints verified")


if __name__ == "__main__":
    main()
