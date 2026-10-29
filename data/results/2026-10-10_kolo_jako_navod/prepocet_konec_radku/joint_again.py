"""
The joint 'start of a line, end of the same line' once more, with -g counted with -m, and with one deal that
keeps more fixed: the end forms move only among the lines of the same page that are as full (lines of the
page with at least the middle number of words of its lines, and the shorter ones, apart).

Lines: those that neither open nor close a paragraph (corpus.paragraph_tokens()), the word as written.

Run from data/: PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python <this>
"""

from __future__ import annotations

import random
import corpus
from collections import defaultdict

DEALS = 2000
STARTS = {"q": lambda word: word.startswith("q"), "p": lambda word: word.startswith("p"), "s (not sh)": lambda word: word.startswith("s") and not word.startswith("sh"), "o": lambda word: word.startswith("o"), "y": lambda word: word.startswith("y"), "d": lambda word: word.startswith("d"), "ch, sh": lambda word: word.startswith(("ch", "sh")), "t, k": lambda word: word.startswith(("t", "k"))}
ENDS = {"-m": lambda word: word.endswith("m"), "-m or -g": lambda word: word.endswith(("m", "g")), "-ly, -ry": lambda word: word.endswith(("ly", "ry"))}


def main() -> None:
    paragraphs = corpus.paragraph_tokens()
    inner = [(line[0].hand, line[0].page, [token.written for token in line]) for paragraph in paragraphs for place, line in enumerate(paragraph) if 0 < place < len(paragraph) - 1]
    print(f"lines that neither open nor close a paragraph: {len(inner)}; with 3+ words {sum(1 for _, _, words in inner if len(words) >= 3)}")
    rng = random.Random(81)
    for group, hands in (("all hands", "12345"), ("hand 1", "1"), ("hands 2 and 3", "23")):
        chosen = [line for line in inner if line[0] in hands]
        middle = {}
        for page in {page for _, page, _ in chosen}:
            sizes = sorted(len(words) for _, p, words in chosen if p == page)
            middle[page] = sizes[len(sizes) // 2]
        cells = {"inside pages": defaultdict(list), "inside pages, among lines as full": defaultdict(list)}
        for index, (_, page, words) in enumerate(chosen):
            cells["inside pages"][page].append(index)
            cells["inside pages, among lines as full"][(page, len(words) >= middle[page])].append(index)
        for end_name, ends_so in ENDS.items():
            flags = [ends_so(words[-1]) for _, _, words in chosen]
            for start_name, starts_so in STARTS.items():
                marks = [starts_so(words[0]) for _, _, words in chosen]
                seen = sum(1 for a, b in zip(marks, flags) if a and b)
                said = f"{group:14} begins with {start_name:10} ends in {end_name:9}: {seen:3} of {sum(marks):4} lines"
                for deal, groups in cells.items():
                    total = reach = low = 0
                    for _ in range(DEALS):
                        count = 0
                        for places in groups.values():
                            values = [flags[i] for i in places]
                            rng.shuffle(values)
                            count += sum(1 for i, value in zip(places, values) if value and marks[i])
                        total += count
                        reach += count >= seen
                        low += count <= seen
                    said += f" | {deal}: {total / DEALS:5.1f}, reach {1000 * reach / DEALS:4.0f}, as low {1000 * low / DEALS:4.0f} of 1000"
                print(said)


if __name__ == "__main__":
    main()
