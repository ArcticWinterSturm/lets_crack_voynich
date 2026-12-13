"""Reconstruct an entire line and replay with absolute indices."""

from both import check
from cuts import fragments
from same_input import Discs, Quarter, cut, layout, paths


def render(shift):
    words = next(s for l, s in fragments() if l == "f108v.40")
    rings = layout(Discs.drawn(), cut.SIGN, True)
    pairs = check(shift, rings, words)[2]

    def same(block, index):
        return len({tuple(step[index] for step in seq) for seq in block[2]}) == 1

    assert not any(same(x, 0) and same(y, 0) for x, y in pairs)
    triple, double = next((x, y) for x, y in pairs if same(x, 2) and same(y, 2))
    r = Quarter(rings, shift, False, "either")
    walk = paths(rings, shift, "either", r.start, "".join(words))

    def connect(starts, x, end=None):
        return next((s, path) for s in sorted(starts) for path, t, _ in walk(s, x) if end is None or t == end)

    start, prefix = connect(r.start, "".join(words[:2]), triple[0])
    _, bridge = connect([triple[1]], words[5], double[0])
    _, suffix = connect([double[1]], "".join(words[8:]))
    a, b, l = 0, *start
    text = ""
    print("shift", shift, "start", a, b, l)
    for block in [(prefix,), triple[2], (bridge,), double[2], (suffix,)]:
        origin = a
        keys = []
        for steps in block:
            key = []
            for rel, w, k in steps:
                p = (rel + origin) % 68
                first = rings[1][(p - l) % 68][0]
                second = rings[k][(p - (a if k == 3 else b)) % 68][int(bool(first))]
                assert first + second == w
                text += w
                key.append(p % 17)
                if k == 3:
                    a = p
                else:
                    b = p
                l = (p + shift) % 68
            keys.append(tuple(key))
        assert len(set(keys)) == 1
        print(len(keys), keys[0], "".join(str(k) for _, _, k in block[0]))
    assert text == "".join(words)


if __name__ == "__main__":
    for shift in (15, 32):
        render(shift)
