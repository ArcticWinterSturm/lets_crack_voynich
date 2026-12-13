"""Fixed disc-selection tables indexed by relative pointer positions."""

from collections import defaultdict

from both import copies
from disc_map import ALL, MASK, merge
from phase_order import Discs, cut, fragments, layout
from split import Split


def selector(which, g, l, p):
    if which == "outer":
        return (p - l) % 17
    if which == "inner3":
        return p % 17
    if which == "inner4":
        return (p - g) % 17
    if which == "gap":
        return g % 17
    if which == "sectors":
        return 4 * ((p % 68) // 17) + ((p - g) % 68) // 17
    if which == "outer_sectors":
        return 4 * ((p - l) % 68 // 17) + ((p - g) % 68) // 17
    if which == "nearer":
        return int(min(p % 68, -p % 68) < min((p - g) % 68, (g - p) % 68))
    raise ValueError(which)


def feed(r, dp, x, which):
    work = [defaultdict(int) for _ in range(len(x) + 1)]
    work[0].update(dp)
    for i, c in enumerate(x):
        for s, mask in work[i].items():
            for w, t, p, _, k in r.options[s, c]:
                if x.startswith(w, i):
                    keep = mask & MASK[selector(which, *s, p), k]
                    if keep:
                        work[i + len(w)][t] |= keep
    return work[-1]


def repeat(r, dp, w, n, which):
    out = defaultdict(int)
    for s, t, z in copies(r.walk, w, dp, n):
        mask = dp[s]
        a, b, l = 0, *s
        for steps in z:
            for p, text, k in steps:
                mask &= MASK[selector(which, (b - a) % 68, (l - a) % 68, (p - a) % 68), k]
                if k == 3:
                    a = p
                else:
                    b = p
                l = (p + r.offsets[k - 3]) % 68
        if mask:
            out[t] |= mask
    return out


def main():
    rows = list(fragments())
    s = next(s for l, s in rows if l == "f108v.40")
    f108 = [("".join(s[:2]), 1), (s[2], 3), (s[5], 1), (s[6], 2), ("".join(s[8:]), 1)]
    words = [
        ("qokedy", 3),
        ("chol", 3),
        ("qokeedy", 3),
        ("ytaiin", 3),
        ("okaiin", 3),
        ("sheol", 3),
        ("qokeey", 2),
        ("qokchy", 2),
    ]
    for pair in [(43, 52), (46, 52)]:
        r = Split(layout(Discs.drawn(), cut.UNIT, True), pair)
        for which in ["outer", "inner3", "inner4", "gap", "sectors", "outer_sectors"]:
            joint = ALL
            counts = []
            for w, n in words:
                masks = repeat(r, dict.fromkeys(r.start, joint), w, n, which)
                joint = merge(masks)
                counts.append(joint.bit_count() // (2 if "sectors" in which else 1))
                if not joint:
                    break
            dp = dict.fromkeys(r.start, joint)
            for x, n in f108:
                if not joint:
                    break
                dp = feed(r, dp, x, which) if n == 1 else repeat(r, dp, x, n, which)
                joint = merge(dp)
            print(pair, which, counts, joint.bit_count() // (2 if "sectors" in which else 1), flush=True)


if __name__ == "__main__":
    main()
