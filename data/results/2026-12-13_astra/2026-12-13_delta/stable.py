"""Common unique keys under three rules. Test corpus coverage and Latin lookup."""

import sys
from collections import defaultdict
from pathlib import Path

from latin_probe import Lexicon, spell, vocab
from shared import KEYS, machine, sets


def stable(path):
    d = defaultdict(list)
    for row in Path(path).read_text().splitlines():
        _key, w, _f, n, _p, u, _z, _a, _b, m = row.split()
        if int(u) == 1:
            d[w].append((int(n), tuple(map(int, m.split(",")))))
    return sorted(
        [(min(n for n, m in x), w, x[0][1]) for w, x in d.items() if len(x) == 3 and len({m for n, m in x}) == 1],
        reverse=True,
    )


def main():
    fixed = stable(sys.argv[1])
    print(len(fixed), sum(n >= 10 for n, w, k in fixed))
    lex = Lexicon(vocab(), 1)
    readers = [sets(machine(key))[1] for key in KEYS]
    for n, w, k in fixed:
        if n < 10:
            continue
        print(
            n,
            w,
            k,
            [len({z for a, b, d, z in paths(w)}) for paths in readers],
            len(lex.by[lex.options(k, {})[0]]),
            flush=True,
        )
    family = [(w, k) for n, w, k in fixed if n >= 10 and set(k) <= {0, 3, 7, 11, 13, 14}]
    a, b = dict(family)["ykeey"], dict(family)["yteey"]
    print("individual", [spell(tuple(m[i] for i in a)) for m in lex.search([a], {})])
    print("joint", sum(1 for _ in lex.search([a, b], {})))
    print("family", family, flush=True)
    for n in range(len(family), 1, -1):
        keys = [k for w, k in family[:n]]
        hit = next(lex.search(keys, {}), None)
        print(n, family[n - 1][0], bool(hit), flush=True)
        if hit:
            print([spell(tuple(hit[i] for i in k)) for k in keys])
            break


if __name__ == "__main__":
    main()
