"""
The counts of the words of rings 1 and 3 against the marks before them, with the lists; and the steps of the
count in the other circular texts of the book.

Run of e: the longest run of e in the word. Strokes: the longest run of i. Curves: e one, a bench two.
Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path

import label_pages
from curves import curves, longest_e, strokes

PACK = Path(__file__).parent.parent.parent / "isolog" / "pack.json"
DEALS = 20000


def main() -> None:
    pack = json.loads(PACK.read_text())
    rows = []
    for ring in ("ring1", "ring3"):
        found = pack[ring]
        for index, item in enumerate(found):
            if item["kind"] != "word":
                continue
            marks = []
            before = index - 1
            while before >= 0 and found[before]["kind"] == "mark":
                marks.append(found[before]["text"])
                before -= 1
            rows.append((ring, item["text"], list(reversed(marks)), item["middle"]))

    words = len(rows)
    after = [row for row in rows if row[2]]
    print(f"words of rings 1 and 3: {words}; right after marks: {len(after)}: " + ", ".join(f"[{' '.join(row[2])}] {row[1]}" for row in after))
    long_runs = [row for row in rows if longest_e(row[1]) >= 2]
    print(f"\nwords with ee or eee: {len(long_runs)}; after marks {sum(1 for row in long_runs if row[2])}: " + ", ".join(f"[{' '.join(row[2]) or 'word'}] {row[1]}" for row in long_runs))
    chance = math.comb(len(after), len(long_runs)) / math.comb(words, len(long_runs))
    print(f"   all of them after marks when {len(long_runs)} of the {words} words are picked blindly: {100 * chance:.2f} %")
    single = [row for row in rows if longest_e(row[1]) == 1]
    print(f"words with a single e (longest run one): {len(single)}; after marks {sum(1 for row in single if row[2])}: " + ", ".join(row[1] for row in single if row[2]) + " | after words: " + ", ".join(row[1] for row in single if not row[2]))
    none = [row for row in rows if longest_e(row[1]) == 0]
    print(f"words with no e: {len(none)}; after marks {sum(1 for row in none if row[2])}")

    pairs = [row for row in rows if len(row[2]) == 2]
    doubled = [row for row in pairs if longest_e(row[1]) == 2 or strokes(row[1]) == 2]
    print(f"\ngroups of two separate marks: {len(pairs)}; the word after them has ee or ii: {len(doubled)}: " + ", ".join(f"[{' '.join(row[2])}] {row[1]}" for row in doubled) + " | not: " + ", ".join(f"[{' '.join(row[2])}] {row[1]}" for row in pairs if row not in doubled))
    by_number = [row for row in after if len(row[2]) == max(longest_e(row[1]), strokes(row[1]))]
    print(f"number of marks in the group = run of e or of i in the word: {len(by_number)} of {len(after)}: " + ", ".join(f"[{' '.join(row[2])}] {row[1]}" for row in by_number))

    print("\nstretches from one group of marks to the next: curves of the words in order")
    for ring in ("ring1", "ring3"):
        stretch, shown = [], []
        for item in pack[ring]:
            if item["kind"] == "mark":
                if stretch:
                    shown.append(" ".join(f"{word}:{curves(word)}" for word in stretch))
                    stretch = []
            else:
                stretch.append(item["text"])
        if stretch:
            shown.append(" ".join(f"{word}:{curves(word)}" for word in stretch))
        print(f"   {ring}: " + " | ".join(shown))

    circles(label_pages.read())


def circles(pages: dict) -> None:
    print("\n== other circular texts of the book (loci of kind C, eight words and more, f57v left out): steps of the count of curves")
    rng = random.Random(2)
    down = up = pairs = 0
    dealt_down = dealt_up = 0.0
    texts = 0
    for page in pages.values():
        if page.name == "f57v":
            continue
        for line in page.lines:
            if not line.kind.startswith("C") or len(line.words) < 8:
                continue
            texts += 1
            counts = [curves("".join(word)) for word in line.words]
            for a, b in zip(counts, counts[1:]):
                pairs += 1
                down += b == a - 1
                up += b == a + 1
            for _ in range(50):
                dealt = rng.sample(counts, len(counts))
                dealt_down += sum(b == a - 1 for a, b in zip(dealt, dealt[1:])) / 50
                dealt_up += sum(b == a + 1 for a, b in zip(dealt, dealt[1:])) / 50
    print(f"   {texts} texts, {pairs} pairs of neighbours: one down {down}, one up {up}; the same words in shuffled order: {dealt_down:.1f} and {dealt_up:.1f}")


if __name__ == "__main__":
    main()
