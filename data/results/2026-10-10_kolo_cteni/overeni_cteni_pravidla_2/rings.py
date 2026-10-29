"""
The step of the reading on the wheel itself, and two side claims of the proposal.

1. Rings 1, 3 and 4 of f57v (pack.json), words only and with the marks as items: the largest number of words
   in nine in a row that begin with the same two signs, under the four tables.
2. "A word that follows itself is at home in a row of numbers and nowhere in a sentence": how often a word of
   two signs and more follows itself in the text of paragraphs of the book (inside a line), as written and
   under the proposal's table. The same count for the texts of the period is in period_run.txt.
3. "Five of the seven are one word written two ways": the words of the three lines of the leaf that the
   proposal names, as the table leaves them, with and without the runs of e closed to one e.

Nothing is merged except what a table says. Run from data/:
PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import re
import json
import corpus
from pathlib import Path
from starts import TABLES
from starts import WINDOW
from starts import ids_of
from starts import PROPOSAL
from starts import starts_of
from starts import most_alike
from collections import Counter
from starts import alike_in_windows

PACK = json.loads((Path(__file__).resolve().parent.parent / "pack.json").read_text())
NAMED_LINES = ("f66r.51", "f66r.54", "f66r.68")


def main() -> None:
    wheel()
    words_following_themselves()
    one_word_two_ways()


def wheel() -> None:
    print("=== the wheel: the most words alike in nine in a row")
    rings = {
        "ring 1": PACK["ring1"],
        "ring 3": PACK["ring3"],
        "ring 4": PACK["ring4"],
        "the loop, ring 3 then ring 1": PACK["ring3"] + PACK["ring1"],
    }
    for name, items in rings.items():
        words = [item["text"] for item in items if item["kind"] == "word"]
        everything = [item["text"] for item in items]
        for what, row in (("words only", words), ("words and marks", everything)):
            cells = []
            for table in TABLES:
                starts = starts_of(row, table)
                alike = alike_in_windows(ids_of(starts))
                best = int(alike.max()) if len(alike) else most_alike(starts)[0]
                count, start = most_alike(starts)
                cells.append(f"{best} in nine, commonest start {start.replace('.', '')} {count} of {len(row)}")
            print(f"  {name}, {what} ({len(row)} items): " + " | ".join(cells))
    print("  columns: " + " | ".join(TABLES))
    print()


def words_following_themselves() -> None:
    print("=== a word of two signs and more that follows itself inside a line, text of paragraphs as written")
    lines: dict[tuple[str, str], list[str]] = {}
    hand_of: dict[tuple[str, str], str] = {}
    for token in corpus.tokens():
        if token.kind == "P":
            lines.setdefault((token.page, token.locus), []).append(token.written)
            hand_of[token.page, token.locus] = token.hand

    for name, table in (("as written", "as written"), ("q dropped, t as k", PROPOSAL)):
        repeats: Counter = Counter()
        words: Counter = Counter()
        for key, line in lines.items():
            read = [under(word, table) for word in line]
            hand = hand_of[key]
            words[hand] += len(read)
            repeats[hand] += sum(1 for a, b in zip(read, read[1:]) if a == b and len(a) >= 2)
        total = sum(words.values())
        print(f"  {name}: {sum(repeats.values())} in {total} words ({1e4 * sum(repeats.values()) / total:.1f} per 10 000); by hand: " + ", ".join(f"{hand} {1e4 * repeats[hand] / words[hand]:.1f}" for hand in sorted(words) if words[hand] >= 500))
    print("  the four languages of the proposal, whole texts: 4.6 to 12.7 per 10 000 (period_run.txt), in 270 of 297 texts")
    print()


def under(word: str, table: str) -> str:
    q_dropped, t_as_k = TABLES[table]
    if q_dropped and word.startswith("q"):
        word = word[1:]
    if t_as_k:
        word = word.replace("t", "k")
    return word


def one_word_two_ways() -> None:
    print("=== the three lines the proposal names, as its table leaves them")
    for block in PACK["leaf_project"]:
        for line in block["lines"]:
            if line["locus"] not in NAMED_LINES:
                continue
            read = [under(word, PROPOSAL) for word in line["words"]]
            count, start = most_alike(starts_of(line["words"], PROPOSAL))
            alike = [word for word, s in zip(read, starts_of(line["words"], PROPOSAL)) if s == start]
            closed = [re.sub(r"e+", "e", word) for word in alike]
            print(f"  {line['locus']}: " + " ".join(read))
            print(f"      alike {count}: {' '.join(alike)}; different words {len(set(alike))}; with every run of e closed to one e: {len(set(closed))} ({' '.join(sorted(set(closed)))})")


if __name__ == "__main__":
    main()
