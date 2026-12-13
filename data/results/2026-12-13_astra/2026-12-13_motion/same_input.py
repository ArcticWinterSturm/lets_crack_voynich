"""Require the same sequence of input residues for all three copies."""

from collections import defaultdict

from quarter import Choice, Discs, Quarter, cut, distance, layout


def paths(rings, shift, policy, states, word):
    edges = defaultdict(list)
    m = Choice(rings)
    for g, l in states:
        for p, w, k in m.moves(g, l, "", "either"):
            if policy == "far3" and k != (3 if distance(0, p) >= distance(g, p) else 4):
                continue
            a, b = (p, g) if k == 3 else (0, p)
            t = ((b - a) % 68, (p + shift - a) % 68)
            if w in word:
                edges[(g, l), w[0]].append((w, t, p, a, k))

    def walk(s, x, origin=0, required=None):
        if not x:
            if not required:
                yield (), s, origin
            return
        if required == ():
            return
        for w, t, p, a, k in edges[s, x[0]]:
            absolute = (p + origin) % 68
            if required and absolute % 17 != required[0]:
                continue
            if not x.startswith(w):
                continue
            for tail, end, off in walk(t, x[len(w) :], (origin + a) % 68, required[1:] if required else None):
                yield ((absolute, w, k),) + tail, end, off

    return walk


def search(shift, policy, runs, word="qokeedy"):
    rings = layout(Discs.drawn(), cut.SIGN, runs)
    r = Quarter(rings, shift, False, policy)
    if not r.run(word * 3, r.start):
        return None
    walk = paths(rings, shift, policy, r.start, word)
    for s in sorted(r.start):
        for one, t, a in walk(s, word):
            key = tuple(p % 17 for p, w, k in one)
            for two, u, b in walk(t, word, a, key):
                for three, v, c in walk(u, word, b, key):
                    return s, key, one, two, three, v, c
    return None


if __name__ == "__main__":
    for policy, runs in [("far3", False), ("either", True)]:
        for shift in range(68):
            witness = search(shift, policy, runs)
            if witness:
                print(policy, shift, witness if shift % 17 == 0 else witness[1], flush=True)
