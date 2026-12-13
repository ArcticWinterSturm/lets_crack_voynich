"""Recheck the f77v.7 conflict using the published IT2a / RF1b readings."""

import sys
from collections import Counter, defaultdict
from pathlib import Path

from delta_lines import Difference, Discs, cut, fragments, layout, run
from generalize import compact
from inner import factor
from mirror import Mirror
from order_check import Fixed, Split


def versions():
    rows = dict(reversed(list(fragments())))
    z = "".join(rows["f77v.7"])
    assert z.count("roer") == 1 and z.count("chsshdal") == 1
    one = z.replace("roer", "rchr")
    both = one.replace("chsshdal", "chrshdal")
    return z, one, both, "".join(rows["f17r.4"])


def main():
    z, one, both, other = versions()
    for runs in [True, False]:
        mirror = Mirror(runs)
        for label, m in [("free", Split(mirror.rings, (52, 52))), ("symmetric", Fixed(mirror))]:
            print(runs, label, [bool(m.run(x, m.start)) for x in versions()], flush=True)
    groups = defaultdict(list)
    for line in Path(sys.argv[1]).read_text().splitlines()[1:]:
        runs, shift, flip, key = map(int, line.split()[:4])
        groups[runs, shift, flip].append(key)
    from delta_lines import blocks

    tests = ["f81v.14", "f86v6.2", "f104v.27", "f34r.6", "f83r.53", "f113v.24", "f39v.12", "f84v.6"]
    rows = dict(reversed(list(fragments())))
    counts = Counter()
    for (runs, shift, flip), keys in groups.items():
        r = Difference(layout(Discs.drawn(), cut.UNIT, bool(runs)), shift, flip=flip)
        states = compact(r, keys)

        def whole(x, r=r, states=states):
            return run(r, [(x, 1)], states)[0]

        old = factor(r, states, "oeryche")
        revised = factor(r, states, "chryche")
        b = factor(r, states, "opydm")
        full = whole(other)
        assert not old & b
        extra = [run(r, blocks(rows[l]), states)[0] for l in tests]
        for label, seq in [("ZL", z), ("rchr", one), ("IT2a", both)]:
            v = whole(seq)
            live = v & full
            for l, extra_mask in zip(tests, extra):
                live &= extra_mask
                counts[label, shift, l] += live.bit_count()
            for j, key in enumerate(keys):
                if live >> j & 1:
                    print("pass", label, runs, shift, flip, key)
            for name, bits in [
                ("factor pair", (old if label == "ZL" else revised) & b),
                ("f77v", v),
                ("with opydm", v & b),
                ("both fragments", v & full),
            ]:
                counts[label, shift, name] += bits.bit_count()
    for label in ("ZL", "rchr", "IT2a"):
        for shift in (15, 52):
            print(
                label,
                shift,
                *[counts[label, shift, k] for k in ("factor pair", "f77v", "with opydm", "both fragments", *tests)],
            )


if __name__ == "__main__":
    main()
