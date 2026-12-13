"""Constrain both repeated blocks on f108v.40 in a single continuous run."""

from cuts import fragments
from same_input import Discs, Quarter, cut, layout, paths


def copies(walk, word, starts, n):
    def extend(s, a, left, key, acc):
        for steps, t, b in walk(s, word, a, key):
            residues = tuple(p % 17 for p, w, k in steps)
            if left == 1:
                yield t, acc + (steps,)
            else:
                yield from extend(t, b, left - 1, residues, acc + (steps,))

    for s in sorted(starts):
        for t, steps in extend(s, 0, n, None, ()):
            yield s, t, steps


def check(shift, rings, words):
    r = Quarter(rings, shift, False, "either")
    if not r.run("".join(words), r.start):
        return None
    prefix = "".join(words[:2])
    triple = words[2]
    bridge = words[5]
    double = words[6]
    suffix = "".join(words[8:])
    assert prefix + triple * 3 + bridge + double * 2 + suffix == "".join(words)
    starts = r.run(prefix, r.start)
    first = paths(rings, shift, "either", r.start, triple)
    second = paths(rings, shift, "either", r.start, double)
    triples = [(s, t, z) for s, t, z in copies(first, triple, starts, 3) if r.run(bridge + double * 2 + suffix, [t])]
    doubles = [
        (s, t, z) for s, t, z in copies(second, double, r.run(triple * 3 + bridge, starts), 2) if r.run(suffix, [t])
    ]
    both = [(a, b) for a in triples for b in doubles if b[0] in r.run(bridge, [a[1]])]
    return triples, doubles, both


def main():
    words = next(s for l, s in fragments() if l == "f108v.40")
    rings = layout(Discs.drawn(), cut.SIGN, True)
    for shift in range(68):
        result = check(shift, rings, words)
        if result is not None:
            print(shift, *map(len, result), flush=True)
            if shift == 51:
                print("sample", result[0][:1], flush=True)


if __name__ == "__main__":
    main()
