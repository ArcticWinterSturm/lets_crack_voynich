"""Find the minimum step spread over every common offset and band origin."""

import sys
from collections import Counter
from pathlib import Path


def read(work):
    words = []
    counts = []
    for line in (work / "recurrent").read_text().splitlines():
        index, n, x = line.split()
        assert int(index) == len(words)
        counts.append(int(n))
        words.append(x)
    data = {}
    for line in (work / "bands").read_text().splitlines():
        h, a, w, bits = map(int, line.split())
        data.setdefault((h, a), []).append((w, bits))
    assert len(data) == 68 * 68
    for (h, a), values in data.items():
        assert values[0][0] == 0 and values[-1][1] == data[h, 0][-1][1]
    return counts, words, data


def minimum(data, target):
    return min(((w, h, a) for (h, a), values in data.items() for w, m in values if m & target == target), default=None)


def names(words, target):
    return " ".join(x for i, x in enumerate(words) if target >> i & 1)


def main():
    counts, words, data = read(Path(sys.argv[1]))
    possible = 0
    free = Counter()
    for h in range(68):
        bits = data[h, 0][-1][1]
        free[bits] += 1
        possible |= bits
    allbits = (1 << len(words)) - 1
    print("types", len(words), "events", sum(counts), "unrestricted offsets by supported set")
    for mask, number in free.most_common():
        print(number, "support", mask.bit_count(), "missing", names(words, allbits ^ mask))
    print("never possible", names(words, allbits ^ possible))
    for k in (3, 5, 10, 24, len(words)):
        target = (1 << k) - 1
        print(
            "top",
            k,
            "events",
            sum(counts[:k]),
            "free offsets",
            sum(n for bits, n in free.items() if bits & target == target),
            "minimum (width,offset,origin)",
            minimum(data, target),
        )
    for target in [7, 31, (1 << 24) - 1, possible]:
        best = minimum(data, target)
        if not best:
            continue
        w, h, _a = best
        print(
            "target",
            target.bit_count(),
            "events",
            sum(n for i, n in enumerate(counts) if target >> i & 1),
            "best",
            best,
        )
        for width in sorted({0, w - 1, w}):
            if width < 0:
                continue
            masks = {key: max(m for b, m in values if b <= width) for key, values in data.items()}
            fits = [key for key, mask in masks.items() if target & mask == target]
            print(
                "width",
                width,
                "fits",
                len(fits),
                "offsets",
                sorted({h for h, a in fits}),
                "max types",
                max((m & target).bit_count() for m in masks.values()),
            )
            if width != w - 1:
                continue
            # Remove dispensable types, infrequent ones first.
            core = target
            for i in reversed(range(len(words))):
                reduced = core & ~(1 << i)
                if not any(m & reduced == reduced for m in masks.values()):
                    core = reduced
            print("irreducible", names(words, core))
            for i, x in enumerate(words):
                if core >> i & 1:
                    reduced = core ^ (1 << i)
                    print("without", x, "witness", next(key for key, m in masks.items() if m & reduced == reduced))


if __name__ == "__main__":
    main()
