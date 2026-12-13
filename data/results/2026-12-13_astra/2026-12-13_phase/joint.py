"""Look for exactly the same input on qokeedy and qokeey in f108v.40."""

from collections import Counter

from split import Discs, Split, copies, cut, fragments, layout


def point(steps):
    return tuple(p % 17 for p, w, k in steps)


def shape(key):
    return tuple((p - key[0]) % 17 for p in key)


def main():
    words = next(s for l, s in fragments() if l == "f108v.40")
    for pair in [(43, 52), (46, 52)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
        starts = r.run("".join(words[:2]), [(0, 0)])
        suffix = "".join(words[8:])
        right = [(s, t, z) for s, t, z in copies(r.walk, words[6], r.start, 2) if r.run(suffix, [t])]
        counts = Counter()
        for s, t, series in copies(r.walk, words[2], r.start, 3):
            key = point(series[0])
            anchored = s in starts
            if not any(shape(point(z[0])) == shape(key) for u, v, z in right):
                continue
            offset = 0
            for steps in series:
                for p, w, k in steps:
                    if k == 3:
                        offset = p
            for bridge, u, origin in r.walk(t, words[5], offset):
                for entry, end, z in right:
                    if u != entry:
                        continue
                    other = tuple((p + origin) % 17 for p in point(z[0]))
                    if shape(other) != shape(key):
                        continue
                    counts[anchored, (other[0] - key[0]) % 17] += 1
                    if other == key and counts[anchored, 0] == 1:
                        print("hit", pair, anchored, s, key, series, bridge, origin, z)
        print(pair, counts)


if __name__ == "__main__":
    main()
