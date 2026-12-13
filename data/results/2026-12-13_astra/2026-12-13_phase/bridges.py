"""One fixed permutation across the neighbouring words of three q windows."""

from collections import Counter, defaultdict

from cut_check import prefix
from latin_probe import Lexicon, spell, vocab
from qchain import Discs, Split, copies, cut, delta, layout, origin, relative, triples

A = (0, 0, 8, 2, 13, 11, 1)


def first(r, A):
    # f75r.38, A A B B A ldy
    out = defaultdict(set)
    pool = triples(r)
    for s, t, z in copies(r.walk, "qokeedy", r.start, 2):
        if relative(z) != A:
            continue
        origin_a = origin(z)
        zero = z[0][0][0]
        key = tuple(p % 17 for p, w, k in z[0])
        for _, u, y in copies(r.walk, "qokedy", [t], 2):
            if relative(y) not in pool:
                continue
            b = next(((p + origin_a) % 68 for step in reversed(y) for p, w, k in reversed(step) if k == 3), origin_a)
            B = delta(y[0], zero - origin_a)
            for _, end, c in r.walk(u, "qokeedy", b, key):
                for tail, v, d in r.walk(end, "ldy", c):
                    out[B].add(delta(tail, zero))
    return out


def second(r, A):
    # f108v.40, A A A qotey C C then otedyq
    out = defaultdict(set)
    for s, t, z in copies(r.walk, "qokeedy", r.start, 3):
        if relative(z) != A:
            continue
        base = z[0][0][0]
        for bridge, u, b in r.walk(t, "qotey", origin(z)):
            for first, v, c in r.walk(u, "qokeey", b):
                key = tuple(p % 17 for p, w, k in first)
                if any(prefix(r, [end], "otedyq") for _, end, _ in r.walk(v, "qokeey", c, key)):
                    out[delta(first, base)].add(delta(bridge, base))
    return out


def third(r, cs, A):
    # f77r.42, A qotedy A A C then s aiin al
    out = defaultdict(set)
    for s in r.start:
        for first, t, a in r.walk(s, "qokeedy"):
            if relative([first]) != A:
                continue
            base = first[0][0]
            key = tuple(p % 17 for p, w, k in first)
            for bridge, u, b in r.walk(t, "qotedy", a):
                for _, v, c in r.walk(u, "qokeedy", b, key):
                    for _, end, d in r.walk(v, "qokeedy", c, key):
                        for C in cs:
                            for _, last, e in r.walk(end, "qokeey", d, tuple((i + base) % 17 for i in C)):
                                if r.run("saiinal", [last]):
                                    out[C].add(delta(bridge, base))
                                    break
    return out


def run(A, runs):
    print("input", A, "finish runs", runs, flush=True)
    c = vocab()
    lex = Lexicon(c, 1)
    r = Split(layout(Discs.drawn(), cut.UNIT, runs), (32, 32))
    left = first(r, A)
    mid = second(r, A)
    right = third(r, mid, A)
    for group in [left, mid, right]:
        print(len(group), sum(map(len, group.values())), flush=True)
    ace = set()
    for C in right:
        for E in mid[C]:
            for m in lex.search((A, C, E), {}):
                ace.add(tuple(spell(tuple(m[i] for i in q)) for q in (A, C, E)))
    print("A C qotey", len(ace), sorted(ace)[:3], flush=True)
    stats = Counter()
    solutions = Counter()
    for B in left:
        for C in right:
            for m in lex.search((A, B, C), {}):
                stats["abc"] += 1
                stats["abc plus qotey"] += sum(1 for E in mid[C] for _ in lex.search((E,), m))
                stats["abc plus qotedy"] += sum(1 for F in right[C] for _ in lex.search((F,), m))
                for E in mid[C]:
                    for n in lex.search((E,), m):
                        for F in right[C]:
                            for o in lex.search((F,), n):
                                stats["plus both"] += 1
                                for D in left[B]:
                                    for p in lex.search((D,), o):
                                        stats["plus all"] += 1
                                        ws = [tuple(p[i] for i in q) for q in (A, B, C, D, E, F)]
                                        solutions[tuple(map(spell, ws))] = min(c[w] for w in ws)
    print(stats, len(solutions), solutions.most_common(5), flush=True)


if __name__ == "__main__":
    run(A, True)
    run(A, False)
    run((0, 0, 8, 2, 13, 1), False)
