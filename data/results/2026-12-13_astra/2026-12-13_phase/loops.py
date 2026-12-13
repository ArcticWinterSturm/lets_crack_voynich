"""One moving inner pointer collapses the problem to sums of successive differences."""

from collections import Counter, defaultdict
from itertools import pairwise

from collision import Split, emit
from phase_order import Discs, cut, fragments, layout


def pieces(rings, k, shift):
    table = defaultdict(list)
    for d in range(68):
        h = rings[1][(d - shift) % 68][0]
        v = rings[k][d][int(bool(h))]
        if h + v and "@" not in h + v:
            table[(h + v)[0]].append((h + v, d))
    return table


def outcomes(table, word):
    dp = [set() for _ in range(len(word) + 1)]
    dp[0].add(0)
    for i, c in enumerate(word):
        if not dp[i]:
            continue
        for w, d in table.get(c, ()):
            if word.startswith(w, i):
                dp[i + len(w)].update((p + d) % 68 for p in dp[i])
    return dp[-1]


def routes(table, word):
    if not word:
        yield ()
        return
    for w, d in table.get(word[0], ()):
        if word.startswith(w):
            for rest in routes(table, word[len(w) :]):
                yield (d,) + rest


def replay():
    rings = layout(Discs.drawn(), cut.UNIT, True)
    r = Split(rings, (32, 32))
    st, out = emit(r, (0, 0, 0), [(0, 4)])
    print("entry", st, out)
    assert st == (0, 0, 32)
    delta = (16, 0, 8, 11, 11, 66, 58)
    for i in range(3):
        p = st[1]
        steps = []
        for d in delta:
            p = (p + d) % 68
            steps.append((p, 4))
        st, out = emit(r, st, steps)
        assert "".join(out) == "qokeedy"
        print(steps, [p % 17 for p, k in steps], out, st)


def main():
    replay()
    rows = list(fragments())
    freq = Counter(w for l, s in rows for w in s)
    repeats = Counter(x for l, s in rows for x, y in pairwise(s) if x == y)
    print("types", len(freq), len(repeats))
    rings = layout(Discs.drawn(), cut.UNIT, True)
    stats = []
    for k in (3, 4):
        for shift in range(68):
            table = pieces(rings, k, shift)
            good = {w: v for w in freq if (v := outcomes(table, w))}
            loops = {w for w, v in good.items() if v & {0, 17, 34, 51}}
            stats.append((len(loops & repeats.keys()), len(loops), len(good), k, shift))
            if "qokeedy" in loops:
                print("qokeedy", k, shift, [z for z in routes(table, "qokeedy") if sum(z) % 17 == 0][:12])
            if (k, shift) == (4, 32):
                print("32", stats[-1], freq.most_common(3), sorted((w, repeats[w]) for w in loops & repeats.keys()))
    print("best", sorted(stats, reverse=True)[:6])


if __name__ == "__main__":
    main()
