"""Summarize the two controls separately."""

import sys

import numpy as np

a = np.loadtxt(sys.argv[1], skiprows=1)
assert a.shape == (68, 40)
for label, pool in [("all", a[:, 2:21]), ("interior", a[:, 21:])]:
    delta = a[:, 1] - pool.mean(axis=1)
    print(label, "mean excess", round(delta.mean(), 2))
    for k in [0, 2, 15, 17, 19, 32, 34, 36, 49, 51, 53, 66, *np.argsort(-delta)[:4]]:
        print(
            k,
            int(a[k, 1]),
            round(float(pool[k].mean()), 2),
            round(float(delta[k]), 2),
            sum(pool[k] >= a[k, 1]),
            sum(delta >= delta[k]),
        )
