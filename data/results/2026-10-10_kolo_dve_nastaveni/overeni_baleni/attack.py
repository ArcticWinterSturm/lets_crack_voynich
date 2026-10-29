"""
Attacks on the cracker family 'baleni': where do the agreeing columns of f66r come from?

Questions:
1. The cracker's code reads the sign sh before a line as the row sign c; the text of the claim
   says such a line is skipped. Both readings of 'G4/2 | penult | bench 1' are scored here.
2. Null (a) in two forms: the groups of every line shuffled, or of every line but the first
   of its block (the cracker's form). Null (c) in two forms: ring 4 dealt anew, or ring 4 and
   the row dealt anew (the cracker's form).
3. Lines of f66r from different blocks: the lines (each with its own sign and its own order
   of groups) dealt anew among the blocks. A score that says 'the lines of one block are the
   same text' must fall; a score that only says 'two lines of this leaf' stays.
4. Line pairs of other pages (ZL3b-n.txt, paragraph text, lines 1+2, 3+4, ... of every
   paragraph): the same measures on stretches of about 135 column pairs, for 'ZERO | after_e'
   against the column shuffle, for G4/2 with the signs of f66r dealt onto the lines.

Reading of other pages: a comma is no word break (as in the pack), of [a:b] the first, a rare
sign is one glyph '?'. Nothing is merged beyond what the procedure states.

Run: python3 attack.py [draws]
"""

from __future__ import annotations

import re
import sys
import json
import random
from pathlib import Path
from verify import ROW
from verify import PACK
from verify import Line
from verify import GLYPH
from verify import Block
from verify import DESIGN
from verify import Reader
from verify import on_row
from verify import line_pairs
from verify import same_value
from verify import ring4_cells
from verify import after_e_raw
from verify import dealt_signs
from verify import column_pairs
from verify import project_blocks
from verify import HELDOUT_PROJECT
from verify import agreeing_columns
from verify import shuffled_columns
from verify import transcript_blocks
from verify import HELDOUT_TRANSCRIPT
from collections import Counter
from dataclasses import dataclass

TRANSCRIPTION = Path("/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich/data/ZL3b-n.txt")
PAGE_HEADER = re.compile(r"^<(f\w+)>\s+<!(.*)>")
PAGE_VARIABLE = re.compile(r"\$(\w)=(\w)")
LOCUS = re.compile(r"^<(f\w+)\.(\d+),(.)(.)(.)>\s*(.*)$")
SIGNS_AS_TEXT = {"169": "169v", "p": "f"}
SIGNS_AS_CODE = {"169": "169v", "p": "f", "sh": "c"}
STRETCH = 135


