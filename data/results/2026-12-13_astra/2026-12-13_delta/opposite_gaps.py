"""Audit the boundaries and the repeat distances of the shortest local conflicts at 8."""

from collections import Counter

from opposite_local import Constrained, Discs, Split, compact, cut, factors, layout
from orientation import corpus

CASES = ("heeyke", "keeyke", "eeyshee")


def boundaries(reading):
    rows = list(corpus(reading))
    hits = Counter()
    for x in CASES:
        gaps = Counter()
        samples = {}
        for loc, _, parts in rows:
            # Match in original letters. All three motifs are unchanged by n normalization.
            text = "".join(parts)
            breaks = set()
            j = 0
            for part in parts:
                j += len(part)
                breaks.add(j)
            i = text.find(x)
            while i >= 0:
                pattern = "".join(("." if k and i + k in breaks else "") + c for k, c in enumerate(x))
                samples.setdefault(pattern, loc)
                gaps[pattern] += 1
                hits[loc, pattern] += 1
                i = text.find(x, i + 1)
        print(reading, x, sum(gaps.values()), sorted(gaps.items()), sorted(samples.items()), flush=True)

    return hits


def distances():
    h = 8
    for atom, runs in [(cut.UNIT, False), (cut.UNIT, True), (cut.SIGN, True)]:
        r = Split(layout(Discs.drawn(), atom, runs), (h, h))
        reader = Constrained(r, h, "free")
        for extra in [(), (0,), (17,), (51,), (0, 17), (0, 17, 51)]:
            for (s, c), moves in reader.options.items():
                state, last = s
                reader.edges[s, c] = [
                    (compact(w), t)
                    for w, t, p, _, _ in moves
                    if last is None or (p - state[1] + h) % 68 not in {0, 17, 51} - set(extra)
                ]
            ok = factors(reader)
            print(atom, runs, extra, [x for x in CASES if ok(x)], flush=True)
            if not extra:
                pieces = ["heey", "ke", "k", "eeyke", "keey", "eey", "shee"]
                print("impossible pieces tested independently", [x for x in pieces if not ok(x)], flush=True)
            ok.cache_clear()
        # Upper case forbids the start of a +51 move at one output character.
        # All other letters, including those within an emission, can be marked.
        for (s, c), moves in reader.options.items():
            state, last = s
            edges = reader.edges[s, c]
            for w, t, p, _, _ in moves:
                x = compact(w)
                for i in range(len(x)):
                    if i == 0 and last is not None and (p - state[1] + h) % 68 == 51:
                        continue
                    edges.append((x[:i] + x[i].upper() + x[i + 1 :], t))
        ok = factors(reader)
        for x in CASES:
            assert ok(x)
            forced = [i for i in range(len(x)) if not ok(x[:i] + x[i].upper() + x[i + 1 :])]
            print(x, "forced +51 at zero-based indices", forced, flush=True)
        ok.cache_clear()


if __name__ == "__main__":
    a, b = boundaries("remotefox"), boundaries("zl")
    print(
        "same locus and split",
        sum((a & b).values()),
        "only project",
        sorted((a - b).items()),
        "only ZL",
        sorted((b - a).items()),
        flush=True,
    )
    distances()
