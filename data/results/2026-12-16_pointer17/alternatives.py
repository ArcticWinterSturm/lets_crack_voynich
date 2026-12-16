"""Post hoc. Exact and single-event checks across all listed text alternatives."""
import sys
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np
from box import sources
from box.sources import CANON
from gaps import TOK, Q, extract, matrix, save
from linear import directions, eliminate


def counts(word, mode):
    if mode == "canon":
        return Counter(u[0][0] for u in CANON.units(word))
    assert "".join(TOK.findall(word)) == word
    return Counter(TOK.findall(word))


def alternatives(gaps, mode):
    data = {pg: next(iter(sources.pages("remotefox", only=frozenset([pg])))).lines()
            for pg in ("f49v", "f76r", "f66r")}
    names, default = matrix(gaps, mode)
    changes = []
    for i, g in enumerate(gaps):
        for line in data[g.page][g.left-1:g.right-1]:
            for word in line:
                assert CANON.units(word.written) == word.units
                if len(word.variants) < 2:
                    continue
                assert word.variants[0] == word.written
                base = counts(word.written, mode)
                options = []
                for v in word.variants:
                    diff = counts(v, mode)
                    diff.subtract(base)
                    options.append((v, diff))
                    names.extend(k for k in diff if k not in names)
                changes.append((i, options))
    a = np.pad(default, ((0, 0), (0, len(names)-default.shape[1])))
    diffs = [[(i, v, np.array([diff[k] for k in names])) for v, diff in options] for i, options in changes]
    assert len(diffs) == 12
    return names, a, diffs


def search(mode, gaps):
    names, a, diffs = alternatives(gaps, mode)
    b = np.array([g.delta for g in gaps])
    keys, d = directions(gaps)
    for choices in product(*diffs):
        v = a.copy()
        for i, _, change in choices:
            v[i] += change
        _, t, pivots = eliminate(v)
        h = t[len(pivots):]
        residual = h@b % Q
        locations = []
        if not residual.any():
            distance = "0"
            event = np.zeros_like(b)
        else:
            columns = h@d % Q
            # A single edit can cancel a nonzero residual iff a syndrome
            # column is a nonzero multiple of it. One pivot fixes the scale.
            j = np.flatnonzero(residual)[0]
            eligible = (columns[j] != 0) & np.all(
                (columns*residual[j]-np.outer(residual, columns[j])) % Q == 0, axis=0)
            for k in np.flatnonzero(eligible):
                value = int(residual[j])*pow(int(columns[j, k]), -1, Q) % Q
                event = d[:, k]*value
                locations.append(f"{keys[k]}={value}")
            distance = "1" if locations else ">1"
        if distance != ">1":
            x = np.zeros(len(names), dtype=np.int64)
            x[pivots] = (t[:len(pivots)]@(b-event)) % Q
            assert np.array_equal((v@x + event) % Q, b)
        yield {"mode": mode, "readings": " ".join(w for _, w, _ in choices),
               "rank": len(pivots), "distance": distance, "possible_events": " ".join(locations)}


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(exist_ok=True, parents=True)
    gaps = extract()
    records = []
    for mode in ("canon", "eva"):
        rows = list(search(mode, gaps))
        assert len(rows) == 6144
        totals = Counter((r["rank"], r["distance"]) for r in rows)
        print(mode, dict(totals), flush=True)
        records.extend(rows)
    save(root/"alternatives.tsv", records)
