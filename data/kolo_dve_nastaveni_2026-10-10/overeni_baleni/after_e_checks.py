"""
Is the wheel-free variant 'ZERO | after_e' on f66r a property of the blocks or of neighbouring lines?

Measure: columns (word number) in which two lines have the same glyph right after their
first run of e.

1. f66r in one reading (the project's, all 32 lines): pairs of neighbouring lines inside a
   block of the project against neighbouring lines across a block boundary and against lines
   that are not neighbours.
2. Null (a) for the held-out blocks with more draws, in three forms.
3. Every other page with at least MINIMUM two-line blocks (lines 1+2, 3+4, ... of each
   paragraph): the same measure against (i) the column shuffle and (ii) the lines of the page
   dealt anew among its blocks. Where f66r stands among them, with its own blocks and with the
   same mechanical pairing.
4. Which glyphs make the agreeing columns of f66r.

Run: python3 after_e_checks.py [draws]
"""

from __future__ import annotations

import sys
import json
import random
from attack import Page
from verify import PACK
from verify import Line
from verify import Block
from verify import DESIGN
from attack import dealt_lines
from verify import line_pairs
from verify import same_value
from verify import after_e_raw
from verify import column_pairs
from verify import project_blocks
from attack import paragraph_pages
from verify import HELDOUT_PROJECT
from verify import agreeing_columns
from verify import shuffled_columns
from attack import shuffled_but_first
from verify import transcript_blocks
from verify import HELDOUT_TRANSCRIPT
from attack import overlap_shuffled_score
from collections import Counter

