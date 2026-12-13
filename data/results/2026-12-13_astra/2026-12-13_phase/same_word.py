"""Can the same input emit qokeedy everywhere, up to arbitrary initial orientation?"""

from split import Discs, Split, copies, cut, layout


def relative(z):
    p = z[0][0][0]
    return tuple((q - p) % 17 for q, w, k in z[0])


def origin(z):
    return next((p for steps in reversed(z) for p, w, k in reversed(steps) if k == 3), 0)


def f108(r):
    starts = r.run("daiinsheeal", r.start)
    good = {s for s, t, z in copies(r.walk, "qokeey", r.start, 2) if r.run("otedyqotaiin", [t])}
    return {relative(z) for s, t, z in copies(r.walk, "qokeedy", starts, 3) if r.run("qotey", [t]) & good}


def f75(r):
    out = set()
    middle = {}
    for s, t, z in copies(r.walk, "qokeedy", r.start, 2):
        a = origin(z)
        word = tuple(p % 17 for p, w, k in z[0])
        if t not in middle:
            middle[t] = list(copies(r.walk, "qokedy", [t], 2))
        for _, u, y in middle[t]:
            b = next(((p + a) % 68 for steps in reversed(y) for p, w, k in reversed(steps) if k == 3), a)
            if any(r.run("ldy", [end]) for path, end, c in r.walk(u, "qokeedy", b, word)):
                out.add(relative(z))
                break
    return out


def f77(r):
    out = set()
    for s in r.start:
        for first, t, a in r.walk(s, "qokeedy"):
            word = tuple(p % 17 for p, w, k in first)
            for bridge, u, b in r.walk(t, "qotedy", a):
                for second, v, c in r.walk(u, "qokeedy", b, word):
                    for third, end, d in r.walk(v, "qokeedy", c, word):
                        if r.run("qokeeysaiinal", [end]):
                            out.add(relative([first]))
    return out


def main():
    for pair in [(43, 52), (46, 52)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
        a, b = f108(r), f75(r)
        print(pair, "108", sorted(a), "75", sorted(b), "common", a & b, flush=True)
        c = f77(r)
        print("77", sorted(c), "all", a & b & c, flush=True)


if __name__ == "__main__":
    main()
