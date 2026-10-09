"""
Do f and p keep to one of the two inside a paragraph? (the chapter "Kolo je dešifrovací pomůcka" of
remotefox_analyza_spojeni_dokumentu.md, trial 9; RemoteFox, 9. 10. 2026: "maybe the quarters can be told from
the text by how they alternate". On f66r the first two paragraphs are written with p and the next two with f,
and the row of the wheel of f57v has f in one half and p in the other.)

Measure   Every f and p of the paragraph text in order (cfh counts as f, cph as p; a p or f that is the first
          glyph of a paragraph is left out, it is an ornament). Counted: neighbours inside one paragraph
          that are the same letter, and paragraphs of at least PURE such letters that have only one of the
          two.
Null      The f and p of one page dealt again among their places on that page, DEALS times. It keeps how
          much of each a page has, and so the habit of its hand, and breaks only the order.
Planted   The same text with a state: every paragraph draws f or p at the share of its page, and each of
          its letters follows the state with probability KEPT. The measure must see it.

Nothing is merged. Hands as the page headers give them ($H).

Run from data/:
PYTHONPATH=../scripts uv run --project .. python ../scripts/f_and_p_paragraphs.py > f_and_p_paragraphs_run.txt
"""

from __future__ import annotations

import random
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import PAGE_VAR
from q_marker import tokenize
from q_marker import PAGE_HEADER
from dataclasses import dataclass

TRANSLITERATION = Path("ZL3b-n.txt")
HOOKED = {"f": "f", "cfh": "f", "p": "p", "cph": "p"}
OTHER = {"f": "p", "p": "f"}
HANDS = ("1", "2", "3", "4", "5")
PURE = 4
DEALS = 1000
KEPT = 0.8
SEED = 20261009


def main() -> None:
    paragraphs = read_paragraphs()
    print(f"paragraphs with f or p: {sum(bool(paragraph.letters) for paragraph in paragraphs)} of {len(paragraphs)}\n")

    print("== the manuscript ==")
    told(paragraphs, "all hands")
    for hand in HANDS:
        told([paragraph for paragraph in paragraphs if paragraph.hand == hand], f"hand {hand}")
    print()

    print(f"== planted: every paragraph has a state and its letters keep it with probability {KEPT} ==")
    told(planted(paragraphs, random.Random(SEED)), "all hands")


def told(paragraphs: list[Paragraph], said: str) -> None:
    letters = [letter for paragraph in paragraphs for letter in paragraph.letters]
    same, pairs = same_neighbours(paragraphs)
    only, long = pure(paragraphs)
    if not pairs or not long:
        print(f"  {said}: too little ({len(letters)} letters)")
        return

    deals = [dealt(paragraphs, random.Random(SEED + number)) for number in range(DEALS)]
    null_same = [same_neighbours(deal)[0] for deal in deals]
    null_only = [pure(deal)[0] for deal in deals]
    print(f"  {said}: p {letters.count('p')}, f {letters.count('f')}")
    print(f"    neighbours the same: {same} of {pairs} ({same / pairs:.1%}); dealt again {sum(null_same) / DEALS / pairs:.1%}, as many or more in {sum(count >= same for count in null_same)} of {DEALS}")
    print(f"    paragraphs of {PURE} and more with only one of the two: {only} of {long}; dealt again {sum(null_only) / DEALS:.1f}, as many or more in {sum(count >= only for count in null_only)} of {DEALS}")


def read_paragraphs() -> list[Paragraph]:
    """
    The paragraphs of the book, each as its page, its hand and its f and p in order.
    """
    paragraphs: list[Paragraph] = []
    letters: list[str] = []
    page, hand, opens = "", "?", True
    for raw in TRANSLITERATION.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            if letters or not opens:
                paragraphs.append(Paragraph(page, hand, letters))
            letters, opens = [], True
            hand = dict(PAGE_VAR.findall(header.group(2))).get("H", "?")
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue

        page, text = locus.group(1), locus.group(6)
        for place, word in enumerate(tokenize(text)):
            glyphs = GLYPHS.findall(word)
            if opens and place == 0 and glyphs[0] in HOOKED:
                glyphs = glyphs[1:]
            letters.extend(HOOKED[glyph] for glyph in glyphs if glyph in HOOKED)

        opens = False
        if "<$>" in text:
            paragraphs.append(Paragraph(page, hand, letters))
            letters, opens = [], True

    if letters or not opens:
        paragraphs.append(Paragraph(page, hand, letters))

    return paragraphs


def same_neighbours(paragraphs: list[Paragraph]) -> tuple[int, int]:
    same = pairs = 0
    for paragraph in paragraphs:
        for one, other in zip(paragraph.letters, paragraph.letters[1:]):
            pairs += 1
            same += one == other

    return same, pairs


def pure(paragraphs: list[Paragraph]) -> tuple[int, int]:
    long = [paragraph for paragraph in paragraphs if len(paragraph.letters) >= PURE]
    return sum(len(set(paragraph.letters)) == 1 for paragraph in long), len(long)


def dealt(paragraphs: list[Paragraph], rng: random.Random) -> list[Paragraph]:
    """
    The same paragraphs with the f and p of every page dealt again among their places on that page.
    """
    of_page: dict[str, list[str]] = {}
    for paragraph in paragraphs:
        of_page.setdefault(paragraph.page, []).extend(paragraph.letters)
    for letters in of_page.values():
        rng.shuffle(letters)

    again, taken = [], dict.fromkeys(of_page, 0)
    for paragraph in paragraphs:
        start = taken[paragraph.page]
        taken[paragraph.page] = start + len(paragraph.letters)
        again.append(Paragraph(paragraph.page, paragraph.hand, of_page[paragraph.page][start : taken[paragraph.page]]))

    return again


def planted(paragraphs: list[Paragraph], rng: random.Random) -> list[Paragraph]:
    of_page: dict[str, list[str]] = {}
    for paragraph in paragraphs:
        of_page.setdefault(paragraph.page, []).extend(paragraph.letters)

    with_state = []
    for paragraph in paragraphs:
        letters = of_page[paragraph.page]
        state = "f" if letters and rng.random() < letters.count("f") / len(letters) else "p"
        with_state.append(Paragraph(paragraph.page, paragraph.hand, [state if rng.random() < KEPT else OTHER[state] for _ in paragraph.letters]))

    return with_state


@dataclass
class Paragraph:
    page: str
    hand: str
    letters: list[str]


if __name__ == "__main__":
    main()
