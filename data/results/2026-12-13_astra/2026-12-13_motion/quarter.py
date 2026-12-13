"""After a step put the outer pointer on one of the four copies of the input."""

import itertools
from collections import defaultdict, deque

from choice import Choice
from cuts import Discs, Factors, Reader, cut, fragments, layout
from motion import distance


class Quarter(Reader):
    def __init__(self, rings, shift, other, policy):
        m = Choice(rings)
        self.edges = defaultdict(list)
        self.start = {(0, 0)}
        queue = deque(self.start)
        while queue:
            g, l = queue.popleft()
            for p, w, k in m.moves(g, l, "", "either"):
                a, b = distance(0, p), distance(g, p)
                if policy != "either" and k != (3 if a >= b else 4):
                    continue
                move = 7 - k if other else k
                x, y = (p, g) if move == 3 else (0, p)
                dest = ((y - x) % 68, (p + shift - x) % 68)
                self.edges[(g, l), w[0]].append((w, dest))
                if dest not in self.start:
                    self.start.add(dest)
                    queue.append(dest)


def main():
    q = "qokeedy"
    rows = list(fragments())
    contexts = [a + q + b for l, s in rows if not l.startswith("f108v.") for a, w, b in zip(s, s[1:], s[2:]) if w == q]
    repeats = [
        a + b for l, s in rows if not l.startswith("f108v.") for a, b in itertools.pairwise(s) if a == b and a != q
    ]
    targets = next("".join(s) for l, s in rows if l == "f108v.40")
    print("contexts,other doubles", len(contexts), len(repeats), len(set(repeats)))
    print("runs policy other shift states triple flanks line contexts doubles types")
    for runs in (False, True):
        rings = layout(Discs.drawn(), cut.SIGN, runs)
        for policy in ("far3", "either"):
            for other in (False, True):
                for shift in range(0, 68, 17):
                    r = Quarter(rings, shift, other, policy)
                    f = Factors([r])
                    tests = [q * 3, "sheeal" + q * 3 + "qotey", targets]
                    print(
                        int(runs),
                        policy,
                        int(other),
                        shift,
                        len(r.start),
                        *[int(f.accepts(x)) for x in tests],
                        *[sum(f.accepts(x) for x in pool) for pool in (contexts, repeats, set(repeats))],
                        flush=True,
                    )
                    f.step.cache_clear()


if __name__ == "__main__":
    main()
