"""One globally fixed choice of moving disc per input residue. Copy stays free."""

from collections import defaultdict

from split import Discs, Split, cases, copies, cut, fragments, layout

# Bit j stands for assignment j. Its bit i is 1 iff input i uses disc 4.
ALL = (1 << (1 << 17)) - 1
MASK = {}
for i in range(17):
    m = ALL // ((1 << (1 << i)) + 1)
    MASK[i, 3] = m
    MASK[i, 4] = ALL ^ m


def merge(dp):
    out = 0
    for v in dp.values():
        out |= v
    return out


def feed(r, dp, x, masks=MASK):
    work = [defaultdict(int) for _ in range(len(x) + 1)]
    work[0].update(dp)
    for i, c in enumerate(x):
        for (s, a), mask in work[i].items():
            for w, t, p, delta, k in r.options[s, c]:
                if x.startswith(w, i):
                    keep = mask & masks[(p + a) % 17, k]
                    if keep:
                        work[i + len(w)][t, (a + delta) % 17] |= keep
        work[i].clear()
    return work[-1]


def repeat(r, dp, w, n, masks=MASK):
    out = defaultdict(int)
    starts = {s for s, a in dp}
    for s, t, z in copies(r.walk, w, starts, n):
        r.verify(s, t, z)
        used = {(p % 17, k) for steps in z for p, text, k in steps}
        if len(used) != len({p for p, k in used}):
            continue
        origin = 0
        for steps in z:
            for p, text, k in steps:
                if k == 3:
                    origin = p
        for a in range(17):
            mask = dp.get((s, a), 0)
            if not mask:
                continue
            for p, k in used:
                mask &= masks[(p + a) % 17, k]
            if mask:
                out[t, (a + origin) % 17] |= mask
    return out


def blocks(r, dp, seq, masks=MASK):
    counts = []
    for x, n in seq:
        dp = feed(r, dp, x, masks) if n == 1 else repeat(r, dp, x, n, masks)
        counts.append(merge(dp).bit_count())
    return counts, merge(dp)


def main():
    rows = list(fragments())
    s = next(s for l, s in rows if l == "f108v.40")
    f108 = [("".join(s[:2]), 1), (s[2], 3), (s[5], 1), (s[6], 2), ("".join(s[8:]), 1)]
    u = next(s for l, s in rows if l == "f86v3.3")
    f86 = [(u[0], 1), (u[1], 3), ("".join(u[4:]), 1)]
    for pair in [(43, 52), (46, 52)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
        aligned = {((0, 0), 0): ALL}
        free = {(s, a): ALL for s in r.start for a in range(17)}
        joint = ALL
        for w in dict.fromkeys(w for l, w, a, b in cases() if w not in ("or", "dy")):
            mask = merge(repeat(r, free, w, 3))
            joint &= mask
            print(pair, w, mask.bit_count(), joint.bit_count(), flush=True)
        for label, seq in [("108", f108), ("86", f86)]:
            counts, mask = blocks(r, aligned, seq)
            print(pair, label, counts, "plus triples", (joint & mask).bit_count(), flush=True)
            joint &= mask
        print("all", joint.bit_count(), flush=True)


if __name__ == "__main__":
    main()
