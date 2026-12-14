"""Find all two-move forks with identical motion and identical final state."""

from collections import Counter, defaultdict
from itertools import combinations

from qoty_core import arcs


def main():
    t = arcs()
    table = defaultdict(list)
    for (u, _), ls in t.items():
        for v, d, z in ls:
            table[u, d].append((v, z))
    groups = Counter()
    switches = []
    for (u, d), paths0 in table.items():
        for (v, z), (w, b) in combinations(paths0, 2):
            if z != b or v == w:
                continue
            for f in range(68):
                for end, a in table.get((v, f), []):
                    for last, c in table.get((w, f), []):
                        if last != end or a == c:
                            continue
                        pair = tuple(sorted((a, c)))
                        groups[z, pair] += 1
                        if pair == ("k", "t"):
                            switches.append((u, d, v, w, f, end, z, a, c))
    print(
        "two-step alternatives", sum(groups.values()), "output types", len(groups), "most common", groups.most_common(5)
    )
    print("k and t", switches)
    assert len(switches) == 1
    u, d, v, w, f, end, z, a, c = switches[0]
    assert (u, d, f, end, z) == (113, 0, 46, 44, "o")
    sources = [(s, i) for (s, i), opts in table.items() if (u, "q") in opts]
    print("q entry states and steps", sources)
    assert sources == [(81, 16)]
    for ring in [3, 4]:
        state = 81
        pointers = [28, 0]
        last = 4
        output = ""
        for p, k in [(16, 4), (16, ring), (62, 3), (33, 3)]:
            prev = pointers[last - 3]
            [(state, emit)] = [(s, z) for s, z in table[state, (p - prev) % 68] if 3 + s % 2 == k]
            print(
                "spoke ring outer inner output",
                p,
                k,
                (p - prev - (13 if last == 3 else 32)) % 68,
                (p - pointers[k - 3]) % 68,
                emit,
            )
            pointers[k - 3] = p
            last = k
            assert state == ((pointers[1] - pointers[0]) % 68) * 2 + k - 3
            output += emit
            if p == 62:
                print("after third", pointers, last, state)
        print("four moves", output, "final", pointers, last, state)


if __name__ == "__main__":
    main()
