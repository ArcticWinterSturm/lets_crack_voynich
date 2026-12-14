"""One fixed input per q spelling, with different conventions for unvoiced moves."""

import json
import sys
from collections import Counter
from itertools import groupby
from pathlib import Path

from latin_probe import Lexicon, spell, vocab


def reduce_key(k, mode):
    if mode == "literal":
        return k
    if mode == "first":
        return k[1:]
    if mode == "second":
        return k[:1] + k[2:]
    if mode == "penultimate":
        return k[:-2] + k[-1:]
    if mode == "last":
        return k[:-1]
    if mode == "initial":
        return k[1:] if k[0] == k[1] else k
    if mode == "repeat":
        return tuple(x for x, _ in groupby(k))
    raise ValueError(mode)


def fit(lex, d, mode):
    _, base, op, edges, _ = d
    allowed = {(x, y): {(tuple(k), tuple(l)) for k, l in pairs} for x, y, pairs in edges}
    order = ["qokeedy", "qokedy", "qokeey", "qotedy", "qoteedy", "qokN", "qotey", "qolchey", "qokar", "qodykey"]
    choices = {w: list(map(tuple, ks)) for w, ks in op.items()} | {w: [tuple(k)] for w, k in base.items()}
    order.sort(key=lambda w: len(choices[w]))

    def visit(at, fixed, assign):
        if at == len(order):
            return fixed, assign
        w = order[at]
        for k in choices[w]:
            if any(
                (w, y) in allowed and (k, l) not in allowed[w, y] or (y, w) in allowed and (l, k) not in allowed[y, w]
                for y, l in fixed.items()
            ):
                continue
            for m in lex.search([reduce_key(k, mode)], assign):
                result = visit(at + 1, fixed | {w: k}, m)
                if result:
                    return result
        return None

    return visit(0, {}, {})


if __name__ == "__main__":
    data = json.loads((Path(sys.argv[1]) / "joined.json").read_text())
    ref = vocab()
    modes = ["literal", "repeat", "initial", "first", "second", "penultimate", "last"]
    alive = {mode: set(range(len(data))) for mode in modes}
    for threshold in [1, 5, 20, 100]:
        lex = Lexicon(ref, threshold)
        for mode in modes:
            by = Counter()
            sample = None
            for i in sorted(alive[mode]):
                result = fit(lex, data[i], mode)
                if not result:
                    alive[mode].remove(i)
                    continue
                fixed, m = result
                by[tuple(data[i][0])] += 1
                sample = {w: spell(tuple(m[x] for x in reduce_key(k, mode))) for w, k in fixed.items()}
            print(threshold, mode, len(alive[mode]), dict(by), sample, flush=True)
