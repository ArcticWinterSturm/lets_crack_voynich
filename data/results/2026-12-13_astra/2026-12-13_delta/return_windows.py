"""Find short normalised contexts forcing a return to the same absolute spoke."""

import sys
from collections import Counter, defaultdict
from functools import lru_cache

from orientation import KEYS, PAT, corpus, machine, normal, rotate
from spoke_length import boundary


def pairs():
    for loc, _, parts in corpus():
        x = "".join(parts)
        prev = None
        for m in PAT.finditer(x):
            if prev is not None and "n" not in x[prev.end() : m.start()]:
                yield loc, normal(x[: prev.start()]), prev[0], x[prev.end() : m.end()], normal(x[m.end() :])
            prev = m


def distance(r, ids):
    @lru_cache(1200)
    def paths(x, starts):
        dp = [defaultdict(int) for _ in range(len(x) + 1)]
        for s, b in ids.items():
            if b & starts:
                dp[0][s] = 1
        for i, c in enumerate(x):
            for s, mask in dp[i].items():
                for d, w, t in r.edges.get((s, c), ()):
                    if x.startswith(w, i):
                        dp[i + len(w)][t] |= rotate(mask, d)
        return [(ids[t], v) for t, v in dp[-1].items()]

    return paths


def narrow(read, left):
    out = []
    prev = None
    for i in range(len(left) + 1):
        m = read(left[len(left) - i :])
        if not m:
            break
        if prev is not None:
            assert m & prev == m
        if m != prev:
            out.append((i, m))
        prev = m
    return out


def search(r):
    ids = {s: 1 << i for i, s in enumerate(r.history)}
    left, right = [boundary(r, rev, ids) for rev in (False, True)]
    walk = distance(r, ids)

    def attempt(before, mid, after):
        # The first n ends an emission. The next n ends another.
        ends = narrow(right, after[::-1])
        min_delta = 68
        best = {}
        for i, m in narrow(lambda x: left(x + "aiin"), before):
            possible = walk(mid, m)
            if not possible:
                break
            for j, right_mask in ends:
                choices = 0
                for t, v in possible:
                    if t & right_mask:
                        choices |= v
                if not choices:
                    break
                min_delta = min(min_delta, choices.bit_count())
                for mod in (68, 17):
                    same = sum(1 << z for z in range(0, 68, mod))
                    if not (choices & ~same):
                        window = (i + j, i, j, choices)
                        if mod not in best or window < best[mod]:
                            best[mod] = window
        return min_delta, best

    return attempt


def main():
    data = list(pairs())
    print("pairs", len(data))
    for k in list(map(int, sys.argv[1:])) or KEYS:
        attempt = search(machine(k))
        ctr = Counter()
        for loc, a, w, x, b in data:
            same = x.endswith(w)
            width, found = attempt(a, normal(x), b)
            ctr[same, "all"] += 1
            if width == 1:
                ctr[same, "one possible distance"] += 1
            for mod, v in found.items():
                ctr[same, mod] += 1
                if not same and (mod == 68 or 68 not in found):
                    _, i, j, d = v
                    print(
                        k,
                        mod,
                        loc,
                        a[len(a) - i :] + "[" + w + "]" + x + "|" + b[:j],
                        i,
                        j,
                        sorted(z for z in range(68) if d >> z & 1),
                        flush=True,
                    )
        print(k, ctr, flush=True)


if __name__ == "__main__":
    main()
