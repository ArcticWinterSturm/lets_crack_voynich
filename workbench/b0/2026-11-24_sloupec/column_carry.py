"""
H1: a special sign of the column (169, x, 172, 195 on f66r; 140, 192, 164 on f49v) means "the setting does not
change, go on": the line beside it continues the line above it. Text only, no wheel.

Prediction (registered before this run; the direction came from probe A, where it was seen after looking, p 0.011
and 0.001): on f66r the lines with a special sign are more like the line above them than the other lines are,
under both assignments; on f49v, an independent witness, the same direction, one-sided p < 0.05 under the shuffled
column. f49v has only three such transitions inside a paragraph (two without a first line), so it can confirm
only a strong effect.

Measures  between a line and the line above it, inside one paragraph (a transition across a paragraph boundary is
          left out), on the letters of the wheel (canon units, the first variant of every word):
            bigrams  (primary) shared pairs of adjacent letters inside words: sum of min counts / the smaller total
            words    Jaccard of the sets of words as written
            letters  1 - total variation of the distributions of letters
            pieces   Jaccard of the sets of pieces of two or more letters in the decompositions of fewest pieces
                     (box.wheel.envelope)
          D = mean over the transitions into lines with a special sign minus mean over the other transitions.
          Variant "no first": transitions from a first line of a paragraph left out too (H3).
Nulls     (1) the column shuffled over its positions (the special lines move), (2) the lines of text shuffled over
          the page (the special positions stay, the contents move), DRAWS each; one-sided p (larger).
Control   a planted text with the shape of the page (number and length of words of each line): every line draws a
          random setting (the beaks of discs 3 and 4 of 12|3|4 on random places of the row; the pieces on their rays,
          column_common.ray_items) and writes a share of its words from those pieces, the rest from pieces anywhere
          on rings 1, 3, 4; in the planted "carry" text a line with a special sign keeps the setting of the line
          above, in the planted "fresh" text it draws its own. carry must come out with p < 0.05, fresh must not;
          PLANTS texts each.
Sources   his readings (box.sources.f66r.lines, box.sources.manuscript.page("f49v")); f66r under both assignments
          (column_common), f49v sign f49v.(2k-1) beside line f49v.(2k).

Run from data/: PYTHONPATH=../scripts:../workbench/b0/2026-11-24_sloupec ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_sloupec/column_carry.py
"""

from __future__ import annotations

import random
import itertools
import statistics
from collections import Counter
from dataclasses import dataclass

import column_common as common
from box.wheel import envelope
from box.sources import manuscript

DRAWS = 5000
PLANT_DRAWS = 1000
PLANTS = 5
SHARE = 0.5
MEASURES = ("bigrams", "words", "letters", "pieces")
F49V_SPECIAL = ("@140;", "@192;", "@164;")


@dataclass(frozen=True, slots=True)
class Page:
    """A page as the test needs it: per line its words as (letters, lattice), the sign(s) beside each line, the paragraph of each line."""

    name: str
    lines: tuple[tuple[tuple[tuple[str, ...], tuple[tuple[int, ...], ...]], ...], ...]
    signs: tuple[tuple[str, ...], ...]
    paragraphs: tuple[int, ...]
    special: tuple[str, ...]


