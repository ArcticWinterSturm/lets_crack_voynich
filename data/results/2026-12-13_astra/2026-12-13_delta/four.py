"""Fix one ring for each physical copy of difference 12, share all other settings."""

from delta_lines import ALL, TRAIN, Difference, Discs, blocks, cut, fragments, layout, merge, run


def sweep(runs):
    rows = dict(fragments())
    rings = layout(Discs.drawn(), cut.UNIT, runs)
    lnames = ["f86v3.3", "f108v.40", "f75r.38", "f77r.42", "f77r.29"]
    for extra in range(16):
        r = Difference(rings, 15, extra)
        m = ALL
        counts = []
        for l in lnames:
            if m:
                m = run(r, blocks(rows[l]), dict.fromkeys(r.start, m))[0]
            counts.append(m.bit_count() // 2)
        for w in TRAIN:
            if m:
                m &= merge(r.repeat(w, 2 if w in TRAIN[-2:] else 3))
            counts.append(m.bit_count() // 2)
        print(int(runs), "".join(str(3 + (extra >> j & 1)) for j in range(4)), *counts, flush=True)


if __name__ == "__main__":
    sweep(True)
    sweep(False)
