"""Look for short recurrent factors forcing opposite offsets independent of the disc rule."""

from collections import Counter

from forbidden import factors
from mirror import Mirror, fragments
from split import Split


def main():
    rows = [(l.split(".")[0], "".join(s)) for l, s in fragments()]
    for n in range(3, 9):
        counts = Counter(x for l, x in {(l, s[i : i + n]) for l, s in rows for i in range(len(s) - n + 1)})
        tests = {x for x, c in counts.items() if c >= 3}
        accept = {}
        for shift in (15, 52):
            good = set()
            for runs in [True, False]:
                f = factors(Split(Mirror(runs).rings, (shift, shift)))
                good.update(x for x in tests - good if f(x))
                f.cache_clear()
            accept[shift] = good
        print(
            n,
            len(tests),
            *[
                sorted(((counts[x], x) for x in accept[a] - accept[b]), reverse=True)[:6]
                for a, b in [(15, 52), (52, 15)]
            ],
            flush=True,
        )


if __name__ == "__main__":
    main()
