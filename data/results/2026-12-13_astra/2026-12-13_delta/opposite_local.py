"""Look for short recurrent obstructions to the compulsory opposite copy."""

import sys
from collections import defaultdict

from flow_data import compact
from forbidden import factors
from opposite_line import Constrained, Discs, Split, cut, fragments, layout


def sample():
    cases = defaultdict(set)
    for loc, parts in fragments():
        x = compact("".join(parts))
        for i in range(len(x)):
            for j in range(i + 2, min(len(x), i + 7) + 1):
                cases[x[i:j]].add(loc.split(".")[0])
    return {x: len(v) for x, v in cases.items() if len(v) >= 10}


def valid(r, h, mode, cases):
    rule = Constrained(r, h, mode)
    for k, v in rule.edges.items():
        rule.edges[k] = [(compact(w), t) for w, t in v]
    f = factors(rule)
    allowed = {x for x in cases if f(x)}
    f.cache_clear()
    return allowed


def main():
    cases = sample()
    print("candidates", len(cases), flush=True)
    for h in list(map(int, sys.argv[1:])) or [15, 32, 52, 8]:
        for atom, runs in [(cut.UNIT, False), (cut.UNIT, True), (cut.SIGN, True)]:
            r = Split(layout(Discs.drawn(), atom, runs), (h, h))
            legal = valid(r, h, "free", cases)
            opp = valid(r, h, "opposite", legal)
            miss = legal - opp
            minimal = {
                x
                for x in miss
                if not any(x[i:j] in miss for i in range(len(x)) for j in range(i + 2, len(x) + 1) if j - i < len(x))
            }
            print(
                h,
                atom,
                runs,
                len(legal),
                len(miss),
                sorted([(cases[x], x) for x in minimal], reverse=True)[:12],
                flush=True,
            )


if __name__ == "__main__":
    main()
