"""All written q groups with one of the three known forms on both sides."""

import ast
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from echo_data import A, B, C, compact, corpus
from latin_next import Lexicon, reader, spell, vocab


def observations():
    for loc, _, z in corpus():
        words = [compact(w) for w in z]
        for x, y, z in zip(words, words[1:], words[2:]):
            if x in (A, B, C) and z in (A, B, C) and y not in (A, B, C) and y.startswith("q"):
                yield loc, x, y, z


def main():
    directory = Path(sys.argv[1])
    counts = vocab()
    lex = Lexicon(counts, 1)
    records = defaultdict(list)
    for line in (directory / "splitctx").read_text().splitlines():
        if line.startswith("survivor "):
            _, h, g, *_ = line.split()
            records[int(h), int(g)].append(tuple(map(ast.literal_eval, re.findall(r"\([0-9, ]+\)", line))))
    tests = list(observations())
    for test in tests:
        print(*test)
    numbers = Counter()
    assignments = []
    for pair, trials in records.items():
        get = reader(*pair)
        for a, b, c in trials:
            mapping = {A: a, B: b, C: c}
            paths = []
            for loc, left, w, right in tests:
                if w == "qotey":
                    cand = get(((A, a),) * 3, w, ((C, c),) * 2)
                elif w == "qotedy":
                    cand = get(((A, a),), w, ((A, a), (A, a), (C, c)))
                else:
                    cand = get(((left, mapping[left]),), w, ((right, mapping[right]),))
                paths.append(cand)
                numbers["mechanical", loc] += bool(cand)
            numbers["mechanical all"] += all(paths)
            for m in lex.search((a, b, c), {}):

                def solutions(keys, ext):
                    for key in keys:
                        for more in lex.search([key], ext):
                            yield (key, more)

                def joint(indices, ext, sol, paths=paths):
                    if not indices:
                        yield sol, ext
                        return
                    i = indices[0]
                    for key, e in solutions(paths[i], ext):
                        yield from joint(indices[1:], e, sol | {i: key})

                seeds = list(joint([5, 1], m, {}))
                if not seeds:
                    continue
                numbers["two"] += 1
                numbers["extended two"] += len(seeds)
                ok = []
                for i, (loc, _, w, _) in enumerate(tests):
                    if i in (1, 5):
                        continue
                    hit = any(next(solutions(paths[i], more), None) for sol, more in seeds)
                    numbers["one more", loc] += hit
                    if hit:
                        ok.append(i)
                numbers["individually", len(ok)] += 1
                if len(ok) == 5:
                    n = 0
                    for prior, more in seeds:
                        for sol, ext in joint(sorted(ok, key=lambda i: len(paths[i])), more, prior):
                            keys = [a, b, c] + [sol[i] for i in range(len(tests))]
                            assignment = [spell([ext[t] for t in key]) for key in keys]
                            words = [A, B, C] + [w for _, _, w, _ in tests]
                            assignments.append((pair, keys, words, assignment))
                            n += 1
                            if n == 1:
                                print("first joint extension", pair, assignment, flush=True)
                    if n:
                        print("extension count", n)
                        numbers["joint all"] += 1
    print("full solutions", len(assignments))
    (directory / "extensions.json").write_text(json.dumps(assignments))
    print(numbers)


if __name__ == "__main__":
    main()
