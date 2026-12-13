"""Which offsets can read these fragments if the moving ring is always free?"""

from collections import Counter

from forbidden import factors
from mirror import Mirror, fragments
from split import Split


def main():
    rows = [(l.split(".")[0], "".join(s)) for l, s in fragments()]
    tests = ["pam", "yram", "oeryche", "opydm", "lchekeychetey"]
    for x in tests:
        print(x, sorted({l for l, s in rows if x in s}))
    counts = Counter(
        x for l, x in {(l, s[i : i + n]) for l, s in rows for n in range(2, 5) for i in range(len(s) - n + 1)}
    )
    for runs in [True, False]:
        rings = Mirror(runs).rings
        for shift in [3, 11, 15, 32, 37, 52, 65]:
            f = factors(Split(rings, (shift, shift)))
            base = factors(Split(rings, (52, 52)))
            print(
                runs,
                shift,
                [int(bool(f(x))) for x in tests],
                [(x, n) for x, n in counts.most_common() if n >= 5 and not f(x) and base(x)][:6],
                flush=True,
            )
            f.cache_clear()
            base.cache_clear()


if __name__ == "__main__":
    main()
