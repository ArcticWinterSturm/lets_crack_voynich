"""One unprinted step at an inter-group boundary. Both pieces must actually be blank."""

import sys
from functools import lru_cache

from coexist import assigned
from shared import KEYS, machine


def probe(r):
    @lru_cache(12000)
    def forward(states, w, required):
        return frozenset(t for s in states for t, z in r.walk(s, w, required))

    @lru_cache(12000)
    def blank(states):
        out = set()
        for state in states:
            for d in range(68):
                (a, b, l), w = r.step((0, *state), d)
                if not w:
                    u = ((b - a) % 68, (l - a) % 68)
                    if u in r.history:
                        out.add((u, d))
        return out

    def test(seq, fixed):
        starts = [frozenset(r.history)]
        for w in seq:
            starts.append(forward(starts[-1], w, fixed.get(w)))
        ways = []
        for i in range(1, len(seq)):
            ds = set()
            for u, d in blank(starts[i]):
                v = frozenset([u])
                for w in seq[i:]:
                    v = forward(v, w, fixed.get(w))
                    if not v:
                        break
                if v:
                    ds.add(d)
            ways.append(sorted(ds))
        return bool(starts[-1]), ways

    return test


def main():
    for model in KEYS:
        r = machine(model)
        fixed = assigned(sys.argv[1], model)
        test = probe(r)
        for text in [
            "qotey qokar chedy",
            "olkeeody qotey qokar chedy",
            "qokal yteey qokar",
            "chedy qokal yteey qokar am",
            "chedy qokal yteey qotar am",
            "deeeese choty qokchy",
        ]:
            words = text.split()
            k = {
                w: fixed[w]
                for w in words
                if w in ("qotey", "qokar", "qokal", "yteey", "choty", "qokchy") and w in fixed
            }
            ok, ways = test(words, k)
            print(model, text, ok, ways, flush=True)


if __name__ == "__main__":
    main()
