"""Fixed path at spoke 53. Compare its two predecessor states outside tol."""

from collections import Counter

from context import Reader, fragments
from reach import Discs, Last, measured, vocabulary


def cases(reader, rows):
    words = vocabulary()
    for locus, line in rows:
        for i, x in enumerate(line):
            if not i or not x.startswith(("t", "qot")):
                continue
            bare = x.removeprefix("qo")
            if bare not in words or "qo" + bare not in words:
                continue
            before = line[i - 1]
            prev = reader.ends(before)
            allow = (11, 11) in prev, (22, 0) in prev
            if allow[0] == allow[1]:
                prediction = "?"
            else:
                prediction = "qot" if allow[1] else "t"
            rest = reader.run(bare[1:], [(53, 53)])
            yield (locus, bare, before, "qot" if x != bare else "t", prediction, bool(rest))


def main():
    m = Last(measured(Discs.drawn()))
    rows = list(fragments())
    for tie in (3, 4):
        r = Reader(m, tie)
        examples = list(cases(r, rows))
        print("tie", tie)
        for restrict in (False, True):
            print(baseline(examples, restrict))
            subset = [z for z in examples if z[1] != "tol" and (not restrict or z[-1])]
            print("require suffix", restrict, len(subset), Counter((a, p) for l, b, w, a, p, f in subset))
            print(Counter((a, p, w[-1]) for l, b, w, a, p, f in subset if p != "?").most_common(10))
            print(
                "vs y rule",
                Counter((a, ("qot" if w.endswith("y") else "t")) for l, b, w, a, p, f in subset if p != "?"),
            )


def baseline(samples, strict):
    """Leave a page out. Learn which spelling is more frequent by final EVA character."""
    totals = Counter()
    by_page = Counter()
    for locus, base, prev, actual, _, ok in samples:
        if base == "tol" or (strict and not ok):
            continue
        totals[prev[-1], actual] += 1
        by_page[locus.split(".")[0], prev[-1], actual] += 1
    counts = Counter()
    for locus, base, prev, actual, guess, ok in samples:
        if base == "tol" or (strict and not ok) or guess == "?":
            continue

        def weight(label, prev=prev, locus=locus):
            return totals[prev[-1], label] - by_page[locus.split(".")[0], prev[-1], label]

        naive = "t" if weight("t") > weight("qot") else "qot"
        counts["decisions"] += 1
        counts["wheel"] += actual == guess
        counts["last sign"] += actual == naive
    return counts


if __name__ == "__main__":
    main()
