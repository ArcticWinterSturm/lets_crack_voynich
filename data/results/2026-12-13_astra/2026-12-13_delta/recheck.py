"""Reapply the original order and common-input tests to the three surviving rules."""

import sys
from pathlib import Path

from attested import versions
from generalize import spec
from lex import Lexicon, joint, vocab
from mirror import LINES, Mirror, fragments
from next_latin import constrained
from order_check import Fixed
from phase_order import prepare, run
from survivors import Rule, Split


def main():
    rows = list(fragments())
    s = dict(rows)
    s[LINES[2]] = s[LINES[2]][:5] + ["saiin", "al"]
    selected = [(l, w) for l, w in rows if len("".join(w)) >= 20]
    pool = prepare(selected, 19)
    lex = Lexicon(vocab(), 1)
    for line in Path(sys.argv[2]).read_text().splitlines():
        if not line.startswith("pass rchr "):
            continue
        runs, shift, flip, key = map(int, line.split()[2:])
        assert shift == 52
        rule = spec(key, flip)
        r = Mirror(bool(runs), lambda d, rule=rule: int(rule[d]))
        m = Fixed(r)
        check = Rule(Split(r.rings, (52, 52)), shift, rule)
        assert check.start == m.start
        assert {(s, w, t) for (s, c), opts in m.edges.items() for w, t in opts} == {
            (s, w, t) for (s, c), opts in check.edges.items() for w, t in opts
        }
        assert [bool(m.run(x, m.start)) for x in versions()] == [False, True, True, True]
        _, a = next(iterate := run(sys.argv[1], pool, [(key, m)]))
        assert not list(iterate)
        c = a.sum(axis=1)
        print(
            flip,
            key,
            "original",
            int(c[0]),
            "whole and interior",
            [(round(float(z.mean()), 2), int(sum(z >= c[0]))) for z in (c[1:20], c[20:])],
            flush=True,
        )
        print("triple", sorted(constrained(r, s["f86v3.3"][1:4]))[:8])
        keys = joint(r, s)
        print(
            "aligned",
            [bool(r.trace(s[l])) for l in LINES],
            len(keys),
            "distinct A,C and Latin",
            sum(bool(next(lex.search(q, {}), None)) for q in keys if q[0] != q[2]),
            flush=True,
        )


if __name__ == "__main__":
    main()
