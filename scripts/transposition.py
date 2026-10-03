from __future__ import annotations

import math
import random
from pathlib import Path
from variants import merge
from collections import Counter
from q_marker import read_lines
from variants import FREE_VARIANTS
from markov_match import load_corpora

TOP = 200
LINE = 10
PAGE_LINES = 25
SHUFFLES = 5


def main() -> None:
    variants = dict(FREE_VARIANTS, sh="ch")
    voynich_pages = voynich_b_pages(variants)
    latin = load_corpora()["Latin"]
    latin_pages = paginate(latin)
    transposed_pages = paginate(transpose_by_columns(latin, rows=LINE, columns=9))

    print("dependence between word pairs (mutual information above shuffled text, millibits)")
    print(f"  {'pair':<22} {'Latin':>8} {'Latin transposed':>17} {'Voynich B':>10}")
    for label, pairs in pair_kinds():
        row = [dependence(pages, pairs) for pages in (latin_pages, transposed_pages, voynich_pages)]
        print(f"  {label:<22} {row[0]:8.0f} {row[1]:17.0f} {row[2]:10.0f}")


def pair_kinds():
    yield "vertical (line below)", "vertical"
    for distance in (1, 2, 3, 4, 5, 6, 8, 10, 12):
        yield f"horizontal, {distance} apart", distance


def voynich_b_pages(variants: dict[str, str]) -> list[list[list[str]]]:
    pages: dict[str, list[list[str]]] = {}
    for line in read_lines(Path("ZL3b-n.txt")):
        if line.locus_type == "P" and line.language == "B":
            pages.setdefault(line.page, []).append([merge(w, variants) for w in line.words])
    return list(pages.values())


def paginate(words: list[str]) -> list[list[list[str]]]:
    lines = [words[i : i + LINE] for i in range(0, len(words) - LINE + 1, LINE)]
    return [lines[i : i + PAGE_LINES] for i in range(0, len(lines), PAGE_LINES)]


def transpose_by_columns(words: list[str], rows: int, columns: int) -> list[str]:
    """
    Write each block of rows*columns words into a table row by row, read it out column by column.

    Original neighbours in a row end up `rows` positions apart, i.e. directly
    below each other once the output is broken into lines of `rows` words.
    """
    size = rows * columns
    output = []
    for start in range(0, len(words) - size + 1, size):
        block = words[start : start + size]
        table = [block[r * columns : (r + 1) * columns] for r in range(rows)]
        output.extend(table[r][c] for c in range(columns) for r in range(rows))
    return output


def dependence(pages: list[list[list[str]]], kind) -> float:
    vocabulary = {w for w, _ in Counter(w for page in pages for line in page for w in line).most_common(TOP)}
    real = mutual_information(collect_pairs(pages, kind, vocabulary))
    rng = random.Random(408)
    shuffled = []
    for _ in range(SHUFFLES):
        shuffled.append(mutual_information(collect_pairs([shuffle_page(p, rng) for p in pages], kind, vocabulary)))
    return 1000 * (real - sum(shuffled) / len(shuffled))


def shuffle_page(page: list[list[str]], rng: random.Random) -> list[list[str]]:
    words = [w for line in page for w in line]
    rng.shuffle(words)
    shuffled, position = [], 0
    for line in page:
        shuffled.append(words[position : position + len(line)])
        position += len(line)
    return shuffled


def collect_pairs(pages: list[list[list[str]]], kind, vocabulary: set[str]) -> list[tuple[str, str]]:
    def label(word: str) -> str:
        return word if word in vocabulary else "<other>"

    pairs = []
    for page in pages:
        if kind == "vertical":
            for upper, lower in zip(page, page[1:]):
                pairs.extend((label(a), label(b)) for a, b in zip(upper, lower))
            continue

        stream = [w for line in page for w in line]
        pairs.extend((label(a), label(b)) for a, b in zip(stream, stream[kind:]))
    return pairs


def mutual_information(pairs: list[tuple[str, str]]) -> float:
    joint = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


if __name__ == "__main__":
    main()
