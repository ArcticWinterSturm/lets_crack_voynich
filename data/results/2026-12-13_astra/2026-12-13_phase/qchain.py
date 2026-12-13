"""Re-use each key across the q windows. Keep relative phase BETWEEN words."""

from overhang import spill
from same_word import origin, relative
from split import Discs, Split, copies, cut, layout


def delta(path, zero):
    return tuple((p - zero) % 17 for p, w, k in path)


def f75(r, A):
    out = set()
    for s, t, z in copies(r.walk, "qokeedy", r.start, 2):
        if relative(z) != A:
            continue
        a = origin(z)
        zero = z[0][0][0]
        key = tuple(p % 17 for p, w, k in z[0])
        for _, u, y in copies(r.walk, "qokedy", [t], 2):
            b = next(((p + a) % 68 for step in reversed(y) for p, w, k in reversed(step) if k == 3), a)
            if spill(r, u, "qokeedy", b, key, "ldy"):
                out.add(delta(y[0], zero - a))
    return out


def f108(r, A):
    out = set()
    for s, t, z in copies(r.walk, "qokeedy", r.start, 3):
        if relative(z) != A:
            continue
        base = z[0][0][0]
        for bridge, u, b in r.walk(t, "qotey", origin(z)):
            for first, v, c in r.walk(u, "qokeey", b):
                key = tuple(p % 17 for p, w, k in first)
                if spill(r, v, "qokeey", c, key, "otedyq"):
                    out.add(delta(first, base))
    return out


def f77(r, A, cs):
    out = set()
    for s in r.start:
        for first, t, a in r.walk(s, "qokeedy"):
            if relative([first]) != A:
                continue
            base = first[0][0]
            key = tuple(p % 17 for p, w, k in first)
            for _, u, b in r.walk(t, "qotedy", a):
                for _, v, c in r.walk(u, "qokeedy", b, key):
                    for _, end, d in r.walk(v, "qokeedy", c, key):
                        for C in cs - out:
                            if spill(r, end, "qokeey", d, tuple((i + base) % 17 for i in C), "saiinal"):
                                out.add(C)
                        if out == cs:
                            return out
    return out


def triples(r):
    return {relative(z) for s, t, z in copies(r.walk, "qokedy", r.start, 3)}


def main():
    for runs in [True, False]:
        for pair in [(32, 32), (15, 32), (66, 32)]:
            r = Split(layout(Discs.drawn(), cut.UNIT, runs), pair)
            pool = triples(r)
            A = (0, 0, 8, 2, 13, 11, 1)
            B = f75(r, A)
            C = f108(r, A)
            compatible = {b for b in B if tuple((i - b[0]) % 17 for i in b) in pool}
            print(runs, pair, "B", len(B), "BBB", compatible, "C", len(C), "f77", f77(r, A, C), flush=True)


if __name__ == "__main__":
    main()
