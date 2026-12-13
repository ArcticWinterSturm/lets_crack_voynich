"""Reconstruct one complete witness for each line, then replay on absolute pointers."""

from opposite_local import Discs, Split, cut, fragments, layout
from seam_tie import tied


def witness(reader, row, fixed):
    # histories file one witness per relative state and ring-3 residue.
    states = {(s, k): (s, k, (), k) for s in reader.start for k in range(17)}
    for word in row:
        after = {}
        required = fixed.get(word)
        for (s, _), (start, anchor, trace, k) in states.items():
            for path, t, a in reader.walk(s, word, k, required):
                if (t, a % 17) not in after:
                    after[t, a % 17] = (start, anchor, trace + (path,), a)
        assert after, word
        states = after
    return next(iter(states.values()))[:3]


def replay(rings, start, anchor, trace, words):
    a = anchor
    b = (a + start[0]) % 68
    l = (a + start[1]) % 68
    assert len(trace) == len(words)
    vals = {}
    for word, path in zip(words, trace):
        chunks = []
        inputs = []
        for p, w, k in path:
            head = rings[1][(p - l) % 68][0]
            tail = rings[k][(p - (a if k == 3 else b)) % 68][int(bool(head))]
            assert head + tail == w and w and "@" not in w
            chunks.append(w)
            inputs.append(p % 17)
            if k == 3:
                a = p
            else:
                b = p
            l = (p + 52) % 68
        assert "".join(chunks) == word
        assert vals.setdefault(word, tuple(inputs)) == tuple(inputs)
    return vals


def main():
    book = {loc: w for loc, w in fragments() if loc in {f"f83r.{i}" for i in [1, 2, 3, 4, 6]}}
    rings = layout(Discs.drawn(), cut.UNIT, False)
    r = Split(rings, (52, 52))
    fixed = tied(r, book, False)
    assert fixed["qokaiin"] == fixed["qekaiin"]
    common = {}
    for loc, words in sorted(book.items()):
        s, off, trace = witness(r, words, fixed)
        vals = replay(rings, s, off, trace, words)
        print(loc, "initial 3,4,1", off, (off + s[0]) % 68, (off + s[1]) % 68)
        for word, path in zip(words, trace):
            v = vals[word]
            assert common.setdefault(word, v) == v
            if word in fixed:
                assert fixed[word] == v
            print(word, ",".join(map(str, v)), " ".join(f"{p}/{k}/{w}" for p, w, k in path))
    print("verified", len(book), sum(map(len, book.values())), len(common))


if __name__ == "__main__":
    main()
