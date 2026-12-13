"""One sequence of input residues. Two surface readings. Replay the entire f108v.40 from alignment."""

from split import Discs, Split, copies, cut, fragments, layout


def prefix(r):
    start = (0, 0)
    by_state = {}
    size = len(r.run("daiinsheeal", [start]))
    for steps, t, a in r.walk(start, "daiinsheeal"):
        by_state.setdefault(t, steps)
        if len(by_state) == size:
            break
    for s, t, series in copies(r.walk, "qokeedy", by_state, 3):
        for bridge, u, _ in r.walk(t, "qotey"):
            if u == (2, 54):
                return [by_state[s], sum(series, ()), bridge]
    raise AssertionError("no prefix")


def emit(r, state, steps):
    a, b, l = state
    out = []
    for p, k in steps:
        x = r.rings[1][(p - l) % 68][0]
        y = r.rings[k][(p - (a if k == 3 else b)) % 68][int(bool(x))]
        assert (x + y) and "@" not in x + y
        out.append(x + y)
        if k == 3:
            a = p
        else:
            b = p
        l = (p + r.offsets[k - 3]) % 68
    return (a, b, l), out


def append(r, state, blocks):
    moves = []
    text = []
    for z in blocks:
        steps = [((state[0] + p) % 68, k) for p, w, k in z]
        state, actual = emit(r, state, steps)
        assert actual == [w for p, w, k in z]
        text.extend(actual)
        moves.extend(steps)
    return state, moves, "".join(text)


def example():
    r = Split(layout(Discs.drawn(), cut.UNIT, True), (43, 52))
    state, pre, head = append(r, (0, 0, 0), prefix(r))
    origin = state[0]
    assert state == (origin, (origin + 2) % 68, (origin + 54) % 68)
    short = [(38, 3), (29, 4), (22, 3), (40, 4), (2, 4)]
    long = short[:-1] + [(19, 4)]
    after = [(16, 4), (47, 4), (58, 4), (37, 4)]
    tail = next(r.walk((15, 67), "qotaiin"))[0]
    words = next(s for l, s in fragments() if l == "f108v.40")
    outputs = []
    for version in [short, long]:
        middle = [((p + origin) % 68, k) for p, k in short + version + after]
        state2, parts = emit(r, state, middle)
        end, post, foot = append(r, state2, [tail])
        text = head + "".join(parts) + foot
        expected = words[:]
        if version == long:
            expected[7] = "qokeedy"
        assert text == "".join(expected)
        moves = pre + middle + post
        outputs.append((moves, end, text))
    (x, u, _), (y, v, _) = outputs
    assert u == v and len(x) == len(y)
    assert [(p % 17, k) for p, k in x] == [(p % 17, k) for p, k in y]
    assert sum(a != b for a, b in zip(x, y)) == 1
    return outputs


if __name__ == "__main__":
    a, b = example()
    for x, end, text in (a, b):
        print(text, end)
    print(len(a[0]), [(i + 1, x, y) for i, (x, y) in enumerate(zip(a[0], b[0])) if x != y])
