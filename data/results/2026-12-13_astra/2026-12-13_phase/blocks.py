"""Preserve repeated blocks while moving them to different positions on f108v.40."""

from itertools import permutations

from both import copies
from phase_order import Discs, Quarter, cut, fragments, layout
from same_input import paths


def repeat_relation(r, rings, shift, word, count):
    walk = paths(rings, shift, "either", r.start, word)
    relation = {s: set() for s in r.start}
    for s, t, _ in copies(walk, word, r.start, count):
        relation[s].add(t)
    return relation


def orders(shift, rings, words):
    r = Quarter(rings, shift, False, "either")
    triple = repeat_relation(r, rings, shift, words[2], 3)
    if not any(triple.values()):
        return {}
    double = repeat_relation(r, rings, shift, words[6], 2)
    if not any(double.values()):
        return {}
    rel = {"T": triple, "D": double}
    for c, x in [("P", "".join(words[:2])), ("M", words[5]), ("S", "".join(words[8:]))]:
        rel[c] = {s: r.run(x, [s]) for s in r.start}
    hits = {}
    for order in permutations("PTMDS"):
        states = r.start
        for c in order:
            states = {t for s in states for t in rel[c][s]}
            if not states:
                break
        if states:
            hits["".join(order)] = len(states)
    return hits


def main():
    words = next(s for l, s in fragments() if l == "f108v.40")
    rings = layout(Discs.drawn(), cut.SIGN, True)
    for shift in range(68):
        hits = orders(shift, rings, words)
        print(shift, len(hits), " ".join(o for o in hits if o.startswith("P") and o.endswith("S")), flush=True)


if __name__ == "__main__":
    main()