MINIMUM = 6


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    pack = json.loads(PACK.read_text())
    transcript = transcript_blocks(pack)
    project = project_blocks(pack)
    design = [transcript[name] for name in DESIGN]
    heldout = [transcript[name] for name in HELDOUT_TRANSCRIPT] + [project[name] for name in HELDOUT_PROJECT]

    print("== 1. f66r in the project's reading: neighbours inside a block, neighbours across a boundary, others ==")
    leaf = [(block["column_word"], line["locus"], tuple(line["words"])) for block in pack["leaf_project"] for line in block["lines"] if line["words"]]
    tallies = {"neighbours inside a block": [0, 0], "neighbours across a block boundary": [0, 0], "not neighbours, same block": [0, 0], "not neighbours, different blocks": [0, 0]}
    for number, (block, _, words) in enumerate(leaf):
        for other_number in range(number + 1, len(leaf)):
            other_block, _, other_words = leaf[other_number]
            near = "neighbours" if other_number == number + 1 else "not neighbours"
            if near == "neighbours":
                kind = "neighbours inside a block" if block == other_block else "neighbours across a block boundary"
            else:
                kind = "not neighbours, same block" if block == other_block else "not neighbours, different blocks"

            tallies[kind][0] += sum(1 for one, other in zip(words, other_words) if same_value(after_e_raw(one, ""), after_e_raw(other, "")))
            tallies[kind][1] += min(len(words), len(other_words))
    for kind, (agreeing, pairs) in tallies.items():
        print(f"   {kind}: {agreeing} of {pairs} = {agreeing / pairs:.3f}")
    print()

    print(f"== 2. null (a) for the held-out blocks, {draws} draws ==")
    real = agreeing_columns(heldout, after_e_raw)
    rng = random.Random(4040)
    print_null("every line shuffled", real, [agreeing_columns(shuffled_columns(heldout, rng), after_e_raw) for _ in range(draws)])
    print_null("every line but the first of its block shuffled", real, [agreeing_columns(shuffled_but_first(heldout, rng), after_e_raw) for _ in range(draws)])
    print_null("only the compared columns shuffled, pair by pair", real, [overlap_shuffled_score(heldout, after_e_raw, rng) for _ in range(draws)])
    print_null("lines dealt anew among the blocks", real, [agreeing_columns(dealt_lines(heldout, rng), after_e_raw) for _ in range(draws)])
    print()

    print("== 3. whole pages as two-line blocks of neighbouring lines ==")
    pages = paragraph_pages()
    shuffles = max(500, draws // 20)
    judged = []
    for page in pages:
        blocks = two_line_blocks(page)
        if len(blocks) < MINIMUM:
            continue

        judged.append((page, blocks) + judged_page(blocks, shuffles, rng))
    others = [one for one in judged if one[0].name != "f66r"]
    print(f"pages with at least {MINIMUM} two-line blocks: {len(judged)}; {shuffles} draws per page and null")
    for label, chosen in (
        ("all other pages", others),
        ("language B", [one for one in others if one[0].language == "B"]),
        ("language A", [one for one in others if one[0].language == "A"]),
    ):
        print_pages(label, chosen)
    for page, blocks, real, column_mean, column_share, line_mean, line_share in judged:
        if page.name == "f66r":
            print(f"   f66r paired mechanically (lines 1+2, 3+4, ... of each paragraph): {real} of {column_pairs(blocks)}; "
                  f"column shuffle mean {column_mean:.2f} share {column_share:.4f}; lines dealt mean {line_mean:.2f} share {line_share:.4f}")
    for label, blocks in (("f66r held-out blocks", heldout), ("f66r all twelve blocks", design + heldout)):
        real, column_mean, column_share, line_mean, line_share = judged_page(blocks, draws, rng)
        ratio_columns = sum(1 for one in others if one[2] >= real / column_mean * one[3]) / len(others)
        ratio_lines = sum(1 for one in others if one[2] >= real / line_mean * one[5]) / len(others)
        print(f"   {label}: {real} of {column_pairs(blocks)}; column shuffle mean {column_mean:.2f} share {column_share:.4f}; lines dealt mean {line_mean:.2f} share {line_share:.4f}")
        print(f"      other pages with agreeing / column-shuffle mean at least {real / column_mean:.2f}: {ratio_columns:.4f}; with agreeing / lines-dealt mean at least {real / line_mean:.2f}: {ratio_lines:.4f}")
    print()

    print("== 4. the glyphs of the agreeing columns of f66r, all twelve blocks ==")
    glyphs = Counter()
    carried = Counter()
    for block in design + heldout:
        for first, second in line_pairs(block):
            for one, other in zip(first.groups, second.groups):
                if same_value(after_e_raw(one, ""), after_e_raw(other, "")):
                    glyphs[after_e_raw(one, "")] += 1
        for line in block.lines:
            carried.update(after_e_raw(group, "") or "-" for group in line.groups)
    print("   agreeing columns by glyph:", dict(glyphs.most_common()))
    print("   glyph after the first run of e over all groups ('-' = none):", dict(carried.most_common()))


def two_line_blocks(page: Page) -> list[Block]:
    return [
        Block(paragraph[number][0], (Line("", paragraph[number][1]), Line("", paragraph[number + 1][1])))
        for paragraph in page.paragraphs
        for number in range(0, len(paragraph) - 1, 2)
    ]


def judged_page(blocks: list[Block], shuffles: int, rng: random.Random) -> tuple[int, float, float, float, float]:
    """
    Returns:
        Agreeing columns, then mean and share (draws at least as high, the real one counted)
        for the column shuffle and for the lines dealt anew among the blocks.
    """
    real = agreeing_columns(blocks, after_e_raw)
    columns = [agreeing_columns(shuffled_but_first(blocks, rng), after_e_raw) for _ in range(shuffles)]
    lines = [agreeing_columns(dealt_lines(blocks, rng), after_e_raw) for _ in range(shuffles)]

    return (real, sum(columns) / shuffles, share_of(real, columns), sum(lines) / shuffles, share_of(real, lines))


def share_of(real: int, draws: list[int]) -> float:
    return (sum(1 for value in draws if value >= real) + 1) / (len(draws) + 1)


def print_pages(label: str, judged: list[tuple]) -> None:
    if not judged:
        return

    real = sum(one[2] for one in judged)
    pairs = sum(column_pairs(one[1]) for one in judged)
    column_mean = sum(one[3] for one in judged)
    line_mean = sum(one[5] for one in judged)
    print(f"   {label}: {len(judged)} pages, {pairs} column pairs, agreeing {real} = {real / pairs:.3f}; "
          f"column-shuffle mean {column_mean:.1f} (ratio {real / column_mean:.3f}); lines-dealt mean {line_mean:.1f} (ratio {real / line_mean:.3f})")
    for level in (0.001, 0.005, 0.0186, 0.05, 0.5):
        print(f"      pages with a share of at most {level}: column shuffle {sum(1 for one in judged if one[4] <= level) / len(judged):.3f}, "
              f"lines dealt {sum(1 for one in judged if one[6] <= level) / len(judged):.3f}")


def print_null(label: str, real: int, draws: list[int]) -> None:
    mean = sum(draws) / len(draws)
    print(f"   {label}: mean {mean:.2f}, share >= {real}: {share_of(real, draws):.4f}")


if __name__ == "__main__":
    main()
