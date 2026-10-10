"""
The q that the proposal's table drops: is it set by the word before, as the seam of the project says?

In f66r.51 every word that begins ok has q after a word ending in y and has none after a word ending in r or
l. Question: is that the rule of the whole book? Then "okal and qokal are one word written two ways" is the
seam (the last sign of a word chooses how the next one begins), which the project already has, and nothing
about numbers.

Measure: text of paragraphs as written, words inside a line that have a word before them and begin ok, ot,
qok or qot; for every last glyph of the word before, how many of them have q. Then the three lines of the leaf
that the proposal names, word by word.

Nothing is merged. Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import json
import corpus
from pathlib import Path
from lines import GLYPHS
from collections import Counter

PACK = json.loads((Path(__file__).resolve().parent.parent / "pack.json").read_text())
NAMED_LINES = ("f66r.51", "f66r.54", "f66r.68")
BEGINS = re.compile(r"q?o[kt]")
FLOOR = 40


def main() -> None:
    lines: dict[tuple[str, str], list[str]] = {}
    for token in corpus.tokens():
        if token.kind == "P":
            lines.setdefault((token.page, token.locus), []).append(token.written)

    with_q: Counter = Counter()
    seen: Counter = Counter()
    for words in lines.values():
        for before, word in zip(words, words[1:]):
            if not BEGINS.match(word):
                continue
            last = GLYPHS.findall(before)[-1]
            seen[last] += 1
            with_q[last] += word.startswith("q")

    total = sum(seen.values())
    print(f"=== words inside a line that begin ok, ot, qok, qot: {total}; with q: {sum(with_q.values())} ({100 * sum(with_q.values()) / total:.1f} %)")
    for last, count in seen.most_common():
        if count >= FLOOR:
            print(f"  after a word ending in {last:<3} {count:>5} such words, with q {with_q[last]:>5} ({100 * with_q[last] / count:5.1f} %)")
    print()

    rate = {last: with_q[last] / seen[last] for last in seen if seen[last] >= FLOOR}
    print("=== the lines the proposal names: every word that begins ok/ot with or without q, and the word before it")
    for block in PACK["leaf_project"]:
        for line in block["lines"]:
            if line["locus"] not in NAMED_LINES:
                continue
            print(f"  {line['locus']}: " + " ".join(line["words"]))
            fits = 0
            judged = 0
            for before, word in zip(line["words"], line["words"][1:]):
                if not BEGINS.match(word):
                    continue
                last = GLYPHS.findall(before)[-1]
                share = rate.get(last)
                has_q = word.startswith("q")
                if share is None:
                    continue
                judged += 1
                fits += has_q == (share >= 0.5)
                print(f"      {before} > {word}: after -{last} the book writes q in {100 * share:.0f} %; here {'q' if has_q else 'no q'}")
            print(f"      as the commoner choice of the book: {fits} of {judged}")


if __name__ == "__main__":
    main()
