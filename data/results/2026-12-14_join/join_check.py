"""Recount independently and replay one witness per base on the absolute reader."""

import json
import subprocess
import sys
from collections import Counter
from itertools import product
from math import prod
from pathlib import Path

from echo_data import A, B, C
from joined import spans
from latin_free import cases
from latin_more import observations


def recount(op, edges):
    # Separate isolated variables. Enumerate the Cartesian product over the
    # variables actually restricted by a binary constraint.
    active = []
    for x, y, allowed in edges:
        table = {(tuple(a), tuple(b)) for a, b in allowed}
        if not all((tuple(a), tuple(b)) in table for a, b in product(op[x], op[y])):
            active.append((x, y, table))
    used = sorted({w for x, y, t in active for w in [x, y]})
    n = 0
    for ks in product(*(op[w] for w in used)):
        k = dict(zip(used, map(tuple, ks)))
        n += all((k[x], k[y]) in t for x, y, t in active)
    return n * prod(len(op[w]) for w in op if w not in used)


def main(path):
    data = json.loads((path / "joined.json").read_text())
    samples = list(spans(set(data[0][4])))
    extra = [(a, b, c) for loc, a, b, c in observations() if b not in ("qotey", "qotedy")]
    extra.extend([(A, A, A, "qotey", C, C), (A, "qotedy", A, A, C), (C, C, A), (A, A, B, B, A)])
    pairs = list(cases())
    print("count by direct product", sum(recount(d[2], d[3]) for d in data))
    table = (path / "unit00").read_text()
    reachable = set()
    for i, l in enumerate(table.splitlines()):
        a, b = l.split()
        reachable.update(a)
        if i >= 68:
            reachable.update(b)
        if "i" in l:
            print("i in table at", i + 1, a, b)
    print("i available", "i" in reachable)
    queries = []
    flags = []
    for (h, g), base, op, edges, witness in data:
        assert all(witness[w] == base[w] for w in base)
        assert all(witness[w] in vs for w, vs in op.items())
        assert all([witness[x], witness[y]] in allowed for x, y, allowed in edges)
        key = {w: "".join(chr(65 + i) for i in k) for w, k in witness.items()}
        for label, seq in (
            [("fit", z) for z in extra]
            + [("pair", z + ("q",)) for z in pairs]
            + [("span", z + ("q",)) for loc, z in samples]
        ):
            queries.append(f"{h} {g} {len(seq)} " + " ".join(w + " " + key.get(w, "-") for w in seq))
            flags.append((label, int("i" not in "".join(seq))))
    result = subprocess.check_output([path / "verify_echo"], input=table + "\n".join(queries) + "\n", text=True)
    hits = list(map(int, result.splitlines()))
    assert hits == [i for label, i in flags]
    print("absolute replays", len(hits), Counter(flags))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
