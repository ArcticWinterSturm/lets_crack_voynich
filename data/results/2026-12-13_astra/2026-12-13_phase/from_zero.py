"""Restrict each orientation of the twelve representatives to its own reachable states."""

from collections import defaultdict, deque

from constraints import constrain
from disc_map import blocks, cases, fragments


def starts(r, keys):
    masks = {
        (i, k): sum(1 << j for j, key in enumerate(keys) if 3 + ((key >> i) & 1) == k)
        for i in range(17)
        for k in (3, 4)
    }
    allowed = defaultdict(int)
    # Third-disc coordinate modulo 17 suffices. Rotating all by a quarter
    # changes neither an emission nor the disc selected at any step.
    initial = ((0, 0), 0)
    todo = deque([initial])
    pending = {initial}
    allowed[initial] = (1 << len(keys)) - 1
    edges = defaultdict(list)
    for (s, c), steps in r.options.items():
        edges[s].extend(steps)
    while todo:
        s, a = todo.popleft()
        pending.remove((s, a))
        for w, t, p, delta, k in edges[s]:
            target = (t, (a + delta) % 17)
            new = allowed[s, a] & masks[(p + a) % 17, k]
            if new and new & ~allowed[target]:
                allowed[target] |= new
                if target not in pending:
                    todo.append(target)
                    pending.add(target)
    return allowed, masks


def main():
    r, mask = constrain()
    keys = [i for i in range(131072) if mask >> i & 1]
    allowed, masks = starts(r, keys)
    rows = list(fragments())
    s = next(s for l, s in rows if l == "f108v.40")
    seq = [("".join(s[:2]), 1), (s[2], 3), (s[5], 1), (s[6], 2), ("".join(s[8:]), 1)]
    counts, m = blocks(r, allowed, seq, masks)
    print("108", counts, flush=True)
    for l, w, a, b in cases():
        if l in ("f14v.6", "f76r.5", "f108v.40"):
            continue
        seq = [(w, 3)]
        if l in ("f79v.19", "f86v3.3", "f104v.27"):
            seq = [("".join(a), 1), (w, 3), ("".join(b), 1)]
            if l == "f86v3.3":
                u = next(s for z, s in rows if z == l)
                seq[-1] = ("".join(u[4:]), 1)
        _, matched = blocks(r, allowed, seq, masks)
        m &= matched
        print(l, matched.bit_count(), m.bit_count(), flush=True)
    print("survivors", [k for j, k in enumerate(keys) if m >> j & 1])


if __name__ == "__main__":
    main()
