"""Verify the q competitor independently in absolute coordinates and audit the samples."""

import unittest
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

from bench_q import samples
from copy_bound import audit, cap, counts, wager
from doublet import PAIR, forced, index
from loop_read import LOOP, PATH
from mirror import Discs, cut, fragments, layout
from priority import ORDERS, WITNESSES, screen
from q_pairs import hits, matches
from shared import KEYS, machine


def direct(r, order=None, ban=None):
    graph = defaultdict(list)
    for (s, _), opts in r.edges.items():
        for d, w, t in opts:
            if d != ban:
                graph[s].append((d, w, t))
    if order:
        for s, opts in graph.items():
            first = min((d for d, w, t in opts if d % 17 == 1), default=None, key=lambda d: order.index(d // 17))
            graph[s] = [(d, w, t) for d, w, t in opts if d % 17 != 1 or d == first]

    @lru_cache(None)
    def extend(s, x):
        return any(w.startswith(x) or (x.startswith(w) and extend(t, x[len(w) :])) for _, w, t in graph[s])

    def accepts(x):
        return any(
            x in w or any(x.startswith(w[j:]) and extend(t, x[len(w) - j :]) for j in range(len(w)))
            for opts in graph.values()
            for _, w, t in opts
        )

    return accepts


class Forecast(unittest.TestCase):
    def test_doublet(self):
        for key in KEYS:
            r = machine(key)
            count = index(r)
            start = (0, 4, 56)
            self.assertEqual(r.replay(PATH, start), ((60, 64, 48), LOOP))
            self.assertEqual(r.replay(PATH * 17, start), (start, LOOP * 17))
            for x in (PAIR, LOOP):
                paths = count(x)
                self.assertTrue(forced(paths))
                self.assertTrue(all(n == 4 for path in paths for i, d, w, s, n in path))
                aligned = [z for s in r.history for _, z in r.walk(s, x)]
                self.assertEqual(len(aligned), count(x, True).total())
                # Count backwards, independently of the tagged recursion.
                dp = [Counter() for _ in x]
                total = 0
                for i in reversed(range(len(x))):
                    for (s, c), opts in r.edges.items():
                        for d, w, t in opts:
                            for j in range(len(w) if not i else 1):
                                tail = w[j:]
                                if tail.startswith(x[i:]):
                                    dp[i][s] += 1
                                elif x.startswith(tail, i):
                                    dp[i][s] += dp[i + len(tail)][t]
                total = dp[0].total()
                self.assertEqual(total, paths.total())
            self.assertFalse(forced(count("qokeeyrchey")))

    def test_orders(self):
        for key in KEYS:
            r = machine(key)
            test = screen(r)
            two = screen(r, True)
            for i, order in enumerate(ORDERS):
                check = direct(r, order)
                for w in WITNESSES:
                    self.assertEqual(bool(test(w) >> (24 + i) & 1), check(w))
                    self.assertEqual(bool(two(w) >> (25 * i) & 1), check(w))
            for w, d in zip(WITNESSES, (35, 1, 1)):
                self.assertTrue(direct(r)(w))
                self.assertFalse(direct(r, ban=d)(w))

    def test_absolute(self):
        for runs, shift in product([True, False], [15, 52]):
            rings = layout(Discs.drawn(), cut.UNIT, runs)
            # Fix the outer pointer to zero by rotating all three pointers.
            states = {(0, 0)} | {(a, b) for i in range(68) for a, b in [(i, -shift % 68), (-shift % 68, i)]}
            seen = Counter()
            for a, b in states:
                choices = []
                for p in range(68):
                    hd = rings[1][p][0]
                    variants = []
                    for disc, offset in [(3, a), (4, b)]:
                        out = hd + rings[disc][(p - offset) % 68][int(bool(hd))]
                        if not out or "@" in out:
                            out = "-"
                        self.assertNotIn("q", out[1:])
                        variants.append(out[0])
                    choices.append(variants)
                for first in range(17):
                    for row in product(*choices[first::17]):
                        if "q" not in row:
                            continue
                        self.assertEqual(row.count("q"), 1)
                        self.assertTrue(set(row) & set("spr"))
                        seen[(first + 17 * row.index("q") + shift) % 68, sum(c in "spr" for c in row)] += 1
            self.assertEqual(audit(runs, shift), (len(states), seen))

    def test_states(self):
        for key in KEYS:
            self.assertEqual(min(n for _, n in cap(key)), 3)

    def test_independent_sampling(self):
        raw = Counter((p, b, s, q) for p, t, b, s, q in samples(fragments()) if t == "eol")
        direct = list(hits())
        self.assertEqual(
            raw, Counter((h.locus.split(".")[0], "".join(h.before)[-2:], h.sh, h.after.startswith("q")) for h in direct)
        )
        v = Counter((h.sh, h.after.startswith("q")) for cell in matches(direct).values() for h in cell)
        self.assertEqual([v[a, b] for a in (True, False) for b in (True, False)], [16, 17, 1, 28])

    def test_ends(self):
        self.assertEqual(counts([("f.1", ["sh", "edy", "qo", "edy"]), ("f.1", ["s"])], "edy")["f"], Counter("q-"))
        self.assertGreater(wager(1, 1, 0.5, 0.4), 0)
        self.assertLess(wager(1, 2, 0.5, 0.4), 0)


if __name__ == "__main__":
    unittest.main()
