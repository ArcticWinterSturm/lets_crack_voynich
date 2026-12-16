"""Finite field elimination and exact distance to the column space through radius three."""
from itertools import pairwise

import numpy as np
from gaps import Q


def eliminate(a):
    """Return R, T and pivots, with R = T A, T invertible and R in reduced form."""
    r = a.copy() % Q
    t = np.eye(len(a), dtype=np.int64)
    pivots = []
    for j in range(a.shape[1]):
        i = len(pivots)
        options = np.flatnonzero(r[i:, j])
        if not len(options):
            continue
        k = i + options[0]
        inv = pow(int(r[k, j]), -1, Q)
        r[[k, i]] = r[[i, k]]
        t[[k, i]] = t[[i, k]]
        r[i] = r[i] * inv % Q
        t[i] = t[i] * inv % Q
        mult = r[:, j:j+1].copy()
        mult[i] = 0
        r = (r - mult*r[i]) % Q
        t = (t - mult*t[i]) % Q
        pivots.append(j)
    assert np.array_equal(t@a % Q, r) and not r[len(pivots):].any()
    return r, t, pivots


def directions(gaps):
    """One free displacement or one changed reading shared by adjacent gaps."""
    n = len(gaps)
    e = np.eye(n, dtype=np.int64)
    keys = [g.name for g in gaps]
    cols = list(e)
    for i, (left, right) in enumerate(pairwise(gaps)):
        if left.page == right.page and left.right == right.left:
            keys.append(f"{left.page}/mark{left.right}")
            cols.append(e[i]-e[i+1])
    # At the two ends of a run the effect of a mark edit equals a free displacement.
    return keys, np.column_stack(cols)


class Decoder:
    def __init__(self, a, directions):
        self.a = a
        self.d = directions
        _, self.t, self.pivots = eliminate(a)
        self.rank = len(self.pivots)
        self.h = self.t[self.rank:]
        self.one, self.two = {}, {}
        unique = []
        for j, v in enumerate((self.h @ self.d % Q).T):
            if not v.any() or v.astype(np.uint8).tobytes() in self.one:
                continue
            unique.append(j)
            for k in range(1, Q):
                self.one[(k*v % Q).astype(np.uint8).tobytes()] = (j, k)
        self.compact = np.array(list(self.one.values()), dtype=np.int64).reshape(-1, 2)
        self.s = (self.h@self.d[:, self.compact[:, 0]]*self.compact[:, 1] % Q).T.astype(np.int16)
        # One representative per two-event syndrome is sufficient. All three-event
        # solutions split into a singleton and a pair, with no restriction on overlap.
        for i in range(len(unique)):
            first = (i+1)*(Q-1)
            for j in range(i*(Q-1), first):
                additions = ((self.s[first:] + self.s[j]) % Q).astype(np.uint8)
                for k, row in enumerate(additions, first):
                    self.two.setdefault(row.tobytes(), (j, k))

    def search(self, b):
        syndrome = self.h@b % Q
        if not syndrome.any():
            return []
        key = syndrome.astype(np.uint8).tobytes()
        if key in self.one:
            return [self.one[key]]
        if key in self.two:
            return [tuple(self.compact[i]) for i in self.two[key]]
        for j, row in enumerate(((syndrome-self.s) % Q).astype(np.uint8)):
            pair = self.two.get(row.tobytes())
            if pair is not None:
                return [tuple(self.compact[i]) for i in (j, *pair)]
        return None

    def witness(self, b, edits):
        target = b.copy()
        for index, value in edits:
            target -= self.d[:, index]*value
        x = np.zeros(self.a.shape[1], dtype=np.int64)
        x[self.pivots] = (self.t[:self.rank]@target) % Q
        assert np.array_equal(self.a @ x % Q, target % Q)
        return x