def main() -> None:
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    pack = json.loads(PACK.read_text())
    cells = ring4_cells(pack)
    transcript = transcript_blocks(pack)
    project = project_blocks(pack)
    design = [transcript[name] for name in DESIGN]
    heldout = [transcript[name] for name in HELDOUT_TRANSCRIPT] + [project[name] for name in HELDOUT_PROJECT]
    readers = {
        "G4/2 penult, sign sh skipped (text of the claim)": bucket_reader(cells, ROW, SIGNS_AS_TEXT),
        "G4/2 penult, sign sh read as c (cracker's code)": bucket_reader(cells, ROW, SIGNS_AS_CODE),
        "ZERO after_e": after_e_raw,
    }

    print("== 1. and 2. the frozen variants on the held-out blocks, nulls in both forms ==")
    for name, read in readers.items():
        real = agreeing_columns(heldout, read)
        rng = random.Random(1010)
        print(f"{name}: design {agreeing_columns(design, read)} of {column_pairs(design)}, held-out {real} of {column_pairs(heldout)}")
        print_null("(a) every line shuffled", real, [agreeing_columns(shuffled_columns(heldout, rng), read) for _ in range(draws)])
        print_null("(a) every line but the first of its block shuffled", real, [agreeing_columns(shuffled_but_first(heldout, rng), read) for _ in range(draws)])
        print_null("(a) only the compared columns shuffled, pair by pair", real, [overlap_shuffled_score(heldout, read, rng) for _ in range(draws)])

        if read is after_e_raw:
            continue

        signs = SIGNS_AS_CODE if "code" in name else SIGNS_AS_TEXT
        print_null("(b) signs dealt anew among the lines", real, [agreeing_columns(dealt_signs(heldout, rng), read) for _ in range(draws)])
        print_null("(c) ring 4 dealt anew", real, [agreeing_columns(heldout, bucket_reader(dealt_ring4(pack, rng), ROW, signs)) for _ in range(draws)])
        print_null("(c) ring 4 and the row dealt anew", real, [agreeing_columns(heldout, bucket_reader(dealt_ring4(pack, rng), dealt_row(rng), signs)) for _ in range(draws)])
        print("   agreeing columns that read the same CELL of ring 4 (the item written there plays no part):",
              same_cell_agreements(heldout, signs), "of", real)
    print()

    print("== 3. lines of f66r from different blocks ==")
    everything = design + heldout
    for name, read in readers.items():
        for label, blocks in (("held-out blocks", heldout), ("all twelve blocks", everything)):
            real = agreeing_columns(blocks, read)
            rng = random.Random(2020)
            inside, inside_pairs, across, across_pairs = rates_inside_and_across(blocks, read)
            print(f"{name}, {label}: inside blocks {inside} of {inside_pairs} = {inside / inside_pairs:.3f}; "
                  f"lines of different blocks {across} of {across_pairs} = {across / across_pairs:.3f}")
            print_null("lines dealt anew among the blocks", real, [agreeing_columns(dealt_lines(blocks, rng), read) for _ in range(draws)])
    print()

    print("== 4. line pairs of other pages ==")
    pages = paragraph_pages()
    check_reading(pages, pack)
    signs_of_leaf = [line.sign for block in heldout for line in block.lines]
    stretches = [stretch for page in pages for stretch in stretches_of(page) if page.name != "f66r"]
    print(f"pages with paragraph text: {len(pages)}; stretches of at least {STRETCH} column pairs outside f66r: {len(stretches)}")
    print("by language and hand:", dict(sorted(Counter(f"{stretch.language}{stretch.hand}" for stretch in stretches).items())))
    print()

    rng = random.Random(3030)
    shuffles = max(400, draws // 10)
    judged = [judged_stretch(stretch, after_e_raw, shuffles, rng) for stretch in stretches]
    print(f"ZERO after_e on stretches of other pages, {shuffles} column shuffles each (every line but the first of its pair shuffled)")
    for label, chosen in (("all", judged), ("language B", [one for one in judged if one.language == "B"]), ("language A", [one for one in judged if one.language == "A"])):
        print_stretches(label, chosen)
    print()

    wheel_scores = []
    for stretch in stretches:
        for _ in range(20):
            dealt = [Block(block.name, tuple(Line(rng.choice(signs_of_leaf), line.groups) for line in block.lines)) for block in stretch.blocks]
            wheel_scores.append((agreeing_columns(dealt, readers["G4/2 penult, sign sh read as c (cracker's code)"]), column_pairs(dealt)))
    rate = sum(score for score, _ in wheel_scores) / sum(pairs for _, pairs in wheel_scores)
    print(f"G4/2 penult (sh as c) on stretches of other pages with the signs of f66r dealt onto the lines: {len(wheel_scores)} trials")
    print(f"   agreeing columns per column pair {rate:.4f} = {rate * 135:.2f} per 135; f66r held-out has 6 of 135 = {6 / 135:.4f}")
    print(f"   share of trials with at least 6 per 135 column pairs: {sum(1 for score, pairs in wheel_scores if score * 135 >= 6 * pairs) / len(wheel_scores):.4f}")


def bucket_reader(cells: list[str], row: tuple[str, ...], line_signs: dict[str, str]) -> Reader:
    def read(group: str, line_sign: str) -> str | None:
        cell = bucket_cell(group, line_sign, row, line_signs)

        return None if cell is None else cells[cell]

    return read


def bucket_cell(group: str, line_sign: str, row: tuple[str, ...], line_signs: dict[str, str]) -> int | None:
    """
    Steps 2 to 5 of the claim with the order of the row and the reading of the line's sign open.
    """
    glyphs = GLYPH.findall(group)
    sign = line_signs.get(line_sign, line_sign)

    if sign not in row or len(glyphs) < 2 or on_row(glyphs[-2]) not in row:
        return None

    row_cells = (row.index(on_row(glyphs[-2])) - row.index(sign) + 34) % 68

    return ((18 * row_cells + 17) // 34) % 36


def same_cell_agreements(blocks: list[Block], line_signs: dict[str, str]) -> int:
    return sum(
        1
        for block in blocks
        for first, second in line_pairs(block)
        for one, other in zip(first.groups, second.groups)
        if bucket_cell(one, first.sign, ROW, line_signs) is not None
        and bucket_cell(one, first.sign, ROW, line_signs) == bucket_cell(other, second.sign, ROW, line_signs)
    )


def shuffled_but_first(blocks: list[Block], rng: random.Random) -> list[Block]:
    return [
        Block(block.name, block.lines[:1] + tuple(Line(line.sign, tuple(rng.sample(line.groups, len(line.groups)))) for line in block.lines[1:]))
        for block in blocks
    ]


def overlap_shuffled_score(blocks: list[Block], read: Reader, rng: random.Random) -> int:
    """
    Null (a) with nothing moved in or out of the comparison: for every pair of lines the
    groups of the second line that are compared are shuffled among the compared columns.
    """
    total = 0
    for block in blocks:
        for first, second in line_pairs(block):
            shared = min(len(first.groups), len(second.groups))
            ones = [read(group, first.sign) for group in first.groups[:shared]]
            others = [read(group, second.sign) for group in second.groups[:shared]]
            rng.shuffle(others)
            total += sum(1 for one, other in zip(ones, others) if same_value(one, other))

    return total


def dealt_ring4(pack: dict, rng: random.Random) -> list[str]:
    items = pack["ring4"]
    cells = [item["text"] for item in items]

    for kind in ("mark", "word"):
        places = [number for number, item in enumerate(items) if item["kind"] == kind]
        texts = [cells[number] for number in places]
        rng.shuffle(texts)
        for number, text in zip(places, texts):
            cells[number] = text

    return cells + ["bar"]


def dealt_row(rng: random.Random) -> tuple[str, ...]:
    return tuple(rng.sample(ROW, len(ROW)))


def rates_inside_and_across(blocks: list[Block], read: Reader) -> tuple[int, int, int, int]:
    """
    Agreeing columns and column pairs for pairs of lines of one block and of different blocks.
    """
    inside = agreeing_columns(blocks, read)
    inside_pairs = column_pairs(blocks)
    across = 0
    across_pairs = 0

    for number, block in enumerate(blocks):
        for other_block in blocks[number + 1 :]:
            for first in block.lines:
                for second in other_block.lines:
                    across_pairs += min(len(first.groups), len(second.groups))
                    across += sum(
                        1 for one, other in zip(first.groups, second.groups)
                        if same_value(read(one, first.sign), read(other, second.sign))
                    )

    return inside, inside_pairs, across, across_pairs


def dealt_lines(blocks: list[Block], rng: random.Random) -> list[Block]:
    lines = [line for block in blocks for line in block.lines]
    rng.shuffle(lines)
    dealt = iter(lines)

    return [Block(block.name, tuple(next(dealt) for _ in block.lines)) for block in blocks]


def paragraph_pages() -> list[Page]:
    """
    Every page of the transcription with its paragraphs of text lines (locus type P).
    """
    pages = []
    page = None

    for raw in TRANSCRIPTION.read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VARIABLE.findall(header.group(2)))
            page = Page(header.group(1), variables.get("L", "?"), variables.get("H", "?"), [])
            pages.append(page)
            continue

        locus = LOCUS.match(raw)
        if not locus or page is None or locus.group(4) + locus.group(5) != "P0":
            continue

        text = locus.group(6)
        if "<%>" in text or not page.paragraphs:
            page.paragraphs.append([])

        words = words_of(text)
        if words:
            page.paragraphs[-1].append((f"{locus.group(1)}.{locus.group(2)}", words))

    return [page for page in pages if any(page.paragraphs)]


def words_of(text: str) -> tuple[str, ...]:
    text = re.sub(r"<![^>]*>", "", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
    text = re.sub(r"@\d+;", "?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "").replace(",", "")

    return tuple(word for word in re.split(r"[.\s]+", text) if word)


def check_reading(pages: list[Page], pack: dict) -> None:
    """
    The reader of other pages must give the lines of f66r as the pack's project reading does.
    """
    mine = {locus: words for page in pages if page.name == "f66r" for paragraph in page.paragraphs for locus, words in paragraph}
    theirs = {line["locus"]: tuple(line["words"]) for block in pack["leaf_project"] for line in block["lines"] if line["locus"]}
    different = [locus for locus, words in theirs.items() if mine.get(locus) != words]
    print(f"reader check on f66r: {len(theirs) - len(different)} of {len(theirs)} lines read as in the pack; different: {different}")


def stretches_of(page: Page) -> list[Stretch]:
    """
    The page as two-line blocks (lines 1+2, 3+4, ... of every paragraph), cut into stretches
    of at least STRETCH column pairs; a rest shorter than that is dropped.
    """
    blocks = [
        Block(paragraph[number][0], (Line("", paragraph[number][1]), Line("", paragraph[number + 1][1])))
        for paragraph in page.paragraphs
        for number in range(0, len(paragraph) - 1, 2)
    ]
    stretches = []
    current: list[Block] = []

    for block in blocks:
        current.append(block)
        if column_pairs(current) >= STRETCH:
            stretches.append(Stretch(page.name, page.language, page.hand, current))
            current = []

    return stretches


def judged_stretch(stretch: Stretch, read: Reader, shuffles: int, rng: random.Random) -> Judged:
    real = agreeing_columns(stretch.blocks, read)
    drawn = [agreeing_columns(shuffled_but_first(stretch.blocks, rng), read) for _ in range(shuffles)]
    mean = sum(drawn) / shuffles

    return Judged(stretch.page, stretch.language, stretch.hand, column_pairs(stretch.blocks), real, mean,
                  (sum(1 for value in drawn if value >= real) + 1) / (shuffles + 1))


def print_stretches(label: str, judged: list[Judged]) -> None:
    if not judged:
        return

    real = sum(one.real for one in judged)
    mean = sum(one.mean for one in judged)
    pairs = sum(one.pairs for one in judged)
    print(f"   {label}: {len(judged)} stretches, {pairs} column pairs; agreeing {real}, shuffle mean {mean:.1f}, ratio {real / mean:.3f}")
    for level in (0.0092, 0.0186, 0.05, 0.5):
        print(f"      share of stretches with a shuffle share of at most {level}: {sum(1 for one in judged if one.share <= level) / len(judged):.4f}")
    print(f"      share of stretches with agreeing / shuffle mean of at least 17 / 10.82 = 1.571: {sum(1 for one in judged if one.real >= 1.571 * one.mean) / len(judged):.4f}")


def print_null(label: str, real: int, draws: list[int]) -> None:
    mean = sum(draws) / len(draws)
    share = (sum(1 for value in draws if value >= real) + 1) / (len(draws) + 1)
    print(f"   {label}: mean {mean:.2f}, min {min(draws)}, share >= real {share:.4f}")


@dataclass
class Page:
    name: str
    language: str
    hand: str
    paragraphs: list[list[tuple[str, tuple[str, ...]]]]


@dataclass
class Stretch:
    page: str
    language: str
    hand: str
    blocks: list[Block]


@dataclass
class Judged:
    page: str
    language: str
    hand: str
    pairs: int
    real: int
    mean: float
    share: float


if __name__ == "__main__":
    main()
