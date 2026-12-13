"""Require both starts to arise from actual steps since alignment of the three rings."""

from collections import Counter, deque

from last import Discs, Last, final, measured, vocabulary


def reachable(m, tie):
    # State relative to ring 3: (ring 4, outer). Keep one shortest history.
    queue = deque([(0, 0)])
    paths = {(0, 0): ()}
    while queue:
        gap, last = queue.popleft()
        for p, w, k in m.moves(gap, last, "", tie):
            a, b = (p, gap) if k == 3 else (0, p)
            t = ((b - a) % 68, (p - a) % 68)
            if t not in paths:
                paths[t] = paths[gap, last] + ((p, w, k),)
                queue.append(t)
    return paths


def collect(m, tie, starts, x):
    traces = {}
    for gap, last in starts:
        for t in m.trace(x, tie, last, gap):
            traces.setdefault(final(t), ((gap, last), t))
    return traces


def run(m, tie, pairs):
    starts = reachable(m, tie)
    print("reachable", tie, len(starts), max(map(len, starts.values())), flush=True)
    stats = Counter()
    for x in pairs:
        left = collect(m, tie, starts, x)
        if not left:
            continue
        right = collect(m, tie, starts, "qo" + x)
        if not right:
            continue
        stats["both"] += 1
        good = left.keys() & right.keys()
        if good:
            stats[x[0]] += 1
            if x in ("tol", "taiin", "tar", "t", "tchedy", "kol", "keey", "keedy"):
                key = min(good, key=lambda k: (len(k[1]), k))
                print(x, len(good), left[key], right[key], flush=True)
    print("summary", stats, flush=True)


if __name__ == "__main__":
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words and x.startswith("t"))
    m = Last(measured(Discs.drawn()))
    for tie in (3, 4):
        run(m, tie, pairs)
