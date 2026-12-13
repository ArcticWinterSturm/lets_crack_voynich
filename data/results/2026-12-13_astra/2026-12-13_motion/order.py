"""Permutation check on the most promising fixed-policy variant."""

from statistics import mean, stdev

from cuts import Discs, Factors, Last, Random, Reader, cut, fragments, layout


def main():
    m = Last(layout(Discs.drawn(), cut.SIGN, True))
    f = Factors([Reader(m, k) for k in (3, 4)])
    rng = Random(17069)
    for fixed in (False, True):
        counts = [0] * (200 if fixed else 20)
        for _, words in fragments():
            if len("".join(words)) < 20:
                continue
            if any(not f.accepts(w) for w in words):
                continue
            move = words[1:-1] if fixed else words[:]
            seen = {}
            for i in range(len(counts)):
                if i:
                    rng.shuffle(move)
                candidate = [words[0], *move, words[-1]] if fixed and len(words) > 1 else words if fixed else move
                x = "".join(candidate)
                if x not in seen:
                    seen[x] = f.accepts(x)
                counts[i] += seen[x]
        print(
            fixed,
            counts[0],
            mean(counts[1:]),
            stdev(counts[1:]),
            min(counts[1:]),
            max(counts[1:]),
            sum(x >= counts[0] for x in counts[1:]),
            flush=True,
        )


if __name__ == "__main__":
    main()
