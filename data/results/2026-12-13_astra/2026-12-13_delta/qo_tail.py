"""Hold the remainder of the following group fixed after removing qo, o or nothing."""

import itertools
import re
from collections import Counter, defaultdict

from bench_q import TAILS
from mirror import fragments


def pairs(rows, subset, previous, full):
    cells = defaultdict(Counter)
    examples = defaultdict(list)
    for loc, words in rows:
        for i, (w, n) in enumerate(itertools.pairwise(words)):
            if not w.startswith(("sh", "ch")):
                continue
            if subset == "other" and w[2:] in TAILS:
                continue
            if subset == "eol" and w[2:] != "eol":
                continue
            z = re.fullmatch("(qo|o|)([kt].*)", n)
            if not z:
                continue
            a, b = z.groups()
            page = loc.split(".")[0]
            before = "".join(words[:i])
            if previous and len(before) < 2:
                continue
            key = page, w[2:], b if full else b[0], before[-2:] if previous else ""
            cells[key][w[:2], a] += 1
            examples[key].append((loc, w, n))
    for control in [("o",), ("",), ("o", "")]:
        pos = neg = 0
        pages = Counter()
        for k, v in cells.items():
            a, b, c, d = [sum(v[m, t] for t in tags) for m in ["sh", "ch"] for tags in [("qo",), control]]
            if min(a + b, c + d) == 0:
                continue
            pos += a * d
            neg += b * c
            pages[k[0]] += (a * d - b * c) / (a + b + c + d)
            if subset == "eol" and full and previous and len(control) == 2 and a * d + b * c:
                print(examples[k])
        print(
            subset,
            previous,
            full,
            control,
            pos,
            neg,
            sum(x > 0 for x in pages.values()),
            sum(x < 0 for x in pages.values()),
        )


if __name__ == "__main__":
    rows = list(fragments())
    for sub in ["all", "eol", "other"]:
        for previous in (False, True):
            for full in (False, True):
                pairs(rows, sub, previous, full)
