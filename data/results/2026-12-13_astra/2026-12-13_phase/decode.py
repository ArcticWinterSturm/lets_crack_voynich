"""Both repeated inputs fixed within each run. Allow different step counts by block."""

from collections import Counter

from locked import Discs, Split, copies, cut, emit, example, key, layout


def candidates(r, s, w, n):
    if n == 1:
        for path, t, _ in r.walk(s, w):
            yield path
    else:
        for _, t, z in copies(r.walk, w, [s], n):
            yield sum(z, ())


def paths(r, end):
    dp = [((0, 0, 0), ())]
    for w, n in [("daiinsheeal", 1), ("qokeedy", 3), ("qotey", 1), ("qokeey", 2), ("otedyqotaiin", 1)]:
        cache = {}
        nxt = []
        for state, path in dp:
            a, b, l = state
            if state not in cache:
                s = ((b - a) % 68, (l - a) % 68)
                matches = []
                for z in candidates(r, s, w, n):
                    moves = tuple(((a + p) % 68, k) for p, v, k in z)
                    t, out = emit(r, state, moves)
                    if w == "otedyqotaiin" and end is not None and t != end:
                        continue
                    assert "".join(out) == w * n
                    matches.append((t, moves))
                cache[state] = matches
            for t, moves in cache[state]:
                nxt.append((t, path + moves))
        dp = nxt
        print(w, len(dp), len(cache), flush=True)
    return [path for state, path in dp]


def main():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    x, end, text = example()[0]
    options = paths(r, end)
    print(Counter(map(len, options)))
    print("inputs", Counter(map(len, {key(z) for z in options})))
    assert tuple(x) in options
    same = [z for z in options if len(z) == len(x) and key(z) != key(x)]
    if same:
        y = min(same, key=lambda z: sum(a != b for a, b in zip(z, x)))
        t, w = emit(r, (0, 0, 0), y)
        assert t == end and "".join(w) == text
        print("differences", [(i + 1, a, b) for i, (a, b) in enumerate(zip(x, y)) if a != b])


if __name__ == "__main__":
    main()
