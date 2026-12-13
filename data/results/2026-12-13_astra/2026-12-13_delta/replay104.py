"""Find an absolute replay of f104r.17 with two fixed inputs and one empty read."""

from collections import deque

from mirror import fragments
from shared import KEYS, machine

CORE = ((37, 31, 11, 30), (24, 38, 23, 1), (35, 26, 13, 17))


def search(r, rows, allowed):
    history = {(0, 0): ()}
    queue = deque(history)
    while queue:
        s = queue.popleft()
        for d in sorted(allowed):
            (a, b, l), w = r.step((0, *s), d)
            if not w or "@" in w:
                continue
            u = ((b - a) % 68, (l - a) % 68)
            if u not in history:
                history[u] = history[s] + (d,)
                queue.append(u)
    states = {s: (s, ()) for s in history}
    for i, w in enumerate(rows):
        out = {}
        for s, (start, path) in states.items():
            if i == 3:
                (a, b, l), blank = r.step((0, *s), 24)
                if blank:
                    continue
                s = ((b - a) % 68, (l - a) % 68)
            for t, z in r.walk(s, w):
                moves = (24,) + z if i == 3 else z
                if 2 <= i <= 4 and moves != CORE[i - 2]:
                    continue
                if not allowed.issuperset(moves):
                    continue
                out.setdefault(t, (start, path + (moves,)))
        states = out
    if not states:
        return None
    start, seq = min(states.values(), key=lambda x: len(history[x[0]]))
    return history[start], seq


def verify(r, words, seed, seq):
    state, _ = r.replay(seed)
    for i, (w, ds) in enumerate(zip(words, seq, strict=True)):
        parts = []
        for j, d in enumerate(ds):
            state, p = r.step(state, d)
            assert bool(p) != (i == 3 and j == 0)
            parts.append(p)
        assert "".join(parts) == w


def main():
    words = dict(fragments())["f104r.17"]
    readers = [machine(k) for k in KEYS]
    common = {d for d in range(68) if len({r.select(d) for r in readers}) == 1}
    hit = search(readers[0], words, common)
    print("common", len(common), hit)
    for k, r in zip(KEYS, readers):
        result = hit or search(r, words, set(range(68)))
        assert result
        verify(r, words, *result)
        print(k, result if not hit else "verified", len(r.walk((0, 0), words[0])))


if __name__ == "__main__":
    main()
