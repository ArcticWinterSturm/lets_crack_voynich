"""Can both sheeal tokens use the same input between their immediate neighbours?"""

from generalize import spec
from mirror import Mirror, fragments


def possible(r, words, aligned):
    a, b, c = words
    states = [(0, 0)] if aligned else r.history
    before = {t for s in states for t, _ in r.walk(s, a)}
    return {tuple(d % 17 for d in path) for s in before for t, path in r.walk(s, b) if r.walk(t, c)}


def main():
    pairs = [(l, s[i - 1 : i + 2]) for l, s in fragments() for i, w in enumerate(s) if w == "sheeal"]
    print(pairs)
    assert [l for l, _ in pairs] == ["f82r.25", "f108v.40"]
    for flip, key in [(10, 3272), (10, 3528), (2, 35272)]:
        rule = spec(key, flip)
        r = Mirror(False, lambda d, rule=rule: int(rule[d]))
        left = possible(r, pairs[0][1], False)
        right = possible(r, pairs[1][1], True)
        print(key, len(left), len(right), len(left & right), sorted(left & right)[:3])


if __name__ == "__main__":
    main()
