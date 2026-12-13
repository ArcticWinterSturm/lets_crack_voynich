"""One-character alternatives within the rare group, scored on the entire fragment."""

import sys

from mirror import Mirror, fragments
from order_check import Fixed
from phase_order import run
from read_error import variants
from split import Split


def main():
    s = dict(fragments())["f77v.7"]
    assert s[3] == "roer"
    r = Mirror()
    m = Split(r.rings, (52, 52))
    alphabet = sorted({c for edges in m.edges.values() for word, _ in edges for c in word})
    choices = ["roer"] + sorted(variants("roer", alphabet))
    texts = ["".join(s[:3] + [w] + s[4:]) for w in choices]
    for label, v in run(sys.argv[1], [texts], [("free", m), ("fixed", Fixed(r))]):
        ok = [w for w, a in zip(choices, v[0]) if a]
        print(label, len(choices), len(ok), [w for w in ok if len(w) == 3], ok[:10])
        assert not v[0, 0]


if __name__ == "__main__":
    main()
