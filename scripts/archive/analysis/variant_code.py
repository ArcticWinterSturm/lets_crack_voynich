"""
Is there a message in the free variants (k/t, ch/sh, ain/aiin, e/ee), read without any alignment?

The free variants are the one place where the scribe's choice is predicted by nothing (FAKTA B2), which is also
what a hidden channel looks like. The old test (bit_channel.py, FAKTA B8) looked for a code of fixed length by
aligning groups of bits, and one lost bit in a hundred blinded it. A code of letters in bits, of any length,
makes the next bit predictable from the bits before it whatever the alignment, and a lost or doubled bit spoils
only the next few places.

Measure   The stream of a variant over the words that have it, in reading order inside the page; plug-in
          H(bit | k bits before) for k up to ORDER; gain(k) = H(bit | 1 before) - H(bit | k before).
Nulls     (a) chains of the first order (the inertia of the hand, FAKTA B3) with the transitions of each page;
          pages with few bits use the transitions of the hand. (b) The bits of every line in random order: what
          the make-up of the line gives (a line has its own share of t, of aiin) without any order.
Planted   A Latin text in bits, written into the same places page after page: five bits a letter, and a prefix
          code where common letters are short (Huffman); with 0, 2 and 5 % of the bits lost or doubled.
          Measured against both nulls: the conclusion stands on null (b), so the planted code must show there.
Text      Raw EVA of the text of paragraphs (the variants are what is measured, nothing is merged), words with
          a rare or unreadable glyph left out, hands 1, 2 and 3.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/variant_code.py > variant_code_run.txt
"""

from __future__ import annotations

import heapq
import corpus
import numpy as np
import unicodedata
from pathlib import Path
from collections import Counter
from collections.abc import Callable

ORDER = 9
SHOWN = (2, 4, 6, 9)
RUNS = 200
MIXED = 100
SLIPS = (0.0, 0.02, 0.05)
HANDS = ("1", "2", "3")
PAGE_FLOOR = 60
PLAIN = "latin_platearius_practica"

Word = tuple[str, ...]
Pages = list[np.ndarray]


def main() -> None:
    rng = np.random.default_rng(13)
    latin = letters_of(PLAIN)
    codes = {"five bits a letter": fixed_code(latin), "prefix code": prefix_code(latin)}
    print(f"gain(k) = H(bit | 1 before) - H(bit | k before), bits; above first-order chains (sd) and against the bits of every line in random order; k = {SHOWN}")
    for hand in HANDS:
        pages = pages_of(hand)
        print(f"\n== hand {hand}: {len(pages)} pages, {sum(len(page) for page in pages)} words")
        for name, value in VARIANTS.items():
            bits, lines = stream_of(pages, value)
            size = sum(len(page) for page in bits)
            print(f"{name}: {size} bits in {sum(len(np.unique(page)) for page in lines)} lines, the second form {sum(int(page.sum()) for page in bits) / size:.0%}")
            print(f"   text, above chains:           {above_chains(bits, rng)}")
            print(f"   text, against lines mixed:    {against_mixed(bits, lines, rng)}")
            for label, code in codes.items():
                for slip in SLIPS:
                    made = planted(bits, latin, code, slip, rng)
                    print(f"   planted {label}, {slip:.0%} slips, above chains: {above_chains(made, rng)}")
                    print(f"   planted {label}, {slip:.0%} slips, against lines mixed: {against_mixed(made, lines, rng)}")


def pages_of(hand: str) -> list[list[tuple[str, Word]]]:
    pages: dict[str, list[tuple[str, Word]]] = {}
    for token in corpus.tokens():
        if token.kind == "P" and token.hand == hand and token.noise == "-":
            pages.setdefault(token.page, []).append((token.locus, corpus.glyphs_of(token.written, False)))

    return list(pages.values())


def stream_of(pages: list[list[tuple[str, Word]]], value: Callable[[Word], int | None]) -> tuple[Pages, Pages]:
    """
    The bits of the variant page by page, and for every bit the number of its line inside the page.
    """
    bits, lines = [], []
    for page in pages:
        found = [(locus, value(word)) for locus, word in page]
        found = [(locus, bit) for locus, bit in found if bit is not None]
        if not found:
            continue

        numbers = {locus: i for i, locus in enumerate(dict.fromkeys(locus for locus, _ in found))}
        bits.append(np.array([bit for _, bit in found], dtype=int))
        lines.append(np.array([numbers[locus] for locus, _ in found]))

    return bits, lines


def above_chains(bits: Pages, rng: np.random.Generator) -> str:
    seen = gains(bits)
    null = np.array([gains(chains(bits, rng)) for _ in range(RUNS)])
    mean, spread = null.mean(0), null.std(0)
    return "  ".join(f"k={k}: {seen[k - 1] - mean[k - 1]:+.4f} ({(seen[k - 1] - mean[k - 1]) / spread[k - 1]:+.1f} sd)" for k in SHOWN)


