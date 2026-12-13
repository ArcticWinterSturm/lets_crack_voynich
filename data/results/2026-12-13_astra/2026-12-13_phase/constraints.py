"""Combine independent fragments under one global residue-to-disc rule."""

from disc_map import ALL, Discs, Split, blocks, cases, cut, fragments, layout, merge, repeat


def rotate(mask):
    # Rotate assignment bits i to i+1. Re-index by moving bit 16 to bit 0.
    # Transpose a fixed-size bit vector.
    import numpy as np

    a = np.unpackbits(np.frombuffer(mask.to_bytes(16384, "little"), dtype=np.uint8), bitorder="little")
    b = a.reshape(2, -1).T.ravel()
    return int.from_bytes(np.packbits(b, bitorder="little").tobytes(), "little")


def orbit(mask):
    out = mask
    for _ in range(16):
        mask = rotate(mask)
        out |= mask
    return out


def constrain():
    pair = (43, 52)
    r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
    starts = {(s, 0): ALL for s in r.start}
    rows = list(fragments())
    s = next(s for l, s in rows if l == "f108v.40")
    seq = [("".join(s[:2]), 1), (s[2], 3), (s[5], 1), (s[6], 2), ("".join(s[8:]), 1)]
    counts, m = blocks(r, starts, seq)
    print("108", counts, flush=True)
    for w in dict.fromkeys(w for l, w, a, b in cases() if w not in ("or", "dy")):
        good = orbit(merge(repeat(r, starts, w, 3)))
        m &= good
        print(w, good.bit_count(), m.bit_count(), flush=True)
    for l, w, a, b in cases():
        if l not in ("f79v.19", "f86v3.3", "f104v.27"):
            continue
        seq = [("".join(a), 1), (w, 3), ("".join(b), 1)]
        if l == "f86v3.3":
            u = next(s for z, s in rows if z == l)
            seq[-1] = ("".join(u[4:]), 1)
        _, matched = blocks(r, starts, seq)
        m &= orbit(matched)
        print(l, matched.bit_count(), m.bit_count(), flush=True)
    print("modulo rotation", orbit(m).bit_count() // 17)
    if m:
        print("one assignment", format((m & -m).bit_length() - 1, "017b")[::-1])
    return r, orbit(m)


if __name__ == "__main__":
    constrain()