def main() -> None:
    print(__doc__.split("Measures")[0].strip())
    pages = [f66r_page("order"), f66r_page("height"), f49v_page()]
    rng = random.Random(1124)

    print("\n######## CONTROL (planted texts with the shape of f66r, order, and of f49v)")
    for page in (pages[0], pages[2]):
        for carry in (True, False):
            found = []
            for k in range(PLANTS):
                planted = plant(page, carry, random.Random(100 * k + carry))
                d, p = test(planted, "bigrams", "within", "column", PLANT_DRAWS, rng)
                found.append((d, p))
            print(
                f"   {page.name} planted {'carry' if carry else 'fresh'}: D (bigrams) {', '.join(f'{d:+.3f}' for d, _ in found)}; p {', '.join(f'{p:.3f}' for _, p in found)}"
            )

    print("\n######## MANUSCRIPT")
    for page in pages:
        lines = special_lines(page)
        print(f"\n== {page.name}: special lines {sorted(lines)} (paragraph first lines {sorted(first_lines(page))})")
        for measure in MEASURES:
            for variant in ("within", "no first"):
                d, p_column = test(page, measure, variant, "column", DRAWS, rng)
                _, p_lines = test(page, measure, variant, "lines", DRAWS, rng)
                print(
                    f"   {measure:<8} {variant:<9} D {d:+.3f}  p(column shuffled) {p_column:.3f}  p(lines shuffled) {p_lines:.3f}"
                )
        print("   per transition (bigrams), into line: similarity to the line above")
        matrix = similarities(page, "bigrams")
        shown = [
            line for line in range(2, len(page.lines) + 1) if page.paragraphs[line - 1] == page.paragraphs[line - 2]
        ]
        print(
            "   "
            + "  ".join(f"{line}{'*' if line in lines else ''}:{matrix[line - 2][line - 1]:.2f}" for line in shown)
        )


def f66r_page(assignment: str) -> Page:
    text = tuple(tuple((env.variants[0].letters, env.variants[0].edges) for env in line) for line in common.envelopes())
    by_line = common.signs_of_line(assignment)
    signs = tuple(tuple(sign.text for sign in by_line[line]) for line in range(1, common.LINES + 1))
    return Page(f"f66r {assignment}", text, signs, common.paragraph_of(), common.SPECIAL)


def f49v_page() -> Page:
    page = manuscript.page("f49v")[0]
    paragraphs, text = [], []
    for number, paragraph in enumerate(page.paragraphs):
        for line in paragraph:
            paragraphs.append(number)
            text.append(tuple((v.letters, v.edges) for v in (envelope.decompose(word).variants[0] for word in line)))
    labels = {line[0].locus: line[0].written for line in manuscript.page("f49v", kind="L").lines()}
    loci = [line[0].locus for paragraph in page.paragraphs for line in paragraph]
    signs = []
    for locus in loci:
        number = int(locus.split(".")[1])
        signs.append((labels[f"f49v.{number - 1}"],))
    return Page("f49v", tuple(text), tuple(signs), tuple(paragraphs), F49V_SPECIAL)


def special_lines(page: Page, signs: tuple[tuple[str, ...], ...] | None = None) -> frozenset[int]:
    signs = page.signs if signs is None else signs
    return frozenset(line for line, found in enumerate(signs, start=1) if any(s in page.special for s in found))


def first_lines(page: Page) -> frozenset[int]:
    return frozenset(
        line
        for line in range(1, len(page.lines) + 1)
        if line == 1 or page.paragraphs[line - 1] != page.paragraphs[line - 2]
    )


def transitions(page: Page, variant: str) -> list[int]:
    """The lines (2..n) whose transition from the line above counts: inside one paragraph; "no first": not from a first line."""
    firsts = first_lines(page)
    out = []
    for line in range(2, len(page.lines) + 1):
        if page.paragraphs[line - 1] != page.paragraphs[line - 2]:
            continue
        if variant == "no first" and line - 1 in firsts:
            continue
        out.append(line)
    return out


def test(page: Page, measure: str, variant: str, null: str, draws: int, rng: random.Random) -> tuple[float, float]:
    counted = transitions(page, variant)
    matrix = similarities(page, measure)
    sims = {line: matrix[line - 2][line - 1] for line in counted}
    observed = difference(sims, special_lines(page))
    if observed is None:
        return float("nan"), float("nan")

    flat = [sign for signs in page.signs for sign in signs]
    shape = [len(signs) for signs in page.signs]
    found = []
    for _ in range(draws):
        if null == "column":
            shuffled = rng.sample(flat, len(flat))
            at, signs = 0, []
            for size in shape:
                signs.append(tuple(shuffled[at : at + size]))
                at += size
            value = difference(sims, special_lines(page, tuple(signs)))
        else:
            order = rng.sample(range(len(page.lines)), len(page.lines))
            value = difference(
                {line: matrix[order[line - 2]][order[line - 1]] for line in counted}, special_lines(page)
            )
        if value is not None:
            found.append(value)
    return observed, (1 + sum(v >= observed for v in found)) / (1 + len(found))


