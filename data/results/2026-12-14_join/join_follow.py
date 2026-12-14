"""Enumerate the surviving second-position assignments and test another bridge."""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from join_extra import extend, extras
from join_lex import reduce_key
from joined import compact, corpus, reader
from latin_pairs import matcher
from latin_probe import Lexicon, spell, vocab


def main(path):
    data = json.loads((path / "joined.json").read_text())
    d = data[13]
    print("seed", 13, "offsets", d[0])
    samples = list(extras(set(d[4])))
    bridges = defaultdict(list)
    for loc, x, y, z in samples:
        bridges[y].append((x, z))
    known = set(d[4]) | set(bridges)
    trials = defaultdict(list)
    for loc, _, z in corpus():
        if loc in {l for l, x, w, y in samples}:
            continue
        x = compact("".join(z))
        pos = [m.start() for m in re.finditer("q", x)]
        for i, j, k in zip(pos, pos[1:], pos[2:]):
            a, b = x[i:j], x[j:k]
            if {a, b} <= known and {a, b} & set(bridges):
                trials[a, b].append(loc)
    nexts = list(extras(known))
    print("next", nexts)
    assert len(nexts) == 1
    loc, x, y, z = nexts[0]
    get = reader(*d[0])
    check = matcher(tuple(d[0]))
    ref = vocab()
    lex = Lexicon(ref, 5)
    full = Lexicon(ref, 1)
    counts = Counter()
    words = defaultdict(set)
    choices = Counter()
    keys = Counter()
    assignments = []
    labels = set()
    for fixed, m in extend(d, get, bridges, lex, lex, list(bridges), "second", check, trials, True):
        counts["solutions"] += 1
        for w, k in fixed.items():
            words[w].add(spell(tuple(m[t] for t in reduce_key(k, "second"))))
        labels.add(tuple(spell(tuple(m[t] for t in reduce_key(k, "second"))) for k in fixed.values()))
        keys[tuple(sorted(m.items()))] += 1
        assignments.append((fixed, m))
        opts = get(((x, fixed[x]),), y, ((z, fixed[z]),))
        choices[len(opts)] += 1
        for tag, book in [("all", full), ("five", lex)]:
            valid = {
                spell(tuple(p[t] for t in reduce_key(k, "second")))
                for k in opts
                for p in book.search([reduce_key(k, "second")], m)
            }
            if valid:
                counts[tag] += 1
                words[y].update(valid)
    print("counts", counts, "possible next inputs", choices)
    print("distinct partial keys", len(keys), "sizes", Counter(len(k) for k in keys))
    print("distinct input tables", len({tuple(f.items()) for f, m in assignments}), "folded word tables", len(labels))
    shared = set.intersection(*(set(k) for k in keys))
    print("shared", [(i, spell([v])) for i, v in sorted(shared)])
    print("next word counts", [(spell(w), c) for w, c in ref.items() if spell(w) in words[y]])
    print("next above threshold", counts["five"])
    (path / "sixteen.json").write_text(json.dumps(assignments))
    for w, v in words.items():
        print(w, len(v), sorted(v)[:20])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
