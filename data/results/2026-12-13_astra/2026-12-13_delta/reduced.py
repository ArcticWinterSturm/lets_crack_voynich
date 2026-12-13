"""Smallest subsets of the eight repeats needed after three recurrent factors."""

from itertools import combinations

from offsets import STRINGS, TRAIN, Mirror, Split, factors, repeat


def main():
    allowed = []
    for runs in [True, False]:
        rings = Mirror(runs).rings
        for shift in range(68):
            m = Split(rings, (shift, shift))
            f = factors(m)
            valid = all(f(x) for x in STRINGS[:3])
            f.cache_clear()
            if valid:
                possible = {x for x in TRAIN if repeat(m, x, 2 if x in TRAIN[-2:] else 3, shift)}
                allowed.append((runs, shift, possible))
        print(runs, [s for r, s, p in allowed if r == runs], flush=True)
    for n in range(9):
        ok = [w for w in combinations(TRAIN, n) if {s for r, s, p in allowed if set(w) <= p} == {52}]
        if ok:
            print(n, ok)
            break


if __name__ == "__main__":
    main()
