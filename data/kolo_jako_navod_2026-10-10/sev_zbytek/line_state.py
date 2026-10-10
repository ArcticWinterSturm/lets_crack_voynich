"""
Is the choice among nothing, o, qo, y before a tall sign set for a whole line?

Words after -y that are nothing, o, qo or y and then a tall sign (raw words). For every page: how often two such
words of one line carry the same start, against two such words of the same page from different lines; and the same
after the starts are dealt anew among those words inside the page (SHUFFLES times), which keeps the page and the
number of such words in every line. Also with the tall sign held (k only).

Run: python3 line_state.py
"""

from __future__ import annotations

import random
from collections import Counter

import seamlib as s

TALL = ("k", "t", "p", "f")
SHUFFLES = 400
SEED = 20261010


def kind(word: tuple[str, ...]):
    for head in (("q", "o"), ("o",), ("y",), ()):
        if word[: len(head)] == head and len(word) > len(head) and word[len(head)] in TALL:
            return "".join(head) or "nic", word[len(head)]
    return None


def agreement(pages: dict[str, list[list[str]]]) -> tuple[float, float]:
    same_line = same_line_all = other_line = other_line_all = 0
    for lines in pages.values():
        for number, line in enumerate(lines):
            counts = Counter(line)
            size = len(line)
            same_line_all += size * (size - 1) // 2
            same_line += sum(times * (times - 1) // 2 for times in counts.values())
        totals = Counter(start for line in lines for start in line)
        everything = sum(totals.values())
        all_pairs = everything * (everything - 1) // 2
        all_same = sum(times * (times - 1) // 2 for times in totals.values())
        inside_pairs = sum(len(line) * (len(line) - 1) // 2 for line in lines)
        inside_same = sum(sum(times * (times - 1) // 2 for times in Counter(line).values()) for line in lines)
        other_line_all += all_pairs - inside_pairs
        other_line += all_same - inside_same
    return same_line / same_line_all, other_line / other_line_all


def main() -> None:
    rng = random.Random(SEED)
    lines = s.text_lines()
    for hands in ("1", "2", "3", "5", "123"):
        for only in (None, "k"):
            pages: dict[str, list[list[str]]] = {}
            for line in lines:
                if line["hand"] not in hands:
                    continue
                words = [tuple(word) for word in line["raw"]]
                found = []
                for before, word in zip(words, words[1:]):
                    got = kind(word)
                    if got and len(before) > 1 and before[-1] == "y" and (only is None or got[1] == only):
                        found.append(got[0])
                pages.setdefault(line["page"], []).append(found)
            real = agreement(pages)
            dealt = []
            for _ in range(SHUFFLES):
                mixed = {}
                for page, page_lines in pages.items():
                    pool = [start for line in page_lines for start in line]
                    rng.shuffle(pool)
                    cut, place = [], 0
                    for line in page_lines:
                        cut.append(pool[place : place + len(line)])
                        place += len(line)
                    mixed[page] = cut
                dealt.append(agreement(mixed)[0])
            mean = sum(dealt) / len(dealt)
            print(f"hands {hands:3} tall {only or 'any':3}: same start in one line {real[0]:.3f}, in different lines of the page {real[1]:.3f}; starts dealt anew inside the page: {mean:.3f} on average, at least the real value in {sum(value >= real[0] for value in dealt)} of {SHUFFLES}")


if __name__ == "__main__":
    main()
