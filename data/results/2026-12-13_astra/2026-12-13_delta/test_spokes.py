"""Recount the witness paths directly with the three absolute pointers."""

import unittest
from collections import Counter
from functools import lru_cache

from minim_state import process, signatures
from minim_witness import PAIRS, events
from spoke_length import KEYS, SPOKES, machine, masks, normal, score, trace


def absolute(r, left, form, right):
    x = normal(left + form + right)
    at = len(normal(left)) + 3

    @lru_cache(None)
    def walk(state, i):
        if i >= len(x):
            return Counter({(): 1})
        out = Counter()
        for d in range(68):
            end, w = r.step(state, d)
            if "@" in w or not w:
                continue
            for cut in range(len(w) if not i else 1):
                piece = w[cut:]
                if not x.startswith(piece, i) and not piece.startswith(x[i:]):
                    continue
                event = (i - cut, state, d, w)
                for tail, f in walk(end, i + len(piece)).items():
                    out[(event,) + tail] += f
        return out

    result = Counter()
    for prefix in r.history.values():
        state, _ = r.replay(prefix)
        for path, f in walk(state, 0).items():
            j = next(j for j, (i, s, d, w) in enumerate(path) if i <= at < i + len(w))
            _i, (a, b, l), d, w = path[j]
            prev = path[j - 1][2] if j else None
            nxt = path[j + 1][2] if j + 1 < len(path) else None
            result[prev, (((b - a) % 68, (l - a) % 68), d, w), nxt] += f
    return result


class Spokes(unittest.TestCase):
    def test_counts(self):
        for k in KEYS:
            r = machine(k)
            matches = events(r)
            possible = trace(r)
            for loc, left, form, right in PAIRS[int(k == 35272)]:
                routes = absolute(r, left, form, right)
                self.assertEqual(routes, matches(left, form, right))
                _state, d, w = next(iter(routes))[1]
                self.assertEqual(len({t for a, t, b in routes}), 1)
                self.assertEqual(w, "aiin")
                slot = SPOKES.index((4, 7 if k == 35272 else 6))
                self.assertEqual(possible(normal(left), normal(right)), (1 << slot, 1 << (d % 17), 1 << d))

    def test_three(self):
        r = machine(35272)
        tr = [(s, w) for (s, _), opts in r.edges.items() for d, w, t in opts if d == 17 and t == (48, 32)]
        self.assertEqual(tr, [((31, 15), "k")])
        self.assertEqual(r.replay((17, 7, 48), (0, 31, 15)), ((35, 55, 19), "kaiinch"))
        for loc, left, form, right in PAIRS[1]:
            self.assertEqual(set(events(r)(left, form, right)), {(17, ((48, 32), 7, "aiin"), 48)})

    def test_subset_sum(self):
        table, encode = masks()
        data = [(1, 1), (4, 2), (4, 3), (130, 3), (409, 2), (44, 1), (511, 2), (44, 1)]
        got = score(data, encode)
        for i in range(0, len(table), 59):
            expected = sum(any(m >> j & 1 and d == n for j, d in enumerate(table[i])) for m, n in data)
            self.assertEqual(expected, got[i])

    def test_contexts(self):
        for key in KEYS:
            r = machine(key)
            find = process(r)
            for x in ("aiin", "qotain", "qotaiin", "daiinchedyaiiin", "lkaiincheyotain", "yaiinchekaincheokaiin"):
                self.assertEqual(find(x), [set(z) for z in zip(*signatures(r, x))])


if __name__ == "__main__":
    unittest.main()
