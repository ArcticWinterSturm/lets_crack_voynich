"""
Is the count of strokes held through a paragraph, inside its page?

On f66r aiir stands in five lines running of one paragraph. For the book: on every page with two and more
paragraphs, the forms a + strokes + n (ain against aiin) and a + strokes + r (ar against air, aiir) and the run
of e after k or t (e against ee) are taken as a row of two-valued marks; counted are the pairs of marks in one
paragraph that agree, against the same marks dealt anew among their places of the page (the page keeps its
share), and the same for the line instead of the paragraph.

Raw EVA as written. Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import random
import re
import sys
from collections import defaultdict

import corpus

SHUFFLES = 300
KINDS = {
    "ain / aiin": (re.compile(r"ai(i?)n$"), lambda found: bool(found.group(1))),
    "ar / air, aiir": (re.compile(r"a(i*)r"), lambda found: bool(found.group(1))),
    "e / ee after k, t": (re.compile(r"[kt](e{1,2})(?!e)"), lambda found: len(found.group(1)) == 2),
}


def main() -> None:
    rng = random.Random(5)
    for hands in ("1", "2", "3"):
        paragraphs = corpus.paragraph_tokens(hands=hands)
        print(f"\n================ hand {hands}: {len(paragraphs)} paragraphs")
        for name, (pattern, doubled) in KINDS.items():
            pages = defaultdict(list)
            for number, paragraph in enumerate(paragraphs):
                for line_number, line in enumerate(paragraph):
                    for token in line:
                        found = pattern.search(token.written)
                        if found:
                            pages[token.page].append((number, (number, line_number), doubled(found)))
            for unit_name, unit in (("paragraph", 0), ("line", 1)):
                found_pairs = total = 0
                dealt_pairs = 0.0
                for marks in pages.values():
                    if len({mark[0] for mark in marks}) < 2:
                        continue
                    groups = [mark[unit] for mark in marks]
                    values = [mark[2] for mark in marks]
                    agree, pairs = agreement(groups, values)
                    found_pairs += agree
                    total += pairs
                    dealt_pairs += sum(agreement(groups, rng.sample(values, len(values)))[0] for _ in range(SHUFFLES)) / SHUFFLES
                if total:
                    print(f"   {name:<20} pairs in one {unit_name:<9}: {total:6d}; agreeing {found_pairs:6d} ({100 * found_pairs / total:.1f} %), dealt anew inside the page {dealt_pairs:8.1f} ({100 * dealt_pairs / total:.1f} %)")


def agreement(groups: list, values: list[bool]) -> tuple[int, int]:
    inside = defaultdict(lambda: [0, 0])
    for group, value in zip(groups, values):
        inside[group][value] += 1
    agree = sum(a * (a - 1) // 2 + b * (b - 1) // 2 for a, b in inside.values())
    pairs = sum((a + b) * (a + b - 1) // 2 for a, b in inside.values())
    return agree, pairs


if __name__ == "__main__":
    sys.exit(main())
