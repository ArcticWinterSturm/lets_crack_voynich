"""Find the first spokes of all common-input, common-end witnesses under fixed ties."""

from collections import defaultdict
from functools import lru_cache

from slots import PLACES, Discs, Slots, measured, vocabulary


def match(machine, pairs):
    from qo import distance

    @lru_cache(maxsize=60000)
    def advance(state, s):
        result = []
        for step in machine.moves(state, s):
            tied = distance(state[0], step.place) == distance(state[1], step.place)
            mask = 1 << (step.ring - 3) if tied else 3
            result.append((step.place, step.after, s[len(step.output) :], mask))
        return result

    @lru_cache(maxsize=100000)
    def follow(a, b):
        sa, xa = a
        sb, xb = b
        if not xa or not xb:
            return 3 if not xa and not xb and sa == sb else 0
        found = 0
        for p, t, x, m in advance(sa, xa):
            for q, u, y, n in advance(sb, xb):
                if (p - q) % 17 or not (m & n):
                    continue
                found |= m & n & follow((t, x), (u, y))
                if found == 3:
                    return found
        return found

    def starts(s):
        grouped = defaultdict(list)
        for i in range(PLACES):
            for p, t, x, m in advance((i, i), s):
                grouped[p % 17].append((p, t, x, m))
        return grouped

    hits = {}
    for word in pairs:
        left = starts(word)
        right = starts("qo" + word)
        found = set()
        for letter in left.keys() & right.keys():
            for p, t, x, m in left[letter]:
                for q, u, y, n in right[letter]:
                    if m & n and m & n & follow((t, x), (u, y)):
                        found.add((p, q))
        if found:
            hits[word] = found
    advance.cache_clear()
    follow.cache_clear()
    return hits


def main():
    words = vocabulary()
    pairs = sorted(w for w in words if "qo" + w in words)
    device = Discs.drawn()
    r = measured(device)
    hits = match(Slots(r), pairs)
    print("nominal", len(hits), flush=True)
    for x, spokes in hits.items():
        print(x, words[x], words["qo" + x], sorted(spokes), flush=True)
    for seed in range(20):
        alt = Discs.dealt(521 + seed, matched=True)
        other = measured(alt)
        other[1] = r[1]
        null = match(Slots(other), pairs)
        print(seed, len(null), sum(v == {(20, 54)} for v in null.values()), flush=True)


if __name__ == "__main__":
    main()
