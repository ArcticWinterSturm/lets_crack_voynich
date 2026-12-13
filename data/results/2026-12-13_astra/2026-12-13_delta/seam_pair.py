"""One step on ring 4 can erase a 17-place difference and change e to o."""

from seam_link import Chain, Discs, Split, close, cut, fragments, layout

WORDS = {"qekaiin", "qokaiin"}
STEPS = (36, 53, 60)


def local(reader):
    for w in sorted(WORDS):
        for s in sorted(reader.start):
            for path, t, _ in reader.walk(s, w):
                if tuple((p, k) for p, x, k in path) == tuple((z, 4) for z in STEPS):
                    reader.verify(s, t, [path])
                    print(w, s, path, t, flush=True)


def solve(r, ids, book, pairs, strict, scope=None):
    records = [book[f"f83r.{i}"] for i in ids]
    chain = Chain(r, records, scope)
    for i, row in zip(ids, chain.rows):
        for j, (w, arcs) in enumerate(row):
            if w not in WORDS or (strict == "neighbours" and i not in (3, 4)):
                continue
            start = target(i)
            row[j] = (w, [z for z in arcs if z[:5] == (start, (60, 44), (0, 0, 7), 2, 0)])
    q = (0, 0, 7)
    chs = {ch: 1 for ch, b, i in pairs if (b, i) == (q, 4)}
    domains = {"chedy": chs, "qekaiin": {q: 16}, "qokaiin": {q: 16}}
    ans = chain.solve(chain.rows, domains)
    print(strict, ids, sorted(chain.shared), "visits", chain.visits, flush=True)
    if ans:
        fixed = {
            w: tuple((k + bits.bit_length() - 1) % 17 for k in shape)
            for w, choices in ans.items()
            for shape, bits in choices.items()
        }
        print(sorted(fixed.items()), flush=True)
        return fixed


def target(i):
    return {2: (67, 51), 3: (8, 52), 4: (25, 52), 6: (8, 52)}[i]


def main():
    book = {loc: w for loc, w in fragments() if loc in {f"f83r.{i}" for i in [1, 2, 3, 4, 6]}}
    r = Split(layout(Discs.drawn(), cut.UNIT, False), (52, 52))
    local(r)
    _, pairs = close(r, book["f83r.4"])
    for ids, mode in [((1, 2, 3, 4, 6), "all"), ((1, 2, 3, 4, 6), "neighbours"), ((3, 4), "all")]:
        ans = solve(r, ids, book, pairs, mode)
        if ans:
            break
    for extra in [set(), {"daiin"}, {"chey"}, {"qotal"}, {"chey", "qotal"}]:
        solve(r, (3, 4), book, pairs, "all", WORDS | {"chedy"} | extra)


if __name__ == "__main__":
    main()
