"""Circular spacing of f57v items. Angles enter only this diagnostic."""

import random

import numpy as np
from box.wheel import cut, dealt_items
from box.wheel.two_discs import PLACES, Discs


def centers(items, profile):
    return np.array([a.middle for item in items for a in cut.atoms_of(item, profile)])


def kernel(x, y):
    # For distributions of point masses the integrated squared difference
    # of their centred cumulative counts equals E[k(X-Y)] minus half the
    # corresponding within-sample terms, with k(z) = frac(z)(1-frac(z)).
    z = ((x[:, None] - y[None, :]) / 360) % 1
    return (z * (1 - z)).mean()


def discrepancy(x, y):
    return np.sqrt(max(0, kernel(x, y) - 0.5 * (kernel(x, x) + kernel(y, y))))


def shifts(x, y, z):
    # Joint rotations preserve the internal spacing of y+z, independent ones do not.
    a = len(y) / (len(y) + len(z))
    b = 1 - a

    def terms(t, u):
        return np.array([kernel(t + i * 360 / PLACES, u) for i in range(PLACES)])

    idx = np.arange(PLACES)
    return (
        a * terms(y, x)[:, None]
        + b * terms(z, x)[None, :]
        - a * b * terms(y, z)[(idx[:, None] - idx[None, :]) % PLACES]
        - 0.5 * (kernel(x, x) + a * a * kernel(y, y) + b * b * kernel(z, z))
    )


def main():
    device = Discs.drawn()
    items = {r: cut.items(r) for r in (1, 3, 4)}
    for profile in (cut.GLYPH, cut.SIGN, cut.UNIT):
        x, y, z = (centers(items[r], profile) for r in items)
        inside = np.r_[y, z]
        print(profile, "counts", len(x), len(y), len(z))
        for t in (x, inside):
            ix = np.argmin(abs((t[:, None] - device.place_angles + 180) % 360 - 180), axis=1)
            print("by quarter", np.bincount(ix // 17, minlength=4))
        matrix = shifts(x, y, z)
        ref = discrepancy(x, inside)
        np.testing.assert_allclose(matrix[0, 0], ref**2, atol=1e-12)
        print(
            "same or closer among 68 joint and 4624 independent shifts",
            int((matrix.diagonal() <= matrix[0, 0] + 1e-12).sum()),
            int((matrix <= matrix[0, 0] + 1e-12).sum()),
        )
        if profile != cut.UNIT:
            continue
        scores = []
        for seed in range(500):
            shuffled = dealt_items.dealt_rings(items, random.Random(7210 + seed), matched=True)
            a, b, c = (centers(shuffled[r], profile) for r in items)
            assert tuple(map(len, (x, y, z))) == tuple(map(len, (a, b, c)))
            scores.append(discrepancy(a, np.r_[b, c]))
        print("same or closer among 500 matched deals", sum(v <= ref + 1e-12 for v in scores))
        print("rms as fraction of total mass", round(ref, 6), "dealt mean", round(float(np.mean(scores)), 6))


if __name__ == "__main__":
    main()
