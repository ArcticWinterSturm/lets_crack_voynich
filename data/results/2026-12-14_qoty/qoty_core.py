"""Physical paths at offsets (13,32). Collapse ain, aiin and aiiin to N in both streams."""

import itertools
import json
import re
from collections import defaultdict
from functools import lru_cache

from joined import compact, corpus
from orbit_data import Mirror, states

TARGET = "qoty"
PROGRAM = ((52, 4), (28, 4), (26, 4))
SHAPE = (0, 9, 16)
LOCI = {"f58v.32", "f79r.9", "f80r.35", "f80v.24", "f82r.29"}


def arcs(offsets=(13, 32)):
    rings = Mirror(False).rings
    graph = defaultdict(list)
    for i, h in enumerate(offsets):
        for (s, _), ls in states(rings, h).items():
            if s % 2 == i:
                for t, d, w in ls:
                    graph[s, w[0]].append((t, d, w))
    return graph


def paths(table, word, key=None):
    def walk(s, i, path):
        if i == len(word):
            if key is None or len(path) == len(key):
                yield path
            return
        j = len(path)
        if key is not None and j == len(key):
            return
        for t, d, w in table[s, word[i]]:
            if key is not None and j and d % 17 != (key[j] - key[j - 1]) % 17:
                continue
            if word.startswith(w, i):
                yield from walk(t, i + len(w), path + [(s, t, d, w)])

    for s in range(136):
        yield from walk(s, 0, [])


def program(p):
    return tuple(((d - (13 if s % 2 == 0 else 32)) % 68, 3 + v % 2) for s, v, d, z in p)


def shift(k, d):
    return tuple((z + d) % 17 for z in k)


def normalize(k):
    return shift(k, -k[0])


def shape(p):
    vals = [0]
    for s, v, d, z in p[1:]:
        vals.append((vals[-1] + d) % 17)
    return tuple(vals)


def load(path):
    return [{w: tuple(k) for w, k in f.items()} for f, m in json.loads((path / "sixteen.json").read_text())]


def blocks(line):
    ix = [m.start() for m in re.finditer("q", line)]
    return tuple(line[i:j] for i, j in itertools.pairwise(ix))


def fragments():
    for loc, _, z in corpus():
        yield loc, compact("".join(z))


def pairs(known):
    ret = defaultdict(list)
    for loc, line in fragments():
        seq = blocks(line)
        for x, y in itertools.pairwise(seq):
            if x in known and y in known:
                ret[x, y].append(loc)
    return ret


def support(t):
    # A context may be truncated at the remote edge of its first or last emission.
    left = defaultdict(list)
    right = defaultdict(list)
    for (u, _), ls in t.items():
        for v, d, z in ls:
            left[z[-1]].append((v, u, z[::-1]))
            right[z[0]].append((u, v, z))

    @lru_cache(None)
    def allow(x, rev):
        if not x:
            return set(range(136))
        return {
            s
            for s, v, z in (left if rev else right)[x[0]]
            if z.startswith(x) or (x.startswith(z) and v in allow(x[len(z) :], rev))
        }

    return allow
