"""Enumerate forced relative settings on full normalised fragments with aligned ends."""

from collections import Counter, defaultdict
from functools import lru_cache

from spoke_length import KEYS, PAT, fragments, machine, normal


def process(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}
    table = defaultdict(list)
    for (s, c), opts in r.edges.items():
        for d, w, t in opts:
            table[w].append((ids[s], ids[t], s, d))

    def find(x):
        x = normal(x)
        back = [0] * (len(x) + 1)
        back[-1] = sum(ids.values())
        arcs = defaultdict(list)
        limit = max(map(len, table))
        for end in reversed(range(1, len(x) + 1)):
            if not back[end]:
                continue
            for i in range(max(end - limit, 0), end):
                for ss, tt, s, d in table.get(x[i:end], ()):
                    if tt & back[end]:
                        back[i] |= ss
                        arcs[i].append((end, ss, tt, s, d))
        if not back[0]:
            return []
        start = back[:1] + [0] * len(x)
        choices = defaultdict(set)
        for i in range(len(x)):
            for j, ss, tt, s, d in arcs[i]:
                if start[i] & ss:
                    start[j] |= tt
                    if x[j - 1] == "n":
                        choices[j].add((s, d))
        return [choices[j] for j in sorted(choices)]

    return find


def signatures(r, text):
    x = normal(text)

    @lru_cache(None)
    def walk(i, s):
        if i == len(x):
            return Counter({(): 1})
        out = Counter()
        for d, w, t in r.edges.get((s, x[i]), ()):
            if x.startswith(w, i):
                for z, f in walk(i + len(w), t).items():
                    out[(((s, d),) if "n" in w else ()) + z] += f
        return out

    return sum((walk(0, s) for s in r.history), Counter())


def consistent(sig, observed):
    return len(set(zip(sig, observed))) == len(set(sig))


def inspect(r, rows):
    find = process(r)
    forced = {}
    one = defaultdict(list)
    total = 0
    count = 0
    for i, (l, x) in enumerate(rows):
        opts = find(x)
        if not opts:
            continue
        obs = [len(v) for v in PAT.findall(x)]
        assert len(opts) == len(obs)
        count += 1
        total += len(opts)
        for j, (n, v) in enumerate(zip(obs, opts)):
            if len(v) == 1:
                event = next(iter(v))
                forced[i, j] = event
                one[event].append((l, j, n))
        if l in ("f77r.36", "f77r.43", "f107r.33"):
            spec = signatures(r, x)
            assert opts == [set(o) for o in zip(*spec)]
            print(l, obs, spec.total(), len(spec), sum(f for z, f in spec.items() if consistent(z, obs)))
            print("moves", [sorted({d for s, d in v}) for v in opts])
            if l == "f107r.33":
                print("consistent signatures", [(z, f) for z, f in spec.items() if consistent(z, obs)])
    print(
        "fragments, sites, forced, events, conflicting",
        count,
        total,
        len(forced),
        len(one),
        sum(len({n for l, j, n in v}) > 1 for v in one.values()),
    )
    for event, v in sorted(one.items()):
        if len({n for l, j, n in v}) > 1:
            print(event, v)
    return forced


def main():
    rows = [
        (l, x) for l, words in fragments() for x in ["".join(words)] if "n" in x and x.count("n") == len(PAT.findall(x))
    ]
    results = []
    for k in KEYS:
        print(k, flush=True)
        results.append(inspect(machine(k), rows))
    shared = defaultdict(list)
    for i, j in sorted(set.intersection(*(set(g) for g in results))):
        l, x = rows[i]
        m = list(PAT.finditer(x))[j]
        shared[tuple(g[i, j] for g in results)].append((l, len(m[1]), x[max(m.start() - 5, 0) : m.end() + 4]))
    print("common")
    for key, v in shared.items():
        print(key, v)


if __name__ == "__main__":
    main()
