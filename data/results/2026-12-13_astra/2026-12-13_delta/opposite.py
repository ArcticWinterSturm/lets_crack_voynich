"""Count how many repeated absolute letters could have been sent to the opposite copy."""

import math
import re
from collections import Counter
from itertools import chain, pairwise

from box.plaintext import latin17
from box.sources import corpora
from delta_lines import Discs, cut, layout
from flow_data import corpus


def inventory(tables):
    out = set()
    # Relax the geometry. Allow any inner piece with any outer head.
    for rings in tables:
        for outer in rings[1]:
            head = outer[0]
            for inner in chain(rings[3], rings[4]):
                w = head + inner[int(bool(head))]
                if not w or "@" in w:
                    continue
                assert w.count("aiin") <= 1
                for length in [1, 2, 3]:
                    out.add(w.replace("aiin", "a" + "i" * length + "n"))
    return {w[i:j] for w in out for i in range(len(w)) for j in range(i + 1, len(w) + 1)}


def minimum(text, vocab):
    # Every singleton is allowed as well. A legal movement stays a single tile.
    dp = [0]
    for j in range(1, len(text) + 1):
        best = dp[-1] + 1
        for i in range(j - 2, -1, -1):
            if text[i:j] not in vocab:
                break
            best = min(best, dp[i] + 1)
        dp.append(best)
    return dp[-1]


def capacity(text, head):
    # Uncharged first movement. The known heads in the report do not self-overlap.
    assert all(head[:i] != head[-i:] for i in range(1, len(head)))
    suffix = text[1:]
    return suffix.count(head), int(any(suffix.endswith(head[:i]) for i in range(1, len(head))))


def limits(rows, tables, head):
    vocab = inventory(tables)
    least = sum(minimum(x, vocab) for x in rows)
    neighbours = least - len(rows)
    full, clipped = map(sum, zip(*(capacity(x, head) for x in rows)))
    return least, neighbours, full, clipped


def reference():
    books = []
    for doc in corpora.texts("latin"):
        pairs = equal = within = doubled = literal = allpairs = 0
        prev = None
        for line in corpora.words("latin", tokenizer="model", only=doc.name):
            for word in line:
                values = latin17.fold(word)
                if not values:
                    continue
                if prev is not None:
                    pairs += 1
                    equal += int(prev == values[0])
                prev = values[-1]
                for a, b in pairwise(values):
                    within += 1
                    doubled += int(a == b)
                for a, b in pairwise(word):
                    if a in latin17.LETTERS17 and b in latin17.LETTERS17:
                        literal += int(a == b)
                    allpairs += 1
        books.append((doc.name, pairs + within, equal + doubled, within, doubled, literal, allpairs))
    return books


def main():
    device = Discs.drawn()
    samples = [z for _, _, z in corpus()]
    joined = ["".join(z) for z in samples]
    words = list(chain.from_iterable(samples))
    tables = {
        (atom, runs): layout(device, atom, runs) for atom in [cut.UNIT, cut.SIGN, cut.GLYPH] for runs in [False, True]
    }
    books = reference()
    print("books", len(books))
    for label, i, j in [("continuous", 2, 1), ("inside words", 4, 3), ("literal lower bound", 5, 6)]:
        n = sum(row[j] for row in books)
        m = sum(row[i] for row in books)
        print(label, m, n, round(m / n, 7), "minimum", min((round(z[i] / z[j], 7), z[0]) for z in books if z[j]))
    print("corpus", len(joined), len(words), sum(map(len, joined)))
    for atom in [cut.UNIT, cut.SIGN, cut.GLYPH]:
        for runs in [False, True]:
            r = tables[atom, runs]
            print(atom, runs, [(shift, r[1][(34 - shift) % 68][0]) for shift in [15, 32, 52]])
    for atom in [cut.UNIT, cut.SIGN, cut.GLYPH]:
        h = tables[atom, False][1][2][0]
        for label, lines in [("fragment", joined), ("group", words)]:
            least, n, full, extra = limits(lines, [tables[atom, b] for b in [False, True]], h)
            print(
                atom,
                label,
                h,
                "moves, pairs",
                least,
                n,
                "anywhere",
                sum(x.count(h) for x in lines),
                "internal, extra",
                full,
                extra,
                "bounds",
                round(full / n, 7),
                round((full + extra) / n, 7),
            )
            if atom == cut.UNIT and label == "fragment":
                rate = sum(z[2] for z in books) / sum(z[1] for z in books)
                print("reference expectation and shortfall", round(n * rate, 2), math.ceil(n * rate) - full - extra)
    for h in ["sal", "sa", "sh", "d"]:
        print("all cut policies", h, limits(joined, list(tables.values()), h))
    zl = ["".join(z) for _, _, z in corpus("zl")]
    print("ZL", len(zl), "sal", limits(zl, [tables[cut.UNIT, b] for b in [False, True]], "sal"))
    singles = Counter(
        (x[i : i + 4] if i + 4 <= len(x) else x[i:]) for x in joined for i in (m.start() for m in re.finditer("sal", x))
    )
    print("sal continuations", singles.most_common(12))


if __name__ == "__main__":
    main()
