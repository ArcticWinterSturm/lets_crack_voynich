"""Cross-check local return counts using the original absolute-pointer update."""

import unittest
from collections import Counter
from functools import lru_cache

from orientation import KEYS, angles, lattice, machine, mod, normal, rotate
from wheel_return import LOOP, WINDOWS, paths


def independent(r, left, x, right):
    left, x, right = map(normal, (left, x, right))
    text = left + x + right
    i0 = len(left)
    i1 = i0 + len(x)

    @lru_cache(None)
    def walk(state, i):
        if i >= len(text):
            return Counter({(): 1})
        out = Counter()
        for d in range(68):
            after, w = r.step(state, d)
            if not w or "@" in w:
                continue
            for cut in range(1 if i else len(w)):
                tail = w[cut:]
                if not text.startswith(tail, i) and not tail.startswith(text[i:]):
                    continue
                j = i + len(tail)
                assert not i < i0 < j and not i < i1 < j
                here = ((state, d, after),) if i0 <= i < i1 else ()
                for suffix, count in walk(after, j).items():
                    out[here + suffix] += count
        return out

    ans = Counter()
    for prefix in r.history.values():
        state, _ = r.replay(prefix)
        for history, n in walk(state, 0).items():
            ans[tuple(d for _, d, _ in history), history[0][0] == history[-1][2]] += n
    return ans


class TestReturn(unittest.TestCase):
    def test_return(self):
        for k, a, b in zip(KEYS, [298, 194, 168], [13, 30, 18]):
            r = machine(k)
            for (_, left, x, right), num in zip(WINDOWS[:2], [a, b]):
                answer = paths(r, left, x, right)
                self.assertEqual(independent(r, left, x, right), answer)
                self.assertEqual(answer.total(), num)
                self.assertEqual(answer[LOOP, True], num if num != 30 else 15)
            for i in range(68):
                start = (i, 17, 1)
                self.assertEqual(r.replay(LOOP, start), (start, "ytaiin"))

    def test_longer_flank(self):
        for key, z, n, m in zip(KEYS, [(), (30, 31, 4), LOOP], [0, 308, 168], [0, 56, 28]):
            r = machine(key)
            a, x, b = "lshechytshyqokeedykain", "ytaiin", "chees"
            self.assertEqual(independent(r, a, x, b), paths(r, a, x, b))
            self.assertEqual(paths(r, a, x, b), Counter({(z, z == LOOP): n}))
            self.assertEqual(paths(r, a, x, b, whole_start=True), Counter({(z, z == LOOP): m}))
            self.assertFalse(paths(r, a, x, b + "tairo"))

    def test_angles(self):
        for d in range(68):
            self.assertEqual(rotate(1 << 61, d), 1 << ((61 + d) % 68))
            self.assertEqual(mod(rotate(1 << 61, d), 17), 1 << ((61 + d) % 17))
        r = machine(3528)
        ids, build = lattice(r)
        _, left, x, right = WINDOWS[0]
        text = normal(left + x + right)
        self.assertEqual(angles(text, ids, build(text), "distance")[-1], 1)


if __name__ == "__main__":
    unittest.main()
