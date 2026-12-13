"""Which loose successes can actually diagnose motion?"""

import sys

from ceiling import Loose
from forbidden import factors
from mirror import Mirror, fragments
from phase_order import run
from split import Split


def main():
    rows = [(l, "".join(s)) for l, s in fragments() if len("".join(s)) >= 20]
    r = Mirror()
    m = Split(r.rings, (52, 52))
    graphs = [("loose", Loose(r.rings)), ("free", m)]
    a, b = [v[0] for label, v in run(sys.argv[1], [[x for l, x in rows]], graphs)]
    assert not (b & ~a).any()
    f = factors(m)
    for (l, x), bad in zip(rows, a & ~b):
        if bad:
            # Search only substrings of these exceptions.
            miss = next(
                (x[i : i + n] for n in range(1, len(x) + 1) for i in range(len(x) - n + 1) if not f(x[i : i + n])), None
            )
            print(l, x, miss, flush=True)
            f.cache_clear()


if __name__ == "__main__":
    main()
