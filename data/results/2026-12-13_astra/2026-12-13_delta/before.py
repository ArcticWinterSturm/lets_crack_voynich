"""Insert one genuinely blank move before a fixed route in longer windows."""

from collections import Counter
from functools import lru_cache

from mirror import fragments
from shared import KEYS, machine

TARGETS = {
    "qokar": (38, 23, 1),
    "qokal": (38, 23, 43),
    "qotaiin": (37, 31, 7),
    "ykeey": (30, 17, 11, 11, 30),
    "ytaiin": (30, 31, 7),
    "qotey": (37, 31, 11, 30),
}


def evaluate(r, rows, width):
    @lru_cache(12000)
    def feed(s, w):
        return frozenset(t for t, z in r.walk(s, w))

    @lru_cache(8000)
    def walk(words):
        states = set(r.history)
        for w in words:
            states = {u for s in states for u in feed(s, w)}
            if not states:
                break
        return states

    @lru_cache(10000)
    def tail(s, words):
        return not words or any(tail(t, words[1:]) for t in feed(s, words[0]))

    @lru_cache(None)
    def routes(s, w):
        out = []
        for d in range(-1, 68):
            if d == -1:
                u = s
            else:
                (a, b, l), piece = r.step((0, *s), d)
                if piece:
                    continue
                u = ((b - a) % 68, (l - a) % 68)
                if u not in r.history:
                    continue
            for t, z in r.walk(u, w):
                if z == TARGETS[w]:
                    out.append((d, t))
        return out

    for target in TARGETS:
        c = Counter()
        new = Counter()
        for l, row in rows:
            for i, w in enumerate(row):
                if w != target or i == 0:
                    continue
                prev = tuple(row[max(0, i - width) : i])
                after = tuple(row[i + 1 : i + width + 1])
                starts = walk(prev)
                if not starts or not any(tail(t, after) for t in r.history):
                    continue
                c["neighbours"] += 1
                if any(tail(t, after) for s in starts for t in feed(s, w)):
                    c["untied"] += 1
                ways = {d for s in starts for d, t in routes(s, w) if tail(t, after)}
                c["plain"] += -1 in ways
                c["blank24"] += 24 in ways
                if -1 not in ways and ways:
                    new.update(ways)
                    c["new"] += 1
        print(width, target, dict(c), new[24], new.most_common(4), flush=True)


if __name__ == "__main__":
    rows = list(fragments())
    for key in KEYS:
        r = machine(key)
        print(key, flush=True)
        for n in (1, 3):
            evaluate(r, rows, n)
