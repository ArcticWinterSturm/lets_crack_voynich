"""Minimum edit class in canonical characters, ignoring gaps inside each fragment."""

from collections import Counter, defaultdict
from functools import lru_cache

from ceiling import Loose
from mirror import Mirror, fragments
from order_check import Fixed
from split import Split


def classify(reader):
    ids = {}
    forward = defaultdict(dict)
    backward = defaultdict(dict)

    def bit(key):
        return 1 << ids.setdefault(key, len(ids))

    ends = sum(bit((s, "")) for s in reader.start)
    for (s, c), opts in reader.edges.items():
        for w, t in opts:
            for i, ch in enumerate(w):
                a = bit((s, "") if i == 0 else (t, w[i:]))
                b = bit((t, w[i + 1 :]))
                for k in (ch, None):
                    forward[k][a] = forward[k].get(a, 0) | b
                backward[ch][b] = backward[ch].get(b, 0) | a

    @lru_cache(12000)
    def step(reverse, mask, ch):
        lookup = (backward if reverse else forward)[ch]
        out = 0
        while mask:
            low = mask & -mask
            out |= lookup.get(low, 0)
            mask -= low
        return out

    def score(x):
        left = [ends]
        for c in x:
            left.append(step(False, left[-1], c))
        if left[-1] & ends:
            return 0
        right = ends
        if step(False, left[-1], None) & right:
            return 1
        for i in reversed(range(len(x))):
            a = left[i]
            jump = step(False, a, None)
            if (a | jump) & right:
                return 1
            right = step(True, right, x[i])
            if not right:
                break
            if jump & right:
                return 1
        return 2

    return score


def main():
    rows = list(fragments())
    r = Mirror()
    import sys

    for name, m in [("loose", Loose(r.rings)), ("free", Split(r.rings, (52, 52))), ("mirror", Fixed(r))]:
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        score = classify(m)
        for n in (20,):
            print(name, n, Counter(score("".join(s)) for l, s in rows if len("".join(s)) >= n), flush=True)
        for l, s in rows:
            if l in ("f77v.7", "f81v.14", "f86v6.2", "f104v.27"):
                print(l, score("".join(s)), flush=True)


if __name__ == "__main__":
    main()
