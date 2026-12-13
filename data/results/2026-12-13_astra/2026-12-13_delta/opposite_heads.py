"""What can an opposite copy on the same inner ring actually print?"""

from collections import Counter, defaultdict
from itertools import chain

from opposite import Discs, corpus, cut, layout, limits


def form(r, shift, k):
    head = r[1][(34 - shift) % 68][0]
    return head + r[k][34][int(bool(head))]


def slots(x, targets):
    # Every occurrence is an upper bound. Even overlapping starts are retained.
    x = x[1:]
    full = sum(x.startswith(target, i) for i in range(len(x)) for target in targets)
    clipped = int(any(x.endswith(target[:j]) for target in targets for j in range(1, len(target))))
    return full, clipped


def main():
    examples = [z for _, _, z in corpus()]
    joined = ["".join(z) for z in examples]
    device = Discs.drawn()
    tables = [layout(device, atom, b) for atom in (cut.UNIT, cut.SIGN, cut.GLYPH) for b in [False, True]]
    for r in tables:
        assert r[3][34] == ("k", "k") and r[4][34] == ("s", "s")
    for name, rows in [("fragment", joined), ("group", list(chain.from_iterable(examples)))]:
        n = limits(rows, tables[:2], "sal")[1]
        print(name, n)
        for shift in [15, 32, 52]:
            targets = {form(tables[0], shift, k) for k in (3, 4)}
            assert all(form(tables[1], shift, k) in targets for k in (3, 4))
            full, extra = map(sum, zip(*(slots(x, targets) for x in rows)))
            print(shift, sorted(targets), full, extra, round(full / n, 7), round((full + extra) / n, 7))
    n = limits(joined, tables, "sal")[1]
    print("all policies", n)
    for shift in [15, 32, 52]:
        targets = {form(r, shift, k) for k in (3, 4) for r in tables}
        print(shift, sorted(targets), *map(sum, zip(*(slots(x, targets) for x in joined))))
    counts = Counter(x[i:j] for x in joined for i in range(1, len(x)) for j in range(i + 1, min(i + 6, len(x)) + 1))
    groups = defaultdict(list)
    for h in range(68):
        pair = tuple(form(tables[0], h, k) for k in (3, 4))
        groups[pair].append(h)
    print("unit, same inner ring, complete movements")
    for pair, hs in sorted(groups.items(), key=lambda z: -sum(counts[w] for w in z[0])):
        print(*pair, sum(counts[w] for w in pair), hs)


if __name__ == "__main__":
    main()
