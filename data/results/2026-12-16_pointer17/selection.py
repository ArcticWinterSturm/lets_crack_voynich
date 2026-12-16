"""Post hoc. Give control columns the same 6,144 reading choices as the observation."""
import sys
from itertools import product
from pathlib import Path

import numpy as np
from alternatives import alternatives
from audit import margins
from gaps import Q, extract, save
from linear import directions, eliminate
from run import shuffle


def keys(v):
    """Normalise each nonzero column to first nonzero entry one and pack base 17."""
    assert len(v) == 5
    first = np.argmax(v != 0, axis=0)
    inverse = np.array([0]+[pow(i, -1, Q) for i in range(1, Q)])
    scale = inverse[v[first, np.arange(v.shape[1])]]
    return (Q**np.arange(5)) @ ((v*scale) % Q)


def run(root):
    gaps = extract()
    _, a, diffs = alternatives(gaps, "canon")
    _, d = directions(gaps)
    uniform, page = margins(gaps, np.random.default_rng(54804))
    control = np.column_stack(([g.delta for g in gaps], uniform, page, np.array(shuffle(gaps, 54801)).T))
    exact = np.zeros(control.shape[1], dtype=int)
    near = exact.copy()
    observed = []
    for choices in product(*diffs):
        v = a.copy()
        for i, _, change in choices:
            v[i] += change
        _, t, pivots = eliminate(v)
        h = t[len(pivots):]
        assert len(h) == 5
        syndrome = keys(h@control % Q)
        event = keys(h@d % Q)
        # Sorted lookup avoids a dense table of 17**5 residues for each matrix.
        valid = np.unique(np.append(event, [0, Q**5]))
        match = valid[np.searchsorted(valid, syndrome)] == syndrome
        exact += syndrome == 0
        near += match
        if match[0]:
            observed.append(" ".join(w for _, w, _ in choices))
    with Path(__file__).with_name("one_event.tsv").open() as stream:
        assert observed == [r.split("\t")[1] for r in list(stream)[1:]]
    assert exact[0] == 0 and near[0] == 5
    out = []
    for name, section in [("real", slice(0, 1)), ("uniform", slice(1, 1001)),
                          ("page", slice(1001, 2001)), ("run", slice(2001, None))]:
        a, b = exact[section], near[section]
        print(name, len(a), "any exact", int(sum(a > 0)), "any within one", int(sum(b > 0)),
              "at least five", int(sum(b >= 5)), "median", float(np.median(b)))
        out.extend({"sample": name, "index": j, "exact": x, "within_1": y}
                   for j, (x, y) in enumerate(zip(a, b, strict=True)))
    save(root/"selection.tsv", out)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(exist_ok=True, parents=True)
    run(target)
