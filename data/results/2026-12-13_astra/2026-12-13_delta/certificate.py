"""Look for inner contradictions unaffected by fragment boundaries."""

from bottleneck import CASES
from forbidden import factors
from mirror import fragments
from survivors import machines


def main():
    rows = dict(reversed(list(fragments())))
    tests = CASES + ["f34r.6", "f83r.53", "f113v.24", "f17r.4", "f39v.12", "f84v.6"]
    counts = [0] * len(tests)
    possible = set()
    for label, m in machines():
        if isinstance(label, str):
            continue
        f = factors(m)
        for i, l in enumerate(tests):
            x = "".join(rows[l])
            counts[i] += bool(f(x))
            if i >= 4:
                for n in range(1, 11):
                    for j in range(len(x) - n + 1):
                        z = x[j : j + n]
                        if z not in possible and f(z):
                            possible.add(z)
        f.cache_clear()
    for l, n in zip(tests, counts):
        x = "".join(rows[l])
        miss = (
            next(
                (x[j : j + k] for k in range(1, 11) for j in range(len(x) - k + 1) if x[j : j + k] not in possible),
                None,
            )
            if l not in CASES
            else None
        )
        print(l, n, miss)


if __name__ == "__main__":
    main()
