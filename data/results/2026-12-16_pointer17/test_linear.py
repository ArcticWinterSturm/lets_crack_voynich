"""Independent checks for the tiny-field distance algorithm."""
from itertools import product

import numpy as np
from gaps import Q
from linear import Decoder


def test_small_code():
    # Exhaust all 17**3 error vectors with and without a fitted coefficient.
    rng = np.random.default_rng(54812)
    edits = np.array(list(product(range(Q), repeat=3)))
    weights = (edits != 0).sum(axis=1)
    for a in (np.zeros((4, 1), dtype=int), np.array([[1], [1], [3], [0]])):
        d = np.array([[1, 0, 0], [0, 1, 0], [0, -1, 1], [0, 0, 0]])
        dec = Decoder(a, d)
        distances = {}
        for k in range(Q):
            for row, w in zip((edits@d.T+k*a[:, 0]) % Q, weights, strict=True):
                key = tuple(row)
                distances[key] = min(w, distances.get(key, 4))
        for _ in range(200):
            b = rng.integers(0, Q, size=4)
            b[-1] = rng.integers(0, 2)
            result = dec.search(b)
            assert (4 if result is None else len(result)) == distances.get(tuple(b), 4)
            if result is not None:
                dec.witness(b, result)


def test_no_checks():
    a = np.eye(4, dtype=int)
    dec = Decoder(a, a)
    b = np.array([3, 5, 6, 9])
    assert dec.search(b) == []
    assert np.array_equal(dec.witness(b, []), b)
