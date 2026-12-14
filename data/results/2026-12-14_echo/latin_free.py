"""Reapply the additional closed pairs without using any Latin dictionary."""

import ast
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from echo_data import A, B, C, compact, corpus
from latin_more import observations
from latin_next import reader
from latin_pairs import matcher


def cases():
    targets = {A, B, C} | {w for _, x, w, y in observations()}
    excluded = {
        "f77r.19",
        "f77r.42",
        "f77v.8",
        "f79v.12",
        "f83r.25",
        "f108v.40",
        "f116r.35",
        "f75r.13",
        "f75r.38",
        "f108r.6",
        "f111r.29",
        "f111v.30",
        "f77v.42",
    }
    result = defaultdict(list)
    for loc, _, z in corpus():
        if loc in excluded:
            continue
        text = compact("".join(z))
        pos = [m.start() for m in re.finditer("q", text)]
        for i, j, k in zip(pos, pos[1:], pos[2:]):
            w, t = text[i:j], text[j:k]
            if w in targets and t in targets:
                result[w, t].append(loc)
    return result


def feasible(table, pairs, hit):
    options = {w: set(keys) for w, keys in table.items()}
    for w, t in pairs:
        if w == t:
            options[w] = {k for k in options[w] if hit(w, k, t, k, True)}
    changed = True
    while changed:
        changed = False
        for w, t in pairs:
            if w == t:
                continue
            allowed = {(k, l) for k in options[w] for l in options[t] if hit(w, k, t, l, True)}
            if not allowed:
                return False
            for i, z in enumerate([w, t]):
                kept = {r[i] for r in allowed}
                if kept != options[z]:
                    changed = True
                    options[z] = kept

    def choose(todo, fixed):
        if not todo:
            return True
        w = todo[0]
        for k in options[w]:
            if (
                all((t, w) not in pairs or hit(t, l, w, k, True) for t, l in fixed.items())
                and all((w, t) not in pairs or hit(w, k, t, l, True) for t, l in fixed.items())
                and choose(todo[1:], fixed | {w: k})
            ):
                return True
        return False

    return choose(sorted(options, key=lambda k: len(options[k])), {})


def main():
    directory = Path(sys.argv[1])
    tests = list(observations())
    pairs = cases()
    records = defaultdict(list)
    for line in (directory / "splitctx").read_text().splitlines():
        if line.startswith("survivor "):
            _, h, g, *_ = line.split()
            records[int(h), int(g)].append(tuple(map(ast.literal_eval, re.findall(r"\([0-9, ]+\)", line))))
    sums = Counter()
    for pair, trials in records.items():
        get = reader(*pair)
        hit = matcher(pair)
        for a, b, c in trials:
            mapping = {A: a, B: b, C: c}
            options = {t: [k] for t, k in mapping.items()}
            for loc, left, w, right in tests:
                if w == "qotey":
                    cand = get(((A, a),) * 3, w, ((C, c),) * 2)
                elif w == "qotedy":
                    cand = get(((A, a),), w, ((A, a), (A, a), (C, c)))
                else:
                    cand = get(((left, mapping[left]),), w, ((right, mapping[right]),))
                options[w] = cand
            allok = all(options.values())
            t = any(hit("qoteedy", k, "qoteedy", k, True) for k in options["qoteedy"])
            u = any(hit("qotedy", k, "qotedy", k, True) for k in options["qotedy"])
            both = allok and t and u and feasible(options, pairs, hit)
            sums[allok, t, u, both] += 1
            if both:
                print("passed", pair, a, b, c, flush=True)
    print("complete in seven, qoteedy, qotedy, simultaneous", sums)


if __name__ == "__main__":
    main()
