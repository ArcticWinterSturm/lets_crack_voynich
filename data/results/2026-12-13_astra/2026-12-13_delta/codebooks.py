"""One fixed spoke per input residue. Require unique decoding without spaces."""

from collections import Counter, defaultdict

from bruteforcers.short_programs.forward_sieve import cut_one_way
from loops import Discs, cut, fragments, layout, pieces

LONG = (16, 0, 8, 11, 11, 66, 58)
SHORT = (16, 0, 8, 11, 11, 56)


def domains(table, route):
    pieces = {d: w for pairs in table.values() for w, d in pairs}
    assert "".join(pieces[d] for d in route) == "qokeedy"
    choices = [set() for _ in range(17)]
    for d, w in pieces.items():
        choices[d % 17].add(w)
    for d in route:
        choices[d % 17] = {pieces[d]}
    return choices


def books(choices):
    order = sorted(range(17), key=lambda j: (len(choices[j]), j))
    chosen = [""] * 17

    def search(i, used):
        if i == 17:
            yield tuple(chosen)
            return
        j = order[i]
        for w in sorted(choices[j] - used):
            code = used | {w}
            if cut_one_way({tuple(t) for t in code}):
                chosen[j] = w
                yield from search(i + 1, code)

    yield from search(0, set())


class Corpus:
    def __init__(self, options):
        self.by = defaultdict(list)
        bits = defaultdict(int)
        for i, book in enumerate(options):
            for w in book:
                bits[w] |= 1 << i
        self.all = (1 << len(options)) - 1
        for w, v in bits.items():
            self.by[w[0]].append((w, v))

    def accepts(self, x):
        dp = [self.all] + [0] * len(x)
        for j, c in enumerate(x):
            if dp[j]:
                for w, v in self.by[c]:
                    if x.startswith(w, j):
                        dp[j + len(w)] |= dp[j] & v
        return dp[-1]


def score(reader, pop):
    # Binary counters for all codebooks in parallel.
    sums = [0] * sum(pop.values()).bit_length()
    possible = 0
    for w, n in pop.items():
        bits = reader.accepts(w)
        if not bits:
            continue
        possible += n
        for bit in range(n.bit_length()):
            if not (n >> bit) & 1:
                continue
            i = bit
            carry = bits
            while carry:
                sums[i], carry = sums[i] ^ carry, sums[i] & carry
                i += 1
    best = 0
    top = reader.all
    for i in reversed(range(len(sums))):
        if sums[i] & top:
            top &= sums[i]
            best |= 1 << i
    return possible, best, top


def main():
    rows = list(fragments())
    counts = Counter(w for l, s in rows for w in s)
    lines = Counter("".join(s) for l, s in rows if len("".join(s)) >= 20)
    for atom, runs, route in [(cut.UNIT, True, LONG), (cut.UNIT, False, LONG), (cut.UNIT, False, SHORT)]:
        table = pieces(layout(Discs.drawn(), atom, runs), 4, 32)
        d = domains(table, route)
        options = list(books(d))
        print(atom, runs, len(route), len(options), flush=True)
        if not options:
            continue
        print("forced", [(j, z[0]) for j, z in enumerate(zip(*options)) if len(set(z)) == 1])
        for pop in [counts, lines]:
            reader = Corpus(options)
            possible, best, top = score(reader, pop)
            print(
                "population, union, best, ties",
                sum(pop.values()),
                possible,
                best,
                top.bit_count(),
                options[(top & -top).bit_length() - 1],
                flush=True,
            )


if __name__ == "__main__":
    main()
