"""Extend the ten input assignments jointly onto a second set of bridges."""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from join_lex import fit, reduce_key
from joined import compact, corpus, reader
from latin_pairs import matcher
from latin_probe import Lexicon, spell, vocab


def extras(known):
    for loc, _, z in corpus():
        words = [compact(w) for w in z]
        for x, y, z in zip(words, words[1:], words[2:]):
            if x in known and z in known and y not in known and y.startswith("q"):
                yield loc, x, y, z


def extend(d, get, bridges, lex, newlex, words, mode, check, pairs, exhaustive=False):
    _, base, op, edges, _ = d
    allowed = {(x, y): {(tuple(k), tuple(l)) for k, l in pairs} for x, y, pairs in edges}
    order = [
        "qokeedy",
        "qokedy",
        "qokeey",
        "qotedy",
        "qoteedy",
        "qokN",
        "qoteey",
        "qoked",
        "qoeey",
        "qotey",
        "qolchey",
        "qokar",
        "qokey",
        "qoltedy",
        "qodykey",
        "qokody",
    ]
    choices = {w: list(map(tuple, ks)) for w, ks in op.items()} | {w: [tuple(k)] for w, k in base.items()}
    order = [w for w in order if w in choices or w in words]

    def visit(at, fixed, assign):
        if at == len(order):
            yield fixed, assign
            return
        w = order[at]
        if w in choices:
            keys = choices[w]
            book = lex
        else:
            keys = sorted(set.intersection(*(set(get(((x, fixed[x]),), w, ((z, fixed[z]),))) for x, z in bridges[w])))
            book = newlex
        for k in keys:
            if any(
                (w, y) in allowed and (k, l) not in allowed[w, y] or (y, w) in allowed and (l, k) not in allowed[y, w]
                for y, l in fixed.items()
            ):
                continue
            if any(
                (w, y) in pairs and not check(w, k, y, l, True) or (y, w) in pairs and not check(y, l, w, k, True)
                for y, l in fixed.items()
            ):
                continue
            if (w, w) in pairs and not check(w, k, w, k, True):
                continue
            for m in book.search([reduce_key(k, mode)], assign):
                yield from visit(at + 1, fixed | {w: k}, m)

    solutions = visit(0, {}, {})
    return solutions if exhaustive else next(solutions, None)


def main(path):
    data = json.loads((path / "joined.json").read_text())
    samples = list(extras(set(data[0][4])))
    print(*samples, sep="\n", flush=True)
    ref = vocab()
    lex = Lexicon(ref, 5)
    bridges = defaultdict(list)
    for loc, x, y, z in samples:
        bridges[y].append((x, z))
    cp = {pair: reader(*pair) for pair in [(13, 32), (19, 32)]}
    known = set(data[0][4])
    new = set(bridges)
    assert new == {"qoteey", "qoked", "qoeey", "qokey", "qoltedy", "qokody"}
    trials = defaultdict(list)
    fit_loci = {loc for loc, _, _, _ in samples}
    for loc, _, z in corpus():
        if loc in fit_loci:
            continue
        x = compact("".join(z))
        pos = [m.start() for m in re.finditer("q", x)]
        for i, j, k in zip(pos, pos[1:], pos[2:]):
            a, b = x[i:j], x[j:k]
            if {a, b} <= known | new and {a, b} & new:
                trials[a, b].append(loc)
    print("additional pairs", len(trials), "sites", sum(map(len, trials.values())), dict(trials))
    check = {pair: matcher(pair) for pair in cp}
    for mode in ["first", "second"]:
        alive = [i for i, d in enumerate(data) if fit(lex, d, mode)]
        print(mode, "eligible", alive, flush=True)
        for threshold in [5, 1]:
            newlex = Lexicon(ref, threshold)
            sums = Counter()
            for i in alive:
                d = data[i]
                pair = tuple(d[0])
                get = cp[pair]
                for n, words in enumerate([["qoteey"], ["qoteey", "qoked", "qoeey"], list(bridges), list(bridges)]):
                    hit = extend(d, get, bridges, lex, newlex, words, mode, check[pair], trials if n == 3 else {})
                    if not hit:
                        break
                    sums[n] += 1
                    if n >= 2:
                        fixed, m = hit
                        print(
                            "sample",
                            mode,
                            threshold,
                            i,
                            n,
                            {w: spell(tuple(m[x] for x in reduce_key(k, mode))) for w, k in fixed.items()},
                            flush=True,
                        )
                        print(
                            "failures",
                            [
                                (w, t, loc)
                                for (w, t), loc in trials.items()
                                if not check[pair](w, fixed[w], t, fixed[t], True)
                            ],
                        )
                print(mode, threshold, i, n + bool(hit), flush=True)
            print(mode, "minimum", threshold, "passes", *(sums[i] for i in range(4)), flush=True)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
