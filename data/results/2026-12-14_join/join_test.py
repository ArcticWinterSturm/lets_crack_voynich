"""Reapply each fixed input table to longer spans, and separately to written pairs."""

import itertools
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from joined import compact, corpus, machine, spans
from latin_pairs import matcher


def main(path):
    assignments = json.loads((path / "sixteen.json").read_text())
    unique = {tuple((w, tuple(k)) for w, k in f.items()) for f, m in assignments}
    known = set(assignments[0][0])
    run = machine((13, 32))
    blocks = list(spans(known))
    good = [(loc, z) for loc, z in blocks if run(z, ())]
    print("closed spans", len(blocks), "eligible", len(good), flush=True)
    by = Counter()
    fail = Counter()
    for entry in sorted(unique):
        failed = 0
        for loc, z in good:
            if not run(z, tuple((w, k) for w, k in entry if w in z)):
                failed += 1
                fail[loc, z] += 1
        by[failed] += 1
    print("closed failed sites per input table", by, flush=True)
    for (loc, z), n in fail.most_common(10):
        print(n, loc, *z)
    pairs = defaultdict(list)
    for loc, _, z in corpus():
        ws = [compact(w) for w in z]
        for x, y in itertools.pairwise(ws):
            if x in known and y in known:
                pairs[x, y].append(loc)
    hit = matcher((13, 32))
    print("written pair types", len(pairs), "sites", sum(map(len, pairs.values())), flush=True)
    by = Counter()
    fail = Counter()
    for entry in sorted(unique):
        failed = 0
        keys = dict(entry)
        for (x, y), locs in pairs.items():
            if not hit(x, keys[x], y, keys[y], False):
                failed += len(locs)
                fail[x, y] += 1
        by[failed] += 1
    print("written failed sites per input table", by, flush=True)
    for (x, y), n in fail.most_common(10):
        print(n, x, y, *pairs[x, y])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