def against_mixed(bits: Pages, lines: Pages, rng: np.random.Generator) -> str:
    seen = gains(bits)
    null = np.array([gains(mixed_in_lines(bits, lines, rng)) for _ in range(MIXED)])
    mean, spread = null.mean(0), null.std(0)
    return "  ".join(f"k={k}: {seen[k - 1]:+.4f} against {mean[k - 1]:+.4f} ({(seen[k - 1] - mean[k - 1]) / spread[k - 1]:+.1f} sd)" for k in SHOWN)


def gains(bits: Pages) -> np.ndarray:
    """
    H(bit | 1 before) - H(bit | k before) for k = 1..ORDER; contexts do not cross the page.
    """
    tables = [np.zeros((2**k, 2)) for k in range(1, ORDER + 1)]
    for page in bits:
        if len(page) <= ORDER:
            continue

        history = np.zeros(len(page) - ORDER, dtype=int)
        for k in range(1, ORDER + 1):
            history = history + (page[ORDER - k : len(page) - k] << (k - 1))
            np.add.at(tables[k - 1], (history, page[ORDER:]), 1)

    entropies = []
    for table in tables:
        rows = table.sum(1, keepdims=True)
        with np.errstate(divide="ignore", invalid="ignore"):
            entropies.append(-np.where(table > 0, table * np.log2(table / rows), 0.0).sum() / table.sum())

    return np.array([entropies[0] - h for h in entropies])


def chains(bits: Pages, rng: np.random.Generator) -> Pages:
    whole = np.ones((2, 2))
    for page in bits:
        np.add.at(whole, (page[:-1], page[1:]), 1)

    out = []
    for page in bits:
        steps = whole
        if len(page) >= PAGE_FLOOR:
            steps = whole / whole.sum() * 4
            np.add.at(steps, (page[:-1], page[1:]), 1)

        to_second = steps[:, 1] / steps.sum(1)
        made = np.empty(len(page), dtype=int)
        made[0] = page[0]
        draws = rng.random(len(page))
        for place in range(1, len(page)):
            made[place] = draws[place] < to_second[made[place - 1]]

        out.append(made)

    return out


def mixed_in_lines(bits: Pages, lines: Pages, rng: np.random.Generator) -> Pages:
    out = []
    for page, numbers in zip(bits, lines):
        made = np.empty_like(page)
        made[np.argsort(numbers, kind="stable")] = page[np.lexsort((rng.random(len(page)), numbers))]
        out.append(made)

    return out


def planted(bits: Pages, text: str, code: dict[str, list[int]], slip: float, rng: np.random.Generator) -> Pages:
    need = sum(len(page) for page in bits)
    stream: list[int] = []
    for letter in text:
        if len(stream) > need * 1.3:
            break

        stream.extend(code[letter])

    slipped = []
    for bit, chance in zip(stream, rng.random(len(stream))):
        if chance < slip / 2:
            continue

        slipped.append(bit)
        if chance > 1 - slip / 2:
            slipped.append(bit)

    written = np.array(slipped[:need])
    out, at = [], 0
    for page in bits:
        out.append(written[at : at + len(page)])
        at += len(page)

    return out


def fixed_code(text: str) -> dict[str, list[int]]:
    return {letter: [(i >> k) & 1 for k in range(4, -1, -1)] for i, letter in enumerate(sorted(set(text)))}


def prefix_code(text: str) -> dict[str, list[int]]:
    heap = [(n, i, {letter: []}) for i, (letter, n) in enumerate(Counter(text).items())]
    heapq.heapify(heap)
    serial = len(heap)
    while len(heap) > 1:
        a, _, left = heapq.heappop(heap)
        b, _, right = heapq.heappop(heap)
        joined = {letter: [0] + code for letter, code in left.items()}
        joined.update({letter: [1] + code for letter, code in right.items()})
        heapq.heappush(heap, (a + b, serial, joined))
        serial += 1

    return heap[0][2]


def letters_of(name: str) -> str:
    raw = Path(f"period/{name}.txt").read_text(errors="ignore").lower()
    return "".join(c for c in unicodedata.normalize("NFD", raw) if "a" <= c <= "z")


def tall(word: Word) -> int | None:
    for glyph in word:
        if glyph in ("k", "ckh"):
            return 0

        if glyph in ("t", "cth"):
            return 1

    return None


def bench(word: Word) -> int | None:
    for glyph in word:
        if glyph in ("ch", "sh"):
            return int(glyph == "sh")

    return None


def strokes(word: Word) -> int | None:
    if len(word) >= 3 and word[-1] in ("n", "r") and word[-3] == "a" and word[-2] in ("i", "ii"):
        return int(word[-2] == "ii")

    return None


def first_run_of_e(word: Word) -> int | None:
    run = 0
    for glyph in word + ("",):
        if glyph == "e":
            run += 1
        elif run:
            break

    return run - 1 if run in (1, 2) else None


VARIANTS = {"k / t": tall, "ch / sh": bench, "ain / aiin": strokes, "e / ee": first_run_of_e}


if __name__ == "__main__":
    main()
