"""What must compete with a q when the input is arbitrary and copies are random?"""

from collections import Counter, defaultdict
from itertools import product
from math import log10

from mirror import Discs, cut, fragments, layout
from shared import KEYS, machine


def cap(key):
    r = machine(key)
    by = defaultdict(list)
    for (s, _), opts in r.edges.items():
        for d, w, t in opts:
            assert "q" not in w[1:]
            by[s, d % 17].append((d, w[0]))
    counts = Counter()
    for opts in by.values():
        hits = [d for d, c in opts if c == "q"]
        if hits:
            assert len(hits) == 1 and len(opts) >= 3
            assert sum(c in "sdpro" for _, c in opts) >= 2
            counts[hits[0], len(opts)] += 1
    return counts


def audit(runs, shift):
    rings = layout(Discs.drawn(), cut.UNIT, runs)
    states = {(0, 0)} | {(b, l % 68) for b in range(68) for l in (shift, shift + b)}
    result = Counter()
    for b, l in sorted(states):
        # Ring 3's pointer is at zero. A different inner ring may be chosen
        # for each of the four physical copies, at each state and input.
        def first(d, k, b=b, l=l):
            pos = (l - shift + d) % 68
            head = rings[1][(pos - l) % 68][0]
            text = head + rings[k][(pos - (0 if k == 3 else b)) % 68][int(bool(head))]
            if not text or "@" in text:
                return "-"
            assert "q" not in text[1:]
            return text[0]

        for residue in range(17):
            choices = [(first(d, 3), first(d, 4)) for d in range(residue, 68, 17)]
            for chars in product(*choices):
                if "q" not in chars:
                    continue
                rivals = sum(c in "spr" for c in chars)
                assert rivals and chars.count("q") == 1
                assert any(c in "sdp" for c in chars)
                result[chars.index("q") * 17 + residue, rivals] += 1
    return len(states), result


def counts(rows, suffix):
    pages = defaultdict(Counter)
    for locus, groups in rows:
        text = "".join(groups)
        for i in range(len(suffix), len(text) + 1):
            if text.endswith(suffix, 0, i):
                pages[locus.split(".")[0]][text[i : i + 1] or "-"] += 1
    return pages


def wager(q, loss, ratio, stake):
    # The remaining observations multiply capital by one.
    return round(q * log10(1 + stake) + loss * log10(1 - ratio * stake), 3)


def report(rows, suffix):
    pages = counts(rows, suffix)
    total = sum(pages.values(), Counter())

    def rivals(c):
        return sum(c[k] for k in "spr-")

    n, q, loss = total.total(), total["q"], rivals(total)
    print(
        suffix,
        n,
        [total[c] for c in "qspr-"],
        loss,
        "pages +/-",
        sum(c["q"] > rivals(c) for c in pages.values()),
        sum(c["q"] < rivals(c) for c in pages.values()),
        "log10 capital",
        wager(q, loss, 1, 0.5),
        wager(q, loss, 2, 0.1),
        "all others lose",
        wager(q, n - q, 0.5, 0.4),
    )


def main():
    for key in KEYS:
        print(key, sorted(cap(key).items()))
    for runs, shift in product([False, True], [15, 52]):
        n, result = audit(runs, shift)
        print(runs, shift, n, sorted(result.items()))
    rows = list(fragments())
    for suffix in ("y", "dy", "edy", "shedy", "chedy", "sheol", "cheol"):
        report(rows, suffix)


if __name__ == "__main__":
    main()
