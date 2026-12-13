"""Can even one input residue always use its first writable physical copy?"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations

from mirror import fragments
from shared import KEYS, machine

ORDERS = list(permutations(range(4)))
FULL = (1 << 24) - 1
ALL = (1 << 409) - 1
DUAL = (1 << 576) - 1
WITNESSES = ("nchc", "yram", "keeyrche")


def screen(r, dual=False):
    universe = DUAL if dual else ALL
    start = defaultdict(lambda: defaultdict(int))
    within = defaultdict(int)
    partial = defaultdict(lambda: defaultdict(int))
    edges = defaultdict(list)
    previous = defaultdict(set)
    previous[0, 0].add(None)
    legal = defaultdict(set)
    for (s, _), opts in r.edges.items():
        for d, w, t in opts:
            legal[s, d % 17].add(d // 17)
            previous[t].add(r.select(d))
    for (s, c), opts in r.edges.items():
        for d, w, t in opts:
            ix = d % 17
            rejected = sum(
                1 << j for j, order in enumerate(ORDERS) if next(z for z in order if z in legal[s, ix]) != d // 17
            )
            for ring in previous[s] if dual else (None,):
                source = (s, ring) if dual else s
                target = (t, r.select(d)) if dual else t
                if dual:
                    mask = DUAL
                    if ix == 1 and ring == 3:
                        mask ^= rejected * (DUAL // FULL)
                    if ix == 1 and ring == 4:
                        mask ^= sum(FULL << (24 * j) for j in range(24) if rejected >> j & 1)
                else:
                    mask = ALL ^ (rejected << (24 * ix))
                edges[source, c].append((w, target, mask))
                for i in range(len(w)):
                    start[w[i:]][target] |= mask
                    partial[w[: i + 1]][source] |= mask
                    for j in range(i + 1, len(w) + 1):
                        within[w[i:j]] |= mask

    @lru_cache(12000)
    def end(x):
        out = defaultdict(int)
        for start_at in range(1, len(x)):
            prev = end(x[:start_at])
            y = x[start_at:]
            for s, m in prev.items():
                for w, t, mask in edges.get((s, y[0]), ()):
                    if w == y and mask & m:
                        out[t] |= mask & m
        for t, m in start.get(x, {}).items():
            out[t] |= m
        return out

    def accepts(x):
        yes = within.get(x, 0)
        for i in range(1, len(x)):
            right = partial.get(x[i:])
            if not right:
                continue
            for s, m in end(x[:i]).items():
                yes |= m & right.get(s, 0)
                if yes == universe:
                    return yes
        return yes

    return accepts


def main():
    rows = [(l, "".join(s)) for l, s in fragments()]
    tests = Counter(x[i : i + n] for l, x in rows for n in range(3, 10) for i in range(len(x) - n + 1))
    for w in WITNESSES:
        hits = [l for l, x in rows if w in x]
        print(w, tests[w], len(hits), len({l.split(".")[0] for l in hits}), sum(x.endswith(w) for l, x in rows))
    for l, x in rows:
        if "keeyrche" in x:
            print(l, [p for p, y in rows if p.split(".")[0] == l.split(".")[0] and "nchc" in y])
    for key in KEYS:
        test = screen(machine(key))
        two = screen(machine(key), True)
        print(key, flush=True)
        for w in (*WITNESSES, "yar", "yral"):
            ok = (test(w) >> 24) & FULL
            print(
                w,
                ok.bit_count(),
                sorted({1 + 17 * o[0] for j, o in enumerate(ORDERS) if ok >> j & 1}),
                two(w).bit_count(),
            )
        print("two orders", [(w, (two("nchc") & two(w)).bit_count()) for w in WITNESSES[1:]], flush=True)
        live = ALL
        both = DUAL
        for w, n in tests.most_common():
            if n < 5:
                break
            ok = test(w)
            if not ok:
                continue
            updated = both & two(w) if both else 0
            if both != updated:
                print("dual residue 1", w, n, updated.bit_count(), flush=True)
            both = updated
            if (live & ok) >> 24 & FULL != (live >> 24) & FULL:
                print("single residue 1", w, n, ((live & ok) >> 24 & FULL).bit_count(), flush=True)
            live &= ok
        print(
            "remaining single orders by residue", [(live >> (24 * j) & FULL).bit_count() for j in range(17)], flush=True
        )


if __name__ == "__main__":
    main()