def similarities(page: Page, measure: str) -> list[list[float]]:
    """The similarity of every pair of lines of a page (lines shuffled by the null keep their contents)."""
    features = [feature(line, measure) for line in page.lines]
    return [[similarity(a, b, measure) for b in features] for a in features]


def feature(line, measure: str):
    if measure == "bigrams":
        return Counter(pair for letters, _ in line for pair in itertools.pairwise(letters))
    if measure == "words":
        return frozenset(letters for letters, _ in line)
    if measure == "letters":
        return Counter(letter for word, _ in line for letter in word)
    return frozenset(piece for word in line for piece in fewest_pieces(*word) if len(piece) >= 2)


def difference(sims: dict[int, float], special: frozenset[int]) -> float | None:
    inside = [value for line, value in sims.items() if line in special]
    outside = [value for line, value in sims.items() if line not in special]
    if not inside or not outside:
        return None
    return statistics.mean(inside) - statistics.mean(outside)


def similarity(x, y, measure: str) -> float:
    """Two lines' features (feature) compared by the measure (see the module)."""
    if measure == "bigrams":
        return sum((x & y).values()) / max(1, min(sum(x.values()), sum(y.values())))
    if measure == "letters":
        nx, ny = sum(x.values()), sum(y.values())
        return 1 - sum(abs(x[k] / nx - y[k] / ny) for k in set(x) | set(y)) / 2
    return len(x & y) / max(1, len(x | y))


def fewest_pieces(letters: tuple[str, ...], edges) -> frozenset[tuple[str, ...]]:
    """Every piece of every decomposition of fewest pieces."""
    size = len(letters)
    least: list[int | None] = [None] * (size + 1)
    least[size] = 0
    for start in range(size - 1, -1, -1):
        options = [least[end] + 1 for end in edges[start] if least[end] is not None]
        least[start] = min(options) if options else None
    if least[0] is None:
        return frozenset()

    found, reach = set(), {0}
    for start in range(size):
        if start not in reach:
            continue
        for end in edges[start]:
            if least[end] is not None and least[end] + 1 == least[start]:
                found.add(letters[start:end])
                reach.add(end)
    return frozenset(found)


def plant(page: Page, carry: bool, rng: random.Random) -> Page:
    """A text with the shape of the page; settings drawn per line, kept on the special lines when carry (see the module)."""
    index = envelope.index()
    anywhere = sorted(
        {piece for key, found in common.item_pieces().items() if key[0] in common.OUTPUT_RINGS for piece in found}
    )
    special = special_lines(page)
    out, places = [], None
    for line, words in enumerate(page.lines, start=1):
        if places is None or not (carry and line in special):
            places = (rng.randrange(68), rng.randrange(68))
        hand = sorted(
            {piece for key in common.ray_items("12|3|4", places) for piece in common.item_pieces().get(key, ())}
        )
        planted = []
        for word, _ in words:
            letters_of_word = spell(hand if rng.random() < SHARE else anywhere, len(word), rng)
            planted.append((letters_of_word, envelope.lattice(letters_of_word, index)))
        out.append(tuple(planted))
    return Page(f"{page.name} planted", tuple(out), page.signs, page.paragraphs, page.special)


def spell(found: list[tuple[str, ...]], size: int, rng: random.Random) -> tuple[str, ...]:
    word: tuple[str, ...] = ()
    while len(word) < size:
        word += rng.choice([p for p in found if len(p) <= size - len(word)])
    return word


if __name__ == "__main__":
    main()
