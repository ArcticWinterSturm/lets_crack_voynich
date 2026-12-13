"""No disc selection rule required. Repeat equality and four observed factors."""

from collections import defaultdict

from delta_lines import TRAIN
from forbidden import factors
from mirror import Mirror, fragments
from split import Split

STRINGS = ["oee", "nchc", "yram", "oeryche"]


def repeat(m, x, n, shift):
    # tabulate one occurrence without a mask
    moves = defaultdict(lambda: defaultdict(set))

    def visit(s, i, key):
        if i == len(x):
            moves[key][source].add(s)
            return
        for w, t, p, _, k in m.options.get((s, x[i]), ()):
            if x.startswith(w, i):
                visit(t, i + len(w), key + ((p - s[1] + shift) % 17,))

    for source in m.start:
        visit(source, 0, ())
    for edges in moves.values():
        states = set(edges)
        for _ in range(n):
            states = {u for s in states for u in edges.get(s, ())}
        if states:
            return True
    return False


def main():
    rows = list(fragments())
    print([(x, len({l.split(".")[0] for l, s in rows if x in "".join(s)})) for x in STRINGS])
    for runs in [True, False]:
        rings = Mirror(runs).rings
        hits = []
        for shift in range(68):
            m = Split(rings, (shift, shift))
            if not all(repeat(m, x, 2 if x in TRAIN[-2:] else 3, shift) for x in TRAIN):
                continue
            f = factors(m)
            blocked = [x for x in STRINGS if not f(x)]
            hits.append(shift)
            print(runs, shift, blocked, flush=True)
            assert blocked
            f.cache_clear()
        assert hits == [3, 11, 15, 32, 37, 52, 65]


if __name__ == "__main__":
    main()
