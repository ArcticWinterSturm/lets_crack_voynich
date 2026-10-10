"""
Are f66r.50 and f86v5.7 alike beyond their first three words?

Likeness of two words: 2 * common signs in order / (signs of both), forms brought together (q before o
dropped, t as k, f as p, sh as ch, cth as ckh, cfh as cph, runs of e and i as one, final edy as ey).
For f66r.50 against every other first line of a paragraph (and against every paragraph line of nine words
or more): the sum of likenesses of words 4 to 9 column by column, and the same with the best pairing of
the words 4 to 9 whatever their order. Printed: where f86v5.7 stands. The same for the second lines of the
two paragraphs (f66r.51 against f86v5.8). Run from data/.
"""
import csv
import re
import itertools
from collections import defaultdict

GLYPH = re.compile(r"c[ktpf]h|ch|sh|i+|.")
rows = list(csv.DictReader(open("corpus/tokens.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
lines = defaultdict(list)
opens, kind = {}, {}
for r in rows:
    key = f"{r['page']}.{r['locus']}"
    lines[key].append(r["written"])
    opens[key] = r["opens"] == "1"
    kind[key] = r["kind"]


def norm(word):
    word = re.sub(r"^qo", "o", word)
    word = word.replace("cth", "ckh").replace("cfh", "cph").replace("sh", "ch")
    word = word.replace("t", "k").replace("f", "p")
    word = re.sub(r"e+", "e", word)
    word = re.sub(r"i+", "i", word)
    word = re.sub(r"edy$", "ey", word)
    return tuple(GLYPH.findall(word))


def lcs(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        above = row
        row = [0] * (len(b) + 1)
        for at, y in enumerate(b, 1):
            row[at] = above[at - 1] + 1 if x == y else max(above[at], row[at - 1])
    return row[-1]


def like(a, b):
    a, b = norm(a), norm(b)
    return 2 * lcs(a, b) / (len(a) + len(b))


def columns(first, second, start, end):
    return sum(like(first[c], second[c]) for c in range(start, min(end, len(first), len(second))))


def paired(first, second, start, end):
    a, b = first[start:end], second[start:end]
    if len(b) < len(a):
        a, b = b, a
    best = 0.0
    for order in itertools.permutations(range(len(b)), len(a)):
        best = max(best, sum(like(x, b[at]) for x, at in zip(a, order)))
    return best


for name, target, twin, pool in (("first lines", "f66r.50", "f86v5.7", [k for k in lines if opens[k] and kind[k] == "P" and len(lines[k]) >= 9]), ("second lines", "f66r.51", "f86v5.8", [k for k in lines if kind[k] == "P" and not opens[k] and len(lines[k]) >= 9])):
    print(f"== {name}: {target} against {len(pool) - 1} lines of nine words or more")
    print("  ", target, " ".join(lines[target]))
    print("  ", twin, " ".join(lines[twin]))
    for label, measure, span in (("words 4 to 9 column by column", columns, (3, 9)), ("words 4 to 9 best pairing", paired, (3, 9)), ("words 1 to 9 column by column", columns, (0, 9))):
        scores = sorted(((measure(lines[target], lines[k], *span), k) for k in pool if k != target), reverse=True)
        at = next(i for i, (_, k) in enumerate(scores) if k == twin)
        print(f"   {label}: {twin} {scores[at][0]:.2f}, place {at + 1} of {len(scores)}; best five: " + ", ".join(f"{k} {s:.2f}" for s, k in scores[:5]))
    print("   column by column:", " | ".join(f"{a}~{b} {like(a, b):.2f}" for a, b in zip(lines[target], lines[twin])))
