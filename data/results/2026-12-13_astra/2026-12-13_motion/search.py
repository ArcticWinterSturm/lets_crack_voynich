"""Minimum separation of the two outer markers consistent with equal input and end."""

from collections import Counter, defaultdict

from last import Discs, Last, distance, final, measured, vocabulary


def possibilities(m, x, tie):
    out = defaultdict(list)
    for start in range(68):
        for t in m.trace(x, tie, start):
            out[final(t)].append((start, t))
    return out


def closest(left, right):
    best = None
    for key in sorted(left.keys() & right.keys()):
        for i, a in left[key]:
            for j, b in right[key]:
                # Give the short trace absolute origin 0, then choose the other
                # origin to align the final position of pointer 3.
                origin = (a[0] - b[0]) % 68
                gap = distance(i, (origin + j) % 68)
                if best is None or gap < best[0]:
                    best = (gap, i, (origin + j) % 68, origin, a, b)
                    if gap == 0:
                        return best
    return best


def main():
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words and x.startswith("t"))
    m = Last(measured(Discs.drawn()))
    for tie in (3, 4):
        counts = Counter()
        for x in pairs:
            left = possibilities(m, x, tie)
            if not left:
                continue
            right = possibilities(m, "qo" + x, tie)
            if not right:
                continue
            counts["both"] += 1
            hit = closest(left, right)
            if hit:
                counts[hit[0]] += 1
                print(tie, x, *hit[:4], flush=True)
                if x == "tol":
                    print(hit, flush=True)
        print(tie, counts, flush=True)


if __name__ == "__main__":
    main()
