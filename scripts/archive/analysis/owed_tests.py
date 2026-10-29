"""
Tests that were proposed in the project and never computed. (RemoteFox, 2 Oct 2026)

t1  The margin glyph of f49v as "the word before". The seam table (last glyph of a word -> beginning of the next
    word, inside lines) is built from the paragraph text of hand 1 and of language A without the page itself. For
    every margin glyph that is also a last glyph: bits that the row of the table for this glyph adds on the
    beginning of the first word of its line, against the rows of other glyphs (glyphs relabelled at random) and
    against the glyphs permuted among the lines. Power: beginnings drawn from the row of the glyph are planted
    into the lines. The same for f76r (glyph before a block of lines) and f66r (34 glyphs beside 32 lines with no
    pairing in the transliteration: the best order-keeping pairing is searched, on the permutations too).
t2  The extra letter of the first word of a line as "the word before", whole manuscript, hands 1, 2, 3: does the
    row "after -y" fit the bases that stand behind an extra y better than the rows of other glyphs do? All 24
    ways of giving the four letters the four rows, letters permuted among the lines, planted signal; the same
    with the beginnings on q left out of the table (an extra letter never stands before q) and with the table
    built from words of 3+ glyphs only (a lone s or o inside a line may itself be a letter split off its word).
t3  End of a line -> beginning of the next line: bits that the last glyph of the last word says about (a) the
    extra letter of the next line, (b) the beginning of its base, (c) its first glyph, above the same with the
    targets shuffled inside the page; against the same link between neighbouring words inside the line (also
    cut down to the same number of pairs) and a planted seam across the line end.
t4  The step of the first glyph of a line in detail: one-sidedness of the transitions by hand, section and place
    in the paragraph, against every pair turned at random and against the glyphs shuffled among lines of the same
    hand and the same place in the paragraph; one circular order searched on half of the pages and measured on
    the rest against all the other orders; cycles of 3 to 8 glyphs; the same glyph again 1 to 8 lines lower.
    For the first glyph of the word, of the base, and for the extra letter itself.
t5  The controls of T2 and T4 of mechanismus.md that failed on the M2 cipher: why, and controls that hold. The
    cipher is written here by a copy of keyword_cipher.write that also returns what it wrote from. T4: the
    cipher has next to no rare cores and a rare core stands for several plaintext words; mended with ciphers
    where a rare core is one word, read in both modes of t4 next to the manuscript. T2: a mark of the cipher is
    written in many forms that follow the fashion of their ending; mended with marks written as fixed words.
t6  Do neighbouring lines of a paragraph differ mainly in ONE part of the word? Five parts (beginning, closing
    glyph, final y, number of e, tall glyph); total variation distance of every part between the two lines
    against the words of both lines dealt again; per pair of lines the most and the second most changed part
    and the correlation of the changes of two parts, against a dealt text, a planted change of one part and a
    planted change of the whole line.
t7  A single glyph standing between words as "a seam written apart". (a) For every single-glyph word X inside
    a line between two longer words, three readings scored in bits against the common beginnings and ends:
    X is an end with no word (the next word begins as after a word ending in X), X is the torn-off first glyph
    of the next word (the next word begins as the second glyph of words on X, and X is a likely beginning after
    the word before), X is the torn-off last glyph of the word before (that word ends as words do just before a
    final X). Tables from pairs of longer words only. X labels permuted among the places as the null; three
    planted texts. (b) Which glyphs stand alone (text, line start, the columns of f49v, f66r, f76r, the rings
    of f57v) against the last, first and all glyphs of words. (c) f57v, items "glyphs + word": the last glyph
    of the group against the beginning of the word. (d) f57v, pairs of glyphs before a word: common as last
    glyph + first glyph of neighbouring words, as neighbours inside a word, as the first or last two glyphs?

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/owed_tests.py [t1 ... t7]
"""

from __future__ import annotations

import re
import sys
import math
import time
import numpy
import random
import itertools
import statistics
from lines import GLYPHS
from pathlib import Path
from q_marker import LOCUS
from functools import cache
from word_parts import parts
from word_parts import split
from head_ciphers import cut
from q_marker import PAGE_VAR
from lm_gain import read_text
from head_ciphers import BETA
from head_ciphers import LINE
from head_ciphers import rank
from head_ciphers import WORDS
from head_ciphers import TASTE
from head_ciphers import SHEET
from gen_a import boundary_lift
from collections import Counter
from keyword_cipher import MARK
from head_ciphers import OUTPUT
from pages import voynich_pages
from todo_mechanism import FULL
from todo_mechanism import kappa
from head_ciphers import CHOICES
from todo_mechanism import LATIN
from todo_mechanism import WHEEL
from q_marker import PAGE_HEADER
from head_ciphers import CLASSES
from todo_mechanism import uneven
from dataclasses import dataclass
from todo_mechanism import ITALIAN
from collections import defaultdict
from order_null import prefix_table
from lines import voynich_paragraphs
from gen_a import split as split_stem
from todo_mechanism import class_test
from todo_mechanism import show_classes
from todo_mechanism import adjusted_rand
from setting_marks import shuffled_within
from column_f49v import read as read_f49v
from label_pages import read as read_pages
from order_null import split as split_prefix
from keyword_cipher import write as cipher_text

HANDS = ("1", "2", "3")
LETTERS = ("y", "d", "s", "o")
NONE = "-"
MIN_BASE = 3
ALPHA = 0.5
MIN_ROW = 30
PERMUTATIONS = 5000
POWER_RUNS = 300
POWER_PERMUTATIONS = 500
SHUFFLES = 300
DEPTH_CAP = 6
DEEP = 4
RING = 8
MIN_STEPS = 150
PART_NAMES = ("beginning", "closing glyph", "final y", "number of e", "tall glyph")
TALL = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
CLOSING = ("n", "r", "l", "m", "s")
DEALS = 200
MARKS_MEND = "ordered, common 200 as 8 marks"
MIN_LONE = 15
MIN_END = 100
SIGN = re.compile(r"@\d+;v?|" + GLYPHS.pattern)

Word = tuple[str, ...]


@dataclass
class Paragraph:
    page: str
    hand: str
    language: str
    section: str
    lines: list[list[Word]]


class Seam:
    """
    Last glyph of a word -> beginning of the next word, with every row pulled to the common beginnings.
    """

    def __init__(self, pairs: list[tuple[str, str]]) -> None:
        self.rows: dict[str, Counter] = defaultdict(Counter)
        for last, start in pairs:
            self.rows[last][start] += 1
        self.pool = Counter(start for _, start in pairs)
        self.total = sum(self.pool.values())
        self.sizes = {last: sum(row.values()) for last, row in self.rows.items()}
        self.kinds = len(self.pool) + 1

    def bits(self, last: str, start: str) -> float:
        row = self.rows.get(last)
        if not row or self.sizes[last] < MIN_ROW:
            return 0.0
        common = (self.pool[start] + ALPHA) / (self.total + ALPHA * self.kinds)
        return math.log2((row[start] + ALPHA * self.kinds * common) / (self.sizes[last] + ALPHA * self.kinds) / common)

    def draw(self, last: str, rng: random.Random) -> str:
        row = self.rows[last] if self.sizes.get(last, 0) >= MIN_ROW else self.pool
        return rng.choices(list(row), list(row.values()))[0]

    def known(self) -> list[str]:
        return [last for last, size in sorted(self.sizes.items(), key=lambda item: -item[1]) if size >= MIN_ROW]


def main() -> None:
    wanted = sys.argv[1:] or ["t1", "t2", "t3", "t4", "t5", "t6", "t7"]
    paragraphs = load()
    for name in wanted:
        started = time.time()
        print(f"\n=== {name}", flush=True)
        globals()[name](paragraphs, random.Random(int(name[1:]) * 1009))
        print(f"  ({time.time() - started:.0f} s)", flush=True)


def load() -> list[Paragraph]:
    """
    Paragraph text of the whole manuscript, a new paragraph at every <%> and at the top of a page.
    """
    opening, language = set(), {}
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            language[header.group(1)] = dict(PAGE_VAR.findall(header.group(2))).get("L", "?")
            continue
        locus = LOCUS.match(raw)
        if locus and "<%>" in locus.group(6):
            opening.add(f"{locus.group(1)}.{locus.group(2)}")
    out = []
    for page in read_pages().values():
        fresh = True
        for line in page.lines:
            if not line.kind.startswith("P") or not line.words:
                continue
            if fresh or line.locus in opening:
                out.append(Paragraph(page.name, page.hand, language.get(page.name, "?"), page.section, []))
                fresh = False
            out[-1].lines.append(line.words)
    return out


def first(word: Word) -> str:
    return word[0]


def two(word: Word) -> str:
    return "".join(word[:2])


CODINGS = {"first glyph": first, "first two glyphs": two}


def inside_pairs(paragraphs: list[Paragraph], start, keep=lambda a, b: True) -> list[tuple[str, str]]:
    return [(a[-1], start(b)) for p in paragraphs for line in p.lines for a, b in zip(line, line[1:]) if keep(a, b)]


def letter_reader(paragraphs: list[Paragraph]):
    """
    The criterion of extra_letter.py: letter + base when the base is commoner inside lines than the whole word.
    """
    inside = Counter(w for p in paragraphs for line in p.lines for w in line[1:])

    def extra(word: Word, own: int = 0) -> str:
        base = word[1:]
        return word[0] if word[0] in LETTERS and len(word) > 2 and inside[base] >= MIN_BASE and inside[base] > inside[word] - own else NONE

    return extra


def margin(page: str, low: int = 0, high: int = 10**6) -> tuple[list[str], list[list[Word]], list[int | None], list[int | None]]:
    """
    Single-glyph label loci of a page (numbered `low` to `high`), its text lines, for every line the place of
    the glyph written just before it, and the place of the last glyph above it in the same paragraph.
    """
    column, lines, owner, block = [], [], [], []
    above = None
    pending, inside = None, False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            inside = header.group(1) == page
            continue
        locus = LOCUS.match(raw)
        if not inside or not locus:
            continue
        body = re.sub(r"<![^>]*>", "", locus.group(6))
        body = re.sub(r"<[^>]*>", ".", body)
        body = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", body).replace("{", "").replace("}", "").replace("'", "")
        if locus.group(4) == "L" and low <= int(locus.group(2)) <= high:
            column.append({"f": "p"}.get(body.strip("."), body.strip(".")))
            pending = above = len(column) - 1
        elif locus.group(4) == "P":
            words = [tuple(GLYPHS.findall(w)) for w in re.split(r"[.,]", re.sub(r"@\d+;", "", body)) if w]
            lines.append([w for w in words if w])
            if "<%>" in locus.group(6):
                above = pending
            owner.append(pending)
            block.append(above)
            pending = None
    return column, lines, owner, block


def t1(paragraphs: list[Paragraph], rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    f49v = read_f49v()
    f76r = margin("f76r")
    f66r = margin("f66r", 16, 49)
    blocks = f76r[3]
    cases = [
        ("f49v", f49v[0], [line[0] for line in f49v[1]], list(range(len(f49v[0]))), ("hand 1", "language A")),
        ("f76r, the line just under the glyph", f76r[0], [line[0] for line, o in zip(f76r[1], f76r[2]) if o is not None], [o for o in f76r[2] if o is not None], ("hand 2", "language B")),
        ("f76r, every line of the block under the glyph", f76r[0], [line[0] for line, o in zip(f76r[1], blocks) if o is not None], [o for o in blocks if o is not None], ("hand 2", "language B")),
        ("f66r, best order-keeping pairing", f66r[0], [line[0] for line in f66r[1]], None, ("language B",)),
    ]
    sources = {
        "hand 1": lambda p: p.hand == "1",
        "hand 2": lambda p: p.hand == "2",
        "language A": lambda p: p.language == "A",
        "language B": lambda p: p.language == "B",
    }
    for title, column, words, owner, tables in cases:
        page = title[:4]
        print(f"\n  {title}: {len(column)} glyphs ({' '.join(column)}), {len(words)} lines")
        for table in tables:
            source = [p for p in paragraphs if sources[table](p) and p.page != page]
            for coding, start in CODINGS.items():
                seam = Seam(inside_pairs(source, start))
                column_test(f"table of {table}, {coding}", column, [start(w) for w in words], owner, seam, rng, generator)


def column_test(label: str, column: list[str], starts: list[str], owner: list[int] | None, seam: Seam, rng: random.Random, generator: numpy.random.Generator) -> None:
    kinds = sorted(set(column))
    rows = seam.known()
    usable = [k for k in kinds if k in rows]
    place = numpy.array([kinds.index(g) for g in column])

    def matrix(values: list[str]) -> numpy.ndarray:
        return numpy.array([[seam.bits(k, s) if k in usable else 0.0 for k in kinds] for s in values])

    def score(table: numpy.ndarray, orders: numpy.ndarray) -> numpy.ndarray:
        if owner is not None:
            return table[numpy.arange(len(starts))[None, :], orders[:, owner]].sum(1)
        best = numpy.zeros((len(orders), len(column) + 1))
        for i in range(len(starts)):
            reach = best[:, :-1] + table[i][orders]
            reach[:, :i] = -numpy.inf
            best = numpy.concatenate([numpy.full((len(orders), 1), -numpy.inf), numpy.maximum.accumulate(reach, axis=1)], axis=1)
        return best[:, -1]

    def test(values: list[str], permutations: int) -> tuple[float, float, float, float]:
        table = matrix(values)
        real = float(score(table, place[None, :])[0])
        mixed = score(table, numpy.array([generator.permutation(place) for _ in range(permutations)]))
        return real, float(mixed.mean()), float(mixed.std()), (int((mixed >= real - 1e-9).sum()) + 1) / (permutations + 1)

    marked = len(starts) if owner is None else sum(column[o] in usable for o in owner)
    real, mean, sd, p = test(starts, PERMUTATIONS)
    print(f"    {label}: rows with {MIN_ROW}+ words: {' '.join(f'{r}({seam.sizes[r]})' for r in rows[:12])}; margin glyphs with a row: {' '.join(usable) or 'none'} ({marked} lines)")
    if not usable:
        return
    print(f"       bits added by the row of the own glyph, sum over the lines: {real:+.2f}; glyphs permuted {mean:+.2f} ± {sd:.2f}, p {p:.3f}")
    if owner is not None:
        table = matrix(starts)
        relabelled = []
        for _ in range(PERMUTATIONS):
            other = {k: rng.choice([r for r in rows if r != k]) for k in usable}
            relabelled.append(sum(seam.bits(other[column[o]], s) for o, s in zip(owner, starts) if column[o] in usable))
        print(f"       the same lines read by the row of another glyph (each glyph given a random other row): {statistics.fmean(relabelled):+.2f} ± {statistics.stdev(relabelled):.2f}, as high as the own row in {sum(r >= real - 1e-9 for r in relabelled)} of {PERMUTATIONS}")
        cells = []
        for k in usable:
            mine = [s for o, s in zip(owner, starts) if column[o] == k]
            own = sum(seam.bits(k, s) for s in mine)
            better = sum(sum(seam.bits(r, s) for s in mine) > own for r in rows if r != k)
            cells.append(f"{k}: {len(mine)} lines ({' '.join(mine)}) {own:+.2f}, own row is {better + 1}. of {len(rows)}")
        print("       by glyph: " + "; ".join(cells))
    seen = []
    sums = []
    for _ in range(POWER_RUNS):
        if owner is not None:
            planted = [seam.draw(column[o], rng) if column[o] in usable else s for o, s in zip(owner, starts)]
        else:
            chosen = sorted(rng.sample(range(len(column)), len(starts)))
            planted = [seam.draw(column[o], rng) if column[o] in usable else s for o, s in zip(chosen, starts)]
        value, _, _, p = test(planted, POWER_PERMUTATIONS)
        seen.append(p < 0.05)
        sums.append(value)
    print(f"       power: beginnings drawn from the row of the glyph planted into these lines: sum {statistics.fmean(sums):+.2f} ± {statistics.stdev(sums):.2f}; seen at p < 0.05 in {sum(seen) / POWER_RUNS:.0%} of {POWER_RUNS} runs")


def t2(paragraphs: list[Paragraph], rng: random.Random) -> None:
    extra = letter_reader(paragraphs)
    generator = numpy.random.default_rng(rng.randrange(10**9))
    variants = {
        "": lambda a, b: True,
        ", beginnings on q left out of the table": lambda a, b: b[0] != "q",
        ", table from words of 3+ glyphs only": lambda a, b: len(a) >= 3,
    }
    print("  first words of lines 2+ of a paragraph read as letter + base; bits per line that the seam row 'after this letter' (from pairs inside lines of the same hand) adds on the beginning of the base")
    for hand in HANDS:
        mine = [p for p in paragraphs if p.hand == hand]
        items = [(e, line[0][1:]) for p in mine for line in p.lines[1:] if (e := extra(line[0])) != NONE]
        sizes = Counter(e for e, _ in items)
        lone = Counter((a[-1], min(len(a), 3)) for p in mine for line in p.lines for a in line[:-1])
        print(f"\n  hand {hand}: {len(items)} lines ({' '.join(f'{e} {sizes[e]}' for e in LETTERS)}); words inside lines that end in the letter, share that are the letter alone / two glyphs: " + ", ".join(f"-{e} {lone[e, 1] / max(sum(lone[e, k] for k in (1, 2, 3)), 1):.0%} / {lone[e, 2] / max(sum(lone[e, k] for k in (1, 2, 3)), 1):.0%}" for e in LETTERS))
        for coding, start in CODINGS.items():
            for variant, keep in variants.items():
                if variant and coding != "first glyph":
                    continue
                seam = Seam(inside_pairs(mine, start, keep))
                rows = [r for r in seam.known() if r in ("y", "d", "s", "o", "n", "l", "r", "m")]
                kinds = sorted({start(b) for _, b in items} | set(seam.pool))
                table = numpy.array([[seam.bits(r, k) for k in kinds] for r in LETTERS])
                letters = numpy.array([LETTERS.index(e) for e, _ in items])
                starts = numpy.array([kinds.index(start(b)) for _, b in items])
                real = float(table[letters, starts].mean())
                halves = [inside_pairs(mine[k::2], start, keep) for k in (0, 1)]
                inner = statistics.fmean(statistics.fmean(Seam(halves[k]).bits(a, b) for a, b in halves[1 - k] if a in LETTERS) for k in (0, 1))
                mixed = [float(table[generator.permutation(letters), starts].mean()) for _ in range(1000)]
                ways = sorted(((float(table[numpy.array(way)[letters], starts].mean()), way) for way in itertools.permutations(range(len(LETTERS)))), reverse=True)
                identity = next(i for i, (_, way) in enumerate(ways) if way == tuple(range(len(LETTERS)))) + 1
                planted, seen = [], []
                for _ in range(100):
                    drawn = numpy.array([kinds.index(seam.draw(LETTERS[e], rng)) for e in letters])
                    value = float(table[letters, drawn].mean())
                    planted.append(value)
                    nulls = [float(table[generator.permutation(letters), drawn].mean()) for _ in range(200)]
                    seen.append(sum(n >= value for n in nulls) < 10)
                print(f"\n   hand {hand}, {coding}{variant}")
                print(f"     own row {real:+.3f} bits per line; letters permuted among the lines {statistics.fmean(mixed):+.3f} ± {statistics.stdev(mixed):.3f}, as high in {sum(m >= real for m in mixed)} of 1000; the same seam after -y -d -s -o inside lines, held out: {inner:+.3f}")
                print(f"     planted (bases drawn from the row of their letter): {statistics.fmean(planted):+.3f} ± {statistics.stdev(planted):.3f}, seen at p < 0.05 in {sum(seen)} of 100 runs")
                print(f"     the 24 ways of giving the letters y d s o the rows y d s o: the own rows are {identity}. best; best: {' '.join(f'{a}<-{LETTERS[b]}' for a, b in zip(LETTERS, ways[0][1]))} {ways[0][0]:+.3f}; worst {ways[-1][0]:+.3f}")
                print(f"     {'letter':<8}" + "".join(f"{'row -' + r:>9}" for r in rows) + "   planted   (mean bits; the own row is marked; planted = what the own row gives when the bases follow it)")
                for e in LETTERS:
                    behind = [start(b) for x, b in items if x == e]
                    if behind and e in rows:
                        expected = sum(n / seam.sizes[e] * seam.bits(e, k) for k, n in seam.rows[e].items())
                        print(f"     {e:<8}" + "".join(f"{statistics.fmean(seam.bits(r, k) for k in behind):>+8.2f}{'*' if r == e else ' '}" for r in rows) + f"{expected:>+9.2f}")
                if coding == "first glyph" and not variant:
                    for e in LETTERS:
                        behind = Counter(b[0] for x, b in items if x == e)
                        if behind:
                            print(f"     after -{e} inside lines: " + " ".join(f"{g} {n / seam.sizes[e]:.0%}" for g, n in seam.rows[e].most_common(6)) + f"   | base behind an extra {e}: " + " ".join(f"{g} {n / sum(behind.values()):.0%}" for g, n in behind.most_common(6)))


def information(pairs: list[tuple[str, str]]) -> float:
    both = Counter(pairs)
    left = Counter(a for a, _ in pairs)
    right = Counter(b for _, b in pairs)
    return sum(n / len(pairs) * math.log2(n * len(pairs) / (left[a] * right[b])) for (a, b), n in both.items())


def above_shuffled(pairs: list[tuple[str, str]], pages: list[str], rng: random.Random, runs: int = 40) -> tuple[float, float]:
    """
    Bits between the two sides of the pairs above the same with the targets shuffled inside the page, and the
    spread of the shuffles.
    """
    lefts = [a for a, _ in pairs]
    draws = [information(list(zip(lefts, shuffled_within([b for _, b in pairs], pages, rng)))) for _ in range(runs)]
    return information(pairs) - statistics.fmean(draws), statistics.stdev(draws)


def t3(paragraphs: list[Paragraph], rng: random.Random) -> None:
    extra = letter_reader(paragraphs)
    targets = {
        "extra letter (or none)": lambda word, own: extra(word, own),
        "first glyph of the base": lambda word, own: (word[1:] if extra(word, own) != NONE else word)[0],
        "first two glyphs of the base": lambda word, own: two(word[1:] if extra(word, own) != NONE else word),
        "first glyph of the whole word": lambda word, own: word[0],
    }
    print("  bits (thousandths) that the last glyph of a word says about the next word, above the same with the targets shuffled inside the page (± sd of the shuffles): across the line end (last word of a line -> first word of the next line of the paragraph) and inside the line; 'same size' = pairs inside the line cut down to the number of pairs across")
    for hand in HANDS:
        mine = [p for p in paragraphs if p.hand == hand]
        across = [(p.page, a[-1], b[0]) for p in mine for a, b in zip(p.lines, p.lines[1:])]
        inner = [(p.page, a, b) for p in mine for line in p.lines for a, b in zip(line, line[1:])]
        print(f"\n  hand {hand}: {len(across)} line ends inside paragraphs, {len(inner)} pairs inside lines")
        print(f"     {'target':<32}{'across the line end':>22}{'inside the line':>20}{'inside, same size':>22}")
        for name, target in targets.items():
            over, over_sd = above_shuffled([(a[-1], target(b, 0)) for _, a, b in across], [page for page, _, _ in across], rng)
            within, within_sd = above_shuffled([(a[-1], target(b, 1)) for _, a, b in inner], [page for page, _, _ in inner], rng, 10)
            sized = []
            for _ in range(10):
                chosen = rng.sample(inner, len(across))
                sized.append(above_shuffled([(a[-1], target(b, 1)) for _, a, b in chosen], [page for page, _, _ in chosen], rng, 10))
            print(f"     {name:<32}{1000 * over:>+12.0f} ± {1000 * over_sd:<7.0f}{1000 * within:>+10.0f} ± {1000 * within_sd:<7.0f}{1000 * statistics.fmean(v for v, _ in sized):>+12.0f} ± {1000 * statistics.fmean(sd for _, sd in sized):<7.0f}")
        for name, pairs, own in (("across the line end", across, 0), ("inside the line", inner, 1)):
            after_y = [b for _, a, b in pairs if a[-1] == "y"]
            others = [b for _, a, b in pairs if a[-1] != "y"]
            share = lambda words, test: sum(test(w) for w in words) / max(len(words), 1)
            based = lambda w: w[1:] if extra(w, own) != NONE else w
            print(f"     {name}: next word on q after -y {share(after_y, lambda w: w[0] == 'q'):.0%} ({len(after_y)}), after another glyph {share(others, lambda w: w[0] == 'q'):.0%}; next word with an extra letter after -y {share(after_y, lambda w: extra(w, own) != NONE):.0%}, after another glyph {share(others, lambda w: extra(w, own) != NONE):.0%}; base on k or t after -y {share(after_y, lambda w: based(w)[0] in 'kt'):.0%}, after another glyph {share(others, lambda w: based(w)[0] in 'kt'):.0%}")
        by_last = defaultdict(list)
        for _, a, b in inner:
            by_last[a[-1]].append(b)
        planted = [(a[-1], rng.choice(by_last[a[-1]] or [b])[0]) for _, a, b in across]
        value, sd = above_shuffled(planted, [page for page, _, _ in across], rng)
        print(f"     planted: the first word of the next line replaced by a word that follows the same last glyph inside a line -> first glyph of the whole word {1000 * value:+.0f} ± {1000 * sd:.0f}")


def strata_of(columns: list[tuple[Paragraph, list[str]]]) -> list[tuple]:
    return [(p.hand, min(i, DEPTH_CAP), i == len(values) - 1) for p, values in columns for i in range(len(values))]


def mixed_columns(columns: list[tuple[Paragraph, list[str]]], rng: random.Random) -> list[tuple[Paragraph, list[str]]]:
    """
    The values shuffled among lines of the same hand, the same place in the paragraph and the same lastness.
    """
    it = iter(shuffled_within([v for _, values in columns for v in values], strata_of(columns), rng))
    return [(p, [next(it) for _ in values]) for p, values in columns]


def steps_of(columns: list, low: int = 1, high: int = 99) -> Counter:
    return Counter((a, b) for _, values in columns for depth, (a, b) in enumerate(zip(values, values[1:]), 1) if low <= depth <= high and a != b)


def skew(steps: Counter) -> float:
    couples = {tuple(sorted(pair)) for pair in steps}
    return sum((steps[a, b] - steps[b, a]) ** 2 / (steps[a, b] + steps[b, a]) for a, b in couples)


def turned(steps: Counter, rng: random.Random, runs: int) -> list[float]:
    couples = sorted({tuple(sorted(pair)) for pair in steps})
    draws = []
    for _ in range(runs):
        total = 0.0
        for a, b in couples:
            both = steps[a, b] + steps[b, a]
            forward = bin(rng.getrandbits(both)).count("1") if both else 0
            total += (2 * forward - both) ** 2 / both
        draws.append(total)
    return draws


def report_skew(label: str, columns: list, rng: random.Random, low: int = 1, high: int = 99, pairs: tuple = (("q", "ch"), ("q", "y"), ("y", "d"))) -> None:
    steps = steps_of(columns, low, high)
    if sum(steps.values()) < MIN_STEPS:
        return
    real = skew(steps)
    coin = turned(steps, rng, 1000)
    kept = [skew(steps_of(mixed_columns(columns, rng), low, high)) for _ in range(SHUFFLES)]
    named = "  ".join(f"{a} over {b} {steps[a, b]}:{steps[b, a]}" for a, b in pairs)
    print(f"     {label:<34}{sum(steps.values()):>6} steps  one-sidedness {real:>5.0f} | pairs turned {statistics.fmean(coin):>4.0f} ± {statistics.stdev(coin):<3.0f} as high {sum(c >= real for c in coin):>4} of 1000 | place in paragraph kept {statistics.fmean(kept):>4.0f} ± {statistics.stdev(kept):<3.0f} as high {sum(k >= real for k in kept):>3} of {SHUFFLES} | {named}")


def counts(columns: list, index: dict[str, int], lag: int) -> numpy.ndarray:
    table = numpy.zeros((len(index), len(index)))
    for _, values in columns:
        for a, b in zip(values, values[lag:]):
            if a in index and b in index:
                table[index[a], index[b]] += 1
    return table


@cache
def circles(size: int, members: int) -> list[tuple[int, ...]]:
    return [(group[0],) + rest for group in itertools.combinations(range(size), members) for rest in itertools.permutations(group[1:])]


def held_circle(columns: list, glyphs: list[str], orders: numpy.ndarray) -> dict:
    """
    The circular order with the most one-place steps on every other page, measured on the rest (both ways).
    """
    index = {g: i for i, g in enumerate(glyphs)}
    names = list(dict.fromkeys(p.page for p, _ in columns))
    side = {name: k % 2 for k, name in enumerate(names)}
    after = numpy.roll(orders, -1, axis=1)
    after_two = numpy.roll(orders, -2, axis=1)
    out = defaultdict(float)
    found = []
    for train in (0, 1):
        tables = [counts([c for c in columns if side[c[0].page] == s], index, 1) for s in (train, 1 - train)]
        second = counts([c for c in columns if side[c[0].page] != train], index, 2)
        for table in tables + [second]:
            numpy.fill_diagonal(table, 0)
        best = int(tables[0][orders, after].sum(1).argmax())
        ahead = tables[1][orders, after].sum(1) / max(tables[1].sum(), 1)
        out["ahead"] += ahead[best] / 2
        out["orders"] += ahead.mean() / 2
        out["beaten"] += int((ahead >= ahead[best] - 1e-12).sum())
        out["back"] += tables[1][after[best], orders[best]].sum() / max(tables[1].sum(), 1) / 2
        ahead_two = second[orders, after_two].sum(1) / max(second.sum(), 1)
        out["two"] += ahead_two[best] / 2
        out["two orders"] += ahead_two.mean() / 2
        found.append(" ".join(glyphs[i] for i in orders[best]))
    out["found"] = found
    return out


def held_cycle(columns: list, glyphs: list[str], members: int) -> tuple[float, float, str]:
    """
    The best cycle of `members` glyphs (ahead minus back) on every other page; on the rest: (ahead - back) /
    (ahead + back) along it and the share of all steps that go one place ahead on it.
    """
    index = {g: i for i, g in enumerate(glyphs)}
    orders = numpy.array(circles(len(glyphs), members))
    after = numpy.roll(orders, -1, axis=1)
    names = list(dict.fromkeys(p.page for p, _ in columns))
    side = {name: k % 2 for k, name in enumerate(names)}
    lean = share = 0.0
    found = ""
    for train in (0, 1):
        tables = [counts([c for c in columns if side[c[0].page] == s], index, 1) for s in (train, 1 - train)]
        for table in tables:
            numpy.fill_diagonal(table, 0)
        best = int((tables[0][orders, after] - tables[0][after, orders]).sum(1).argmax())
        ahead, back = tables[1][orders[best], after[best]].sum(), tables[1][after[best], orders[best]].sum()
        lean += (ahead - back) / max(ahead + back, 1) / 2
        share += ahead / max(tables[1].sum(), 1) / 2
        found = " ".join(glyphs[i] for i in orders[best])
    return lean, share, found


def wheel_columns(columns: list, wheel: list[str], share: float, rng: random.Random) -> list:
    out = []
    for p, values in mixed_columns(columns, rng):
        made = values[:1]
        for value in values[1:]:
            made.append(wheel[(wheel.index(made[-1]) + 1) % len(wheel)] if made[-1] in wheel and rng.random() < share else value)
        out.append((p, made))
    return out


def report_circle(label: str, columns: list, rng: random.Random) -> None:
    seen = Counter(v for _, values in columns for v in values[1:])
    glyphs = [g for g, n in seen.most_common(RING) if n >= 30]
    orders = numpy.array(circles(len(glyphs), len(glyphs)))
    real = held_circle(columns, glyphs, orders)
    null = [held_circle(mixed_columns(columns, rng), glyphs, orders) for _ in range(60)]
    print(f"\n     {label}: glyphs {' '.join(glyphs)}; {len(orders)} circular orders; order found on each half of the pages: {' | '.join(real['found'])}")
    print(f"       steps one place ahead on the held-out pages {real['ahead']:.3f} of the steps between different glyphs (one place back {real['back']:.3f}); all orders mean {real['orders']:.3f}; orders as good or better {int(real['beaten'])} of {2 * len(orders)}")
    print(f"       place in paragraph kept: {statistics.fmean(n['ahead'] for n in null):.3f} ± {statistics.stdev(n['ahead'] for n in null):.3f}, as high in {sum(n['ahead'] >= real['ahead'] for n in null)} of {len(null)}")
    print(f"       two lines lower, two places ahead on the same order: {real['two']:.3f} (all orders {real['two orders']:.3f}; place kept {statistics.fmean(n['two'] for n in null):.3f} ± {statistics.stdev(n['two'] for n in null):.3f})")
    for share in (0.15, 0.3):
        made = [held_circle(wheel_columns(columns, rng.sample(glyphs, len(glyphs)), share, rng), glyphs, orders) for _ in range(20)]
        print(f"       planted wheel, a step in {share:.0%} of lines: ahead {statistics.fmean(m['ahead'] for m in made):.3f} ± {statistics.stdev(m['ahead'] for m in made):.3f}; two lines lower two places ahead {statistics.fmean(m['two'] for m in made):.3f}")
    cells = []
    for members in range(3, len(glyphs) + 1):
        lean, share, found = held_cycle(columns, glyphs, members)
        null = [held_cycle(mixed_columns(columns, rng), glyphs, members) for _ in range(30)]
        cells.append(f"{members}: {lean:+.2f} (kept {statistics.fmean(n[0] for n in null):+.2f} ± {statistics.stdev(n[0] for n in null):.2f}), ahead {share:.3f} (kept {statistics.fmean(n[1] for n in null):.3f}) [{found}]")
    print("       cycles by length, held out, (ahead - back) / (ahead + back) and the share of all steps: " + "; ".join(cells))
    lags = []
    nulls = [mixed_columns(columns, rng) for _ in range(100)]
    for lag in range(1, 9):
        same = lambda cols: sum(a == b for _, values in cols for a, b in zip(values, values[lag:]))
        pairs = sum(max(len(values) - lag, 0) for _, values in columns)
        draws = [same(cols) for cols in nulls]
        lags.append(f"{lag}: {same(columns) / pairs:.3f} ({statistics.fmean(draws) / pairs:.3f}, {(same(columns) - statistics.fmean(draws)) / statistics.stdev(draws):+.1f})")
    print("       the same value again k lines lower (place in paragraph kept, sd above it): " + "; ".join(lags))


def t4(paragraphs: list[Paragraph], rng: random.Random) -> None:
    extra = letter_reader(paragraphs)
    plain = lambda g: "p" if g == "f" else g
    picks = {
        "first glyph of the line": lambda word: plain(word[0]),
        "first glyph of the base": lambda word: plain((word[1:] if extra(word) != NONE else word)[0]),
        "extra letter (or none)": lambda word: extra(word),
    }
    sections = [s for s, _ in Counter(p.section for p in paragraphs).most_common()]
    for title, pick in picks.items():
        columns = [(p, [pick(line[0]) for line in p.lines]) for p in paragraphs]
        pairs = (("q", "ch"), ("q", "y"), ("y", "d")) if "letter" not in title else (("y", "d"), ("o", "d"), ("s", "y"))
        print(f"\n  {title}: one-sidedness of the steps between two lines of a paragraph (sum of (a over b - b over a)^2 / both)")
        subsets = [("all", columns)] + [(f"hand {h}", [c for c in columns if c[0].hand == h]) for h in HANDS]
        for name, subset in subsets:
            report_skew(f"{name}, lines {DEEP}+", subset, rng, DEEP, 99, pairs)
        for name, subset in subsets:
            report_skew(f"{name}, lines 2+", subset, rng, 2, 99, pairs)
        for section in sections:
            report_skew(f"section {section}, lines 2+", [c for c in columns if c[0].section == section], rng, 2, 99, pairs)
        for name, low, high in (("line 1 over line 2", 1, 1), ("line 2 over line 3", 2, 2), ("line 3 over line 4", 3, 3), ("lines 4 to 6 over the next", 4, 6), ("lines 7+ over the next", 7, 99)):
            report_skew(f"all, {name}", columns, rng, low, high, pairs)
        for name, subset in subsets:
            report_circle(f"{title}, {name}", [(p, values[1:]) for p, values in subset if len(values) > 2], rng)


def m2_text(name: str, mend: str, fixed: bool = False, cipher: str = "two+last") -> tuple[list[Word], list[dict]]:
    """
    The core of keyword_cipher.write copied, returning for every written word what it was written from: the
    plaintext word, the core and the ending chosen, the class of the ending, and whether it is a mark.
    With `fixed` a mark is written as one fixed word (the commonest words of the template by rank).
    The cipher "keyword" is not in keyword_cipher: every plaintext word has a core of its own (two or three of
    the 60 cores by the rank of the word) and the class of its ending by its last letter, as in "two+last".
    """
    rng = random.Random(name + cipher + mend)
    words = [w for w in read_text(name) if w]
    numbers = [int(piece) for piece in mend.replace(",", " ").split() if piece.isdigit()]
    if numbers:
        order = {w: i for i, (w, _) in enumerate(Counter(words).most_common(numbers[0]))}
        words = [MARK + chr(ord("a") + order[w] % numbers[1]) if w in order else w for w in words]
    words = words[:WORDS]
    template = voynich_paragraphs("B")
    stream = [w for p in template for line in p for w in line]
    cores = [c for c, _ in Counter(split(w)[1] for w in stream).most_common(60)]
    ends = [e for e, _ in Counter(split(w)[2] for w in stream).most_common()]
    forms = [w for w, _ in Counter(stream).most_common(26)]
    seen = Counter(words)
    if cipher == "keyword":
        units = [(w, w[-1]) for w in words]
    else:
        units = [unit for w in words for unit in cut(w, cipher if cipher != "mixed" else "skeleton+vowel" if seen[w] <= 2 else "two+last")]
    left = rank([u[0] for u in units])
    right = rank([u[1] for u in units])
    extra = rank([c for u in units for c in u[2:]])
    lift = boundary_lift(template)
    if cipher == "keyword":
        chosen = [cores[left[u[0]] % 60] + (cores[left[u[0]] // 60 % 60] or ("e",)) + (cores[left[u[0]] // 3600] if left[u[0]] >= 3600 else ()) for u in units]
    else:
        chosen = [cores[left[u[0]] % len(cores)] + tuple(g for c in u[2:] for g in (cores[extra[c] % len(cores)] or ("e",))) for u in units]
    out, records = [], []
    taste = {}
    for i, unit in enumerate(units[:OUTPUT]):
        core = chosen[i]
        position = right[unit[1]]
        if i % SHEET == 0:
            taste = {e: math.exp(rng.gauss(0, TASTE)) for e in ends}
        following = chosen[i + 1] if i + 1 < len(chosen) and i % LINE != LINE - 1 else ()
        start = split_prefix(following)[1][:1] or ("^",)
        options = [ends[(position % CLASSES) + CLASSES * k] for k in range(CHOICES) if (position % CLASSES) + CLASSES * k < len(ends)]
        weights = [taste[e] * lift.get(((e or core or ("o",))[-1], start[0]), 0.2) ** BETA for e in options]
        ending = rng.choices(options, weights=weights)[0]
        mark = words[i].startswith(MARK)
        word = forms[ord(words[i][1]) - ord("a")] if mark and fixed else (core + ending) or ("o",)
        out.append(word)
        records.append({"plain": words[i], "core": "".join(core) or "-", "ending": "".join(ending) or "-", "class": position % CLASSES, "mark": mark})
    prefixes = prefix_table(template)
    written = []
    for i in range(0, len(out), LINE):
        line: list[Word] = []
        for j, word in enumerate(out[i : i + LINE]):
            stem = split_stem(word)[1]
            if stem[0] in ("k", "p") and not (fixed and records[i + j]["mark"]):
                last = line[-1][-1] if line else "^"
                options = prefixes.get((last, stem[0])) or prefixes[None, stem[0]]
                word = rng.choices(list(options), weights=list(options.values()))[0] + stem
            line.append(word)
        written += line
    return written, records


def t5(paragraphs: list[Paragraph], rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    ends = [e for e, _ in Counter("".join(split(w)[2]) or "-" for p in voynich_paragraphs("B") for line in p for w in line).most_common()]
    truth = numpy.array([ends.index(e) % CLASSES if e in ends[: CLASSES * CHOICES] else CLASSES for e in WHEEL])
    used = truth < CLASSES
    print(f"  the classes the cipher writes with (ending by rank in the template B, rank mod {CLASSES}): " + " | ".join(" ".join(ends[c + CLASSES * k] for k in range(CHOICES)) for c in range(CLASSES)) + f"; never written: {' '.join(ends[CLASSES * CHOICES :])}")
    print(f"  the classes t4 of todo_mechanism.py takes as known: {show_classes(truth, WHEEL)}")

    print("\n  T4. why the search did not return the classes of the cipher")
    for label, source in (("Latin", LATIN), ("Italian", ITALIAN)):
        written, records = m2_text(source, MARKS_MEND)
        theirs = [w for p in cipher_text((source, "two+last", MARKS_MEND)) for line in p for w in line]
        print(f"\n   M2 cipher, {label}: {len(written)} words; the copy writes the same text as keyword_cipher.write: {written == theirs}")
        seen = [parts(w) for w in written]
        same_core = sum(s[1] == r["core"] for s, r in zip(seen, records)) / len(records)
        same_end = sum(s[2] == r["ending"] for s, r in zip(seen, records)) / len(records)
        print(f"     written word cut again by word_parts: core as chosen in {same_core:.0%} of words, ending as chosen in {same_end:.0%}")
        views = {
            "as t4 sees it (word cut again)": [(s[1], s[2], i // SHEET) for i, s in enumerate(seen)],
            "core and ending as the cipher chose them": [(r["core"], r["ending"], i // SHEET) for i, r in enumerate(records)],
            "plaintext word in place of the core": [(r["plain"], r["ending"], i // SHEET) for i, r in enumerate(records)],
        }
        for name, rows in views.items():
            occurrences = defaultdict(list)
            for (core, ending, sheet), record in zip(rows, records):
                if len(core) >= 3:
                    occurrences[core].append((record["class"], record["plain"], sheet, record["mark"]))
            rare = {core: found for core, found in occurrences.items() if 2 <= len(found) <= 6}
            pairs = [(a, b) for found in rare.values() for a, b in itertools.combinations(found, 2) if a[2] != b[2]]
            result = class_test(rows, WHEEL, generator, (5,))
            words_per_core = statistics.fmean(len({f[1] for f in found}) for found in rare.values()) if rare else math.nan
            print(f"     {name}: {len(rare)} rare cores (2-6 occurrences), {len(pairs)} pairs on different sheets; plaintext words per rare core {words_per_core:.2f}; pairs with the same true class {sum(a[0] == b[0] for a, b in pairs) / max(len(pairs), 1):.0%}, both from a mark {sum(a[3] and b[3] for a, b in pairs) / max(len(pairs), 1):.0%}")
            print(f"        unmerged {result['plain']:.2f}; 5 classes found, held out {result[5][0]:.2f} (random {result[5][1]:.2f}, 95 % {result[5][2]:.2f}); known classes {kappa(truth, result['matrix'], result['pool']):.2f}; found against known, adjusted Rand {adjusted_rand(result['classes'][used], truth[used]):.2f}; found: {show_classes(result['classes'], WHEEL)}")

    print("\n  T4. the control mended: ciphers of keyword_cipher that write rare words more fully ('mixed', 'skeleton+vowel': core from the consonants, class from the last vowel) and a cipher in which every plaintext word has a core of its own ('keyword'); no marks; the written word cut again by word_parts, as with the manuscript")
    print("     a) all 16 endings, classes of any size; b) the 12 full endings, classes of 2+ (as in t4 of todo_mechanism.py); agreement above chance: unmerged | classes found on half of the cores, measured on the rest (95 % of random partitions) | the known classes of the cipher | found against known, adjusted Rand")
    full_truth = numpy.array([truth[WHEEL.index(e)] for e in FULL])
    texts = {f"hand {hand}": [(c, e, f"{p.quire}{p.sheet}") for p in voynich_pages() if p.hand == hand for _, c, e in [parts(w) for w in p.words]] for hand in HANDS}
    for label, source in (("Latin", LATIN), ("Italian", ITALIAN)):
        for cipher in ("mixed", "skeleton+vowel", "keyword"):
            written, _ = m2_text(source, "ordered, all words", cipher=cipher)
            texts[f"{label}, {cipher}"] = [(c, e, i // SHEET) for i, (_, c, e) in enumerate(parts(w) for w in written)]
    for name, rows in texts.items():
        for mode, features, known, least in (("a", WHEEL, truth, 1), ("b", FULL, full_truth, 2)):
            mine = [r for r in rows if r[1] in features] if mode == "b" else rows
            result = class_test(mine, features, generator, (4, 5, 6), least)
            cells = "  ".join(f"{count} classes {result[count][0]:.2f} ({result[count][2]:.2f})" for count in (4, 5, 6))
            used = known < CLASSES
            against = "" if name.startswith("hand") else f"; known classes {kappa(known, result['matrix'], result['pool']):.2f}; found against known, adjusted Rand {adjusted_rand(result['classes'][used], known[used]):.2f}"
            print(f"     {mode}) {name:<26}{result['pairs']:>6} pairs; unmerged {result['plain']:.2f}; {cells}{against}; found: {show_classes(result['classes'], features)}")

    print("\n  T2. why the test did not find the marks of the cipher")
    for label, source in (("Latin", LATIN), ("Italian", ITALIAN)):
        written, records = m2_text(source, MARKS_MEND)
        forms = defaultdict(Counter)
        for word, record in zip(written, records):
            if record["mark"]:
                forms[record["plain"]][word] += 1
        share = sum(r["mark"] for r in records) / len(records)
        print(f"   M2 cipher, {label}: marks are {share:.0%} of the words; one mark is written in {statistics.fmean(len(f) for f in forms.values()):.1f} different forms on average, the commonest form covers {statistics.fmean(f.most_common(1)[0][1] / sum(f.values()) for f in forms.values()):.0%} of its uses; forms of the mark {sorted(forms)[0]}: " + " ".join(f"{''.join(w)} {n}" for w, n in forms[sorted(forms)[0]].most_common(6)))
        table = uneven(written[:11_000], generator)
        from_mark = defaultdict(list)
        for word, record in zip(written, records):
            from_mark[word].append(record["mark"])
        marks = {w for w in table if statistics.fmean(from_mark[w]) >= 0.9}
        r_marks = [table[w]["r"] for w in marks if not math.isnan(table[w]["r"])]
        r_rest = [table[w]["r"] for w in table if w not in marks and not math.isnan(table[w]["r"])]
        print(f"     top 60: {len(marks)} forms come from marks; correlation of a form with the other words of its ending: marks median {statistics.median(r_marks):+.2f}" + (f", other words {statistics.median(r_rest):+.2f}" if r_rest else "") + f"; flagged as marks {sum(table[w]['marks'] for w in marks)}")

    print("\n  T2. the control mended: every mark is one fixed word (the commonest words of the template by rank), the rest goes through the cipher as before")
    print("     planted = the fixed words; found = planted words flagged as marks (even and 2 sd under core x ending); false = other words of the top 60 flagged")
    for label, source in (("Latin", LATIN), ("Italian", ITALIAN)):
        for mend in ("ordered, common 200 as 8 marks", "ordered, common 50 as 4 marks", "ordered, common 8 as 8 marks", "ordered, common 4 as 4 marks", "ordered, all words"):
            written, records = m2_text(source, mend, fixed=True)
            words = written[:11_000]
            planted = {w for w, r in zip(written, records) if r["mark"]}
            share = Counter(w for w, r in zip(words, records) if r["mark"])
            table = uneven(words, generator)
            inside = [w for w in table if w in planted]
            flagged = [w for w in table if table[w]["marks"]]
            sizes = " ".join(f"{''.join(w)} {n / len(words):.1%}" for w, n in share.most_common(8))
            print(f"     {label}, {mend}: marks {sum(share.values()) / len(words):.0%} of words ({sizes}); planted in the top 60: {len(inside)}; found {sum(w in planted for w in flagged)}; even {sum(table[w]['even'] for w in inside)}; below parts {sum(table[w]['below'] for w in inside)}; false {sum(w not in planted for w in flagged)}; median z planted {statistics.median([table[w]['z'] for w in inside] or [math.nan]):+.1f}, others {statistics.median(table[w]['z'] for w in table if w not in planted):+.1f}")


def five(word: Word) -> tuple[str, ...]:
    """
    Beginning, closing glyph, final y, number of e and tall glyph of a word; defined for every word.
    """
    body = word[:-1] if word[-1] == "y" and len(word) > 1 else word
    return "".join(split(word)[0]) or NONE, body[-1] if body[-1] in CLOSING else NONE, "y" if word[-1] == "y" else NONE, str(min(word.count("e"), 3)), next((g for g in word if g in TALL), NONE)


def distances(codes: numpy.ndarray, first: int, generator: numpy.random.Generator) -> tuple[numpy.ndarray, numpy.ndarray]:
    """
    Total variation distance between the two lines for every part, and the same for DEALS deals of the words.
    """
    size = len(codes)
    order = generator.random((DEALS, size)).argsort(1)
    mask = numpy.zeros((DEALS + 1, size))
    mask[0, :first] = 1
    numpy.put_along_axis(mask[1:], order[:, :first], 1, axis=1)
    out = numpy.zeros((DEALS + 1, codes.shape[1]))
    for part in range(codes.shape[1]):
        hot = (codes[:, part][:, None] == numpy.unique(codes[:, part])[None, :]).astype(float)
        upper = mask @ hot
        out[:, part] = 0.5 * numpy.abs(upper / first - (hot.sum(0)[None, :] - upper) / (size - first)).sum(1)
    return out[0], out[1:]


def part_stats(pairs: list[tuple[numpy.ndarray, int]], generator: numpy.random.Generator) -> numpy.ndarray:
    """
    For every part the excess of the distance over the deals in sd of the mean; then per pair, in sd of its own
    deals: the most changed part, the second, the mean of all; and the correlation of the changes of two parts.
    """
    real = numpy.zeros((len(pairs), len(PART_NAMES)))
    score = numpy.zeros((len(pairs), len(PART_NAMES)))
    dealt = numpy.zeros((DEALS, len(PART_NAMES)))
    for i, (codes, size) in enumerate(pairs):
        real[i], null = distances(codes, size, generator)
        dealt += null / len(pairs)
        score[i] = (real[i] - null.mean(0)) / numpy.maximum(null.std(0), 1e-9)
    ranked = numpy.sort(score, axis=1)
    together = numpy.corrcoef(score.T)[~numpy.eye(len(PART_NAMES), dtype=bool)].mean()
    return numpy.concatenate([(real.mean(0) - dealt.mean(0)) / dealt.std(0), [ranked[:, -1].mean(), ranked[:, -2].mean(), score.mean(), together], real.mean(0), dealt.mean(0)])


def part_report(label: str, make, runs: int, generator: numpy.random.Generator) -> None:
    results = numpy.array([part_stats(make(), generator) for _ in range(runs)])
    mean, sd = results.mean(0), results.std(0, ddof=1) if runs > 1 else numpy.zeros(results.shape[1])
    cell = (lambda k, digits: f"{mean[k]:+.{digits}f} ± {sd[k]:.{digits}f}") if runs > 1 else (lambda k, digits: f"{mean[k]:+.{digits}f}")
    size = len(PART_NAMES)
    print(f"   {label}" + (f" ({runs} runs, mean ± sd)" if runs > 1 else ""))
    print("      distance above the deals, in sd: " + "; ".join(f"{name} {cell(k, 1)}" + (f" ({mean[size + 4 + k]:.3f} against {mean[2 * size + 4 + k]:.3f})" if runs == 1 else "") for k, name in enumerate(PART_NAMES)))
    print(f"      per pair, in sd of its own deals: the most changed part {cell(size, 3)}, the second {cell(size + 1, 3)}, mean of all {cell(size + 2, 3)}; correlation of the changes of two different parts {cell(size + 3, 3)}")


def t6(paragraphs: list[Paragraph], rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    print("  five parts read off every word; words inside the line only (first and last word left out), lines with 3+ such words; distance = total variation between the two lines; deals = the words of the two lines dealt to them again")
    values = [sorted({code[k] for p in paragraphs for line in p.lines for code in map(five, line)}) for k in range(len(PART_NAMES))]
    number = lambda word: [values[k].index(v) for k, v in enumerate(five(word))]
    for hand in HANDS:
        pairs, apart, pool = [], [], []
        for p in paragraphs:
            if p.hand != hand:
                continue
            rows = [numpy.array([number(w) for w in line[1:-1]]) if len(line) >= 5 else None for line in p.lines]
            pool += [r for r in rows if r is not None]
            pairs += [(numpy.concatenate([a, b]), len(a)) for a, b in zip(rows, rows[1:]) if a is not None and b is not None]
            apart += [(numpy.concatenate([a, b]), len(a)) for a, b in zip(rows, rows[2:]) if a is not None and b is not None]

        def dealt() -> list[tuple[numpy.ndarray, int]]:
            return [(both[generator.permutation(len(both))], size) for both, size in pairs]

        def one_part(share: float) -> list[tuple[numpy.ndarray, int]]:
            planted = []
            for both, size in dealt():
                part = rng.randrange(len(PART_NAMES))
                column = rng.choice(pool)[:, part].tolist()
                for i in range(size):
                    if rng.random() < share:
                        both[i, part] = rng.choice(column)
                planted.append((both, size))
            return planted

        def whole_line() -> list[tuple[numpy.ndarray, int]]:
            return [(numpy.concatenate([other, both[size:]]), len(other)) for both, size in dealt() for other in [rng.choice(pool)]]

        print(f"\n  hand {hand}: {len(pairs)} pairs of neighbouring lines, {len(apart)} pairs two apart")
        part_report("manuscript, neighbouring lines", lambda: pairs, 1, generator)
        part_report("manuscript, lines two apart", lambda: apart, 1, generator)
        part_report("control, words of the two lines dealt again", dealt, 10, generator)
        part_report("planted, ONE part of the upper line redrawn from another line of the hand in 50 % of its words", lambda: one_part(0.5), 5, generator)
        part_report("planted, ONE part of the upper line redrawn from another line of the hand in all its words", lambda: one_part(1.0), 5, generator)
        part_report("planted, the WHOLE upper line taken from elsewhere in the hand", whole_line, 5, generator)


def fit(row: Counter, pool: Counter, value: str) -> float:
    """
    Bits by which the row (pulled to the pool) predicts the value better than the pool does.
    """
    kinds = len(pool) + 1
    common = (pool[value] + ALPHA) / (sum(pool.values()) + ALPHA * kinds)
    return math.log2((row[value] + ALPHA * kinds * common) / (sum(row.values()) + ALPHA * kinds) / common)


def seam_tables(paragraphs: list[Paragraph]) -> dict[str, dict[str, Counter]]:
    """
    From longer words only: beginning after a last glyph, last glyph before a beginning, second glyph after a
    first glyph, glyph before a last glyph; and the pools of beginnings and ends.
    """
    tables = {name: defaultdict(Counter) for name in ("seam", "back", "second", "before")}
    tables["starts"], tables["ends"] = Counter(), Counter()
    for p in paragraphs:
        for line in p.lines:
            for a, b in zip(line, line[1:]):
                if len(a) > 1 and len(b) > 1:
                    tables["seam"][a[-1]][b[0]] += 1
                    tables["back"][b[0]][a[-1]] += 1
                    tables["starts"][b[0]] += 1
                    tables["ends"][a[-1]] += 1
            for w in line:
                if len(w) > 2:
                    tables["second"][w[0]][w[1]] += 1
                    tables["before"][w[-1]][w[-2]] += 1
    return tables


def readings(tables: dict, sign: str, before: Word, after: Word) -> tuple[float, float, float]:
    """
    Bits for the three readings of a lone glyph: an end with no word, the first glyph of the next word, the last
    glyph of the word before.
    """
    as_end = fit(tables["seam"][sign], tables["starts"], after[0])
    as_first = fit(tables["second"][sign], tables["starts"], after[0]) + fit(tables["back"][sign], tables["ends"], before[-1])
    as_last = as_end + fit(tables["before"][sign], tables["ends"], before[-1])
    return as_end, as_first, as_last


def t7(paragraphs: list[Paragraph], rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    names = ("end with no word", "first glyph of the next word", "last glyph of the word before")
    known = Counter(w for p in paragraphs for line in p.lines for w in line)
    print("  a) single-glyph words inside lines between two longer words; bits per place for three readings (0 = no better than the common beginnings and ends); tables from pairs of longer words of the same hand")
    for hand in HANDS:
        mine = [p for p in paragraphs if p.hand == hand]
        tables = seam_tables(mine)
        places = [(line[i][0], line[i - 1], line[i + 1]) for p in mine for line in p.lines for i in range(1, len(line) - 1) if len(line[i]) == 1 and len(line[i - 1]) > 1 and len(line[i + 1]) > 1]
        words = sum(len(line) for p in mine for line in p.lines)
        lone = sum(len(w) == 1 for p in mine for line in p.lines for w in line)
        sizes = Counter(x for x, _, _ in places)
        longer = [(a, b) for p in mine for line in p.lines for a, b in zip(line, line[1:]) if len(a) > 1 and len(b) > 1]
        chance_first = {x: statistics.fmean(known[(x,) + b] >= 2 for _, b in rng.sample(longer, 2000)) for x in sizes}
        chance_last = {x: statistics.fmean(known[a + (x,)] >= 2 for a, _ in rng.sample(longer, 2000)) for x in sizes}
        print(f"\n  hand {hand}: {lone} single-glyph words of {words} ({lone / words:.1%}); {len(places)} stand between two longer words: " + " ".join(f"{x} {n}" for x, n in sizes.most_common(10)))
        print(f"     {'glyph':<6}{'n':>5}   {'end':>7}{'first':>7}{'last':>7}   best reading (lead over the next, in its standard errors)        labels permuted: end / first / last          glyph + next word is a word (chance) | word before + glyph is a word (chance)")
        for x, n in sizes.most_common():
            if n < MIN_LONE:
                continue
            scores = numpy.array([readings(tables, x, a, b) for y, a, b in places if y == x])
            mean = scores.mean(0)
            order = numpy.argsort(-mean)
            lead = scores[:, order[0]] - scores[:, order[1]]
            mixed = numpy.array([numpy.mean([readings(tables, x, a, b) for _, a, b in rng.sample(places, n)], axis=0) for _ in range(200)])
            joined_first = statistics.fmean(known[(x,) + b] >= 2 for y, _, b in places if y == x)
            joined_last = statistics.fmean(known[a + (x,)] >= 2 for y, a, _ in places if y == x)
            print(f"     {x:<6}{n:>5}   {mean[0]:>+7.2f}{mean[1]:>+7.2f}{mean[2]:>+7.2f}   {names[order[0]]:<30} ({lead.mean() / (lead.std(ddof=1) / math.sqrt(n)):+.1f})   " + " / ".join(f"{mixed[:, k].mean():+.2f} ± {mixed[:, k].std():.2f}" for k in range(3)) + f"   {joined_first:.0%} ({chance_first[x]:.0%}) | {joined_last:.0%} ({chance_last[x]:.0%})")
        for x in ("y", "s", "l"):
            after = [b for y, _, b in places if y == x]
            row = tables["seam"][x]
            if len(after) >= MIN_LONE:
                print(f"     after a lone {x} the next word begins: " + " ".join(f"{g} {n / len(after):.0%}" for g, n in Counter(b[0] for b in after).most_common(5)) + f"   | after a longer word on -{x}: " + " ".join(f"{g} {n / sum(row.values()):.0%}" for g, n in row.most_common(5)) + f"   | second glyph of words on {x}-: " + " ".join(f"{g} {n / sum(tables['second'][x].values()):.0%}" for g, n in tables["second"][x].most_common(5)))
        print("     planted, the same number of places for every glyph, 100 runs: mean bits end / first / last, and how often the planted reading wins")
        by_end, by_first, by_last = defaultdict(list), defaultdict(list), defaultdict(list)
        for p in mine:
            for line in p.lines:
                for i, w in enumerate(line):
                    if i and len(line[i - 1]) > 1 and len(w) > 1:
                        by_end[line[i - 1][-1]].append(w)
                    if i and len(line[i - 1]) > 1 and len(w) > 2:
                        by_first[w[0]].append((line[i - 1], w[1:]))
                    if i < len(line) - 1 and len(w) > 2 and len(line[i + 1]) > 1:
                        by_last[w[-1]].append((w[:-1], line[i + 1]))
        for x, n in sizes.most_common():
            if n < MIN_LONE:
                continue
            makers = {
                names[0]: (lambda: [(rng.choice(longer)[0], rng.choice(by_end[x])) for _ in range(n)]) if len(by_end[x]) >= MIN_ROW else None,
                names[1]: (lambda: [rng.choice(by_first[x]) for _ in range(n)]) if len(by_first[x]) >= MIN_ROW else None,
                names[2]: (lambda: [rng.choice(by_last[x]) for _ in range(n)]) if len(by_last[x]) >= MIN_ROW else None,
            }
            cells = []
            for k, (name, make) in enumerate(makers.items()):
                if make is None:
                    cells.append(f"{name}: too few such words in the text")
                    continue
                runs = numpy.array([numpy.mean([readings(tables, x, a, b) for a, b in make()], axis=0) for _ in range(100)])
                cells.append(f"{name}: {' / '.join(f'{v:+.2f}' for v in runs.mean(0))}, wins in {int((runs.argmax(1) == k).sum())}")
            print(f"       {x}: " + "; ".join(cells))

    print("\n  b) which glyphs stand alone; against the last glyph, the first glyph and all glyphs of the longer words of the paragraph text (hands 1 to 3)")
    text = [w for p in paragraphs if p.hand in HANDS for line in p.lines for w in line]
    pools = {"last": Counter(w[-1] for w in text if len(w) > 1), "first": Counter(w[0] for w in text if len(w) > 1), "any": Counter(g for w in text if len(w) > 1 for g in w)}
    inside = Counter(w for p in paragraphs for line in p.lines for w in line[1:])
    letters = [line[0][0] for p in paragraphs if p.hand in HANDS for line in p.lines[1:] if len(line[0]) > 2 and inside[line[0][1:]] >= MIN_BASE and inside[line[0][1:]] > inside[line[0]]]
    rings = defaultdict(list)
    for row in Path("f57v_prstence.tsv").read_text().splitlines()[1:]:
        ring, _, piece = row.split("\t")[:3]
        signs = SIGN.findall(piece.replace("'", ""))
        if len(signs) == 1:
            rings[ring].append({"f": "p"}.get(signs[0], signs[0]))
    alone = {
        "single-glyph words in the text": [w[0] for w in text if len(w) == 1],
        "extra letter of the first word of a line": letters,
        "column of f49v": read_f49v()[0],
        "column of f66r": margin("f66r", 16, 49)[0],
        "column of f76r": margin("f76r")[0],
        "f57v, ring 1 (lone glyphs)": rings["1"],
        "f57v, ring 3 (lone glyphs)": rings["3"],
        "f57v, ring 4 (lone glyphs)": rings["4"],
        "f57v, ring 2 (the series)": rings["2"],
    }
    pools["lone"] = Counter(alone["single-glyph words in the text"])

    def apart(signs: list[str], pool: Counter) -> float:
        seen = Counter(signs)
        return 0.5 * sum(abs(seen[g] / len(signs) - pool[g] / sum(pool.values())) for g in set(seen) | set(pool))

    print("     " + "; ".join(f"{name} glyph of a longer word: " + " ".join(f"{g} {n / sum(pool.values()):.0%}" for g, n in pool.most_common(9)) for name, pool in pools.items() if name in ("last", "first")))
    print(f"     {'place':<42}{'signs':>6}   distance (half the sum of the differences of shares; 0 = the same, 1 = nothing in common) to the last / first / all glyphs of words / lone glyphs of the text, in brackets what the same number of signs drawn from that very distribution gives; then n and q: seen (expected if drawn from the last, from the first glyphs)")
    for name, signs in alone.items():
        cells = []
        for k in ("last", "first", "any", "lone"):
            drawn = [apart(rng.choices(list(pools[k]), list(pools[k].values()), k=len(signs)), pools[k]) for _ in range(200)]
            cells.append(f"{apart(signs, pools[k]):.2f} ({statistics.fmean(drawn):.2f})")
        rates = {g: (pools["last"][g] / sum(pools["last"].values()), pools["first"][g] / sum(pools["first"].values())) for g in ("n", "q")}
        rare = sum(pools["any"][g] < 5 for g in signs)
        top = " ".join(f"{g} {n / len(signs):.0%}" for g, n in Counter(signs).most_common(8))
        print(f"     {name:<42}{len(signs):>6}   {' / '.join(cells)}; " + "; ".join(f"{g} {signs.count(g)} ({rates[g][0] * len(signs):.1f}, {rates[g][1] * len(signs):.1f})" for g in ("n", "q")) + f"; signs that are rare or absent in words {rare}; {top}")

    items = []
    for row in Path("f57v_polozky.tsv").read_text().splitlines()[1:]:
        ring, group, word = row.split("\t")[:3]
        signs = [{"f": "p"}.get(g, g) for g in (SIGN.findall(piece.replace("'", ""))[0] for piece in group.split())]
        items.append((signs, tuple(GLYPHS.findall(re.sub(r"@\d+;", "", word)))))
    print(f"\n  c) f57v, {len(items)} items 'glyphs + word' (data/f57v_polozky.tsv): the last glyph of the group as the last glyph of a word before")
    print("     " + "  ".join(f"{' '.join(signs)} | {''.join(word)}" for signs, word in items))
    sources = {"hand 1": [p for p in paragraphs if p.hand == "1"], "hands 1 to 3": [p for p in paragraphs if p.hand in HANDS]}
    for title, source in sources.items():
        pairs = [(a[-1], b[0]) for p in source for line in p.lines for a, b in zip(line, line[1:]) if len(a) > 1 and len(b) > 1]
        column_test(f"table of {title}, longer words, first glyph", [signs[-1] for signs, _ in items], [word[0] for _, word in items], list(range(len(items))), Seam(pairs), rng, generator)
        tables = seam_tables(source)
        usable = [(signs[-1], word) for signs, word in items if sum(tables["second"][signs[-1]].values()) >= MIN_ROW]
        joined = [known[(x,) + word] for x, word in usable]
        print(f"       the same glyph as the torn-off first glyph of the word ({title}): {len(usable)} items with a known first glyph, {statistics.fmean(fit(tables['second'][x], tables['starts'], word[0]) for x, word in usable):+.2f} bits per item; glyph + word stands in the text as a word in {sum(n > 0 for n in joined)} of them")

    print("\n  d) f57v, neighbouring glyphs of a group before a word: how common the pair is as (last glyph, first glyph) of neighbouring words, as neighbours inside a word, as the first two and the last two glyphs of a word (hands 1 to 3; lift = seen / expected from the two glyphs apart)")
    tables = seam_tables(sources["hands 1 to 3"])
    seam_total = sum(tables["starts"].values())
    inner = Counter((a, b) for w in text if len(w) > 1 for a, b in zip(w, w[1:]))
    inner_left = Counter(a for (a, _), n in inner.items() for _ in range(n))
    inner_right = Counter(b for (_, b), n in inner.items() for _ in range(n))
    heads = Counter(w[:2] for w in text if len(w) > 2)
    tails = Counter(w[-2:] for w in text if len(w) > 2)
    couples = [(a, b) for signs, _ in items for a, b in zip(signs, signs[1:])]

    def seam_lift(a: str, b: str) -> float:
        return (tables["seam"][a][b] + ALPHA) * seam_total / ((tables["ends"][a] + ALPHA) * (tables["starts"][b] + ALPHA))

    def inner_lift(a: str, b: str) -> float:
        return (inner[a, b] + ALPHA) * sum(inner.values()) / ((inner_left[a] + ALPHA) * (inner_right[b] + ALPHA))

    borders = Counter((a, b) for a, row in tables["seam"].items() for b, n in row.items() for _ in range(n))
    order = [pair for pair, _ in borders.most_common()]
    usable = [(a, b) for a, b in couples if tables["ends"][a] >= MIN_END and tables["starts"][b] >= MIN_END]
    for a, b in dict.fromkeys(couples):
        place = f"{order.index((a, b)) + 1}. of {len(order)} kinds of border, {borders[a, b] / seam_total:.2%} of all borders" if (a, b) in borders else "never a border"
        rare = "" if (a, b) in usable else "  [too rare as an end or a beginning to count]"
        print(f"     {a} {b} (x{couples.count((a, b))}): across a space {tables['seam'][a][b]} of {tables['ends'][a]} words on -{a}, lift {seam_lift(a, b):.2f}, {place}; inside a word {inner[a, b]}, lift {inner_lift(a, b):.2f}; words beginning {a}{b} {heads[a, b] / sum(heads.values()):.2%}; words ending {a}{b} {tails[a, b] / sum(tails.values()):.2%}{rare}")
    for name, lift in (("across a space", seam_lift), ("inside a word", inner_lift)):
        real = statistics.fmean(math.log2(lift(a, b)) for a, b in usable)
        seconds = [b for _, b in usable]
        mixed = [statistics.fmean(math.log2(lift(a, b)) for (a, _), b in zip(usable, rng.sample(seconds, len(seconds)))) for _ in range(2000)]
        print(f"     {name}: mean log2 lift of the {len(usable)} pairs of common glyphs {real:+.2f}; the second glyphs shuffled among the pairs {statistics.fmean(mixed):+.2f} ± {statistics.stdev(mixed):.2f}, as high in {sum(m >= real for m in mixed)} of 2000")
    share_of_borders = sum(borders[a, b] for a, b in set(usable)) / seam_total
    drawn = [sum(borders[pair] for pair in set(rng.sample(order, len(set(usable))))) / seam_total for _ in range(2000)]
    print(f"     the {len(set(usable))} different pairs together are {share_of_borders:.1%} of all borders between longer words; as many kinds of border picked at random {statistics.fmean(drawn):.1%} ± {statistics.stdev(drawn):.1%}; the commonest {len(set(usable))} kinds {sum(borders[pair] for pair in order[:len(set(usable))]) / seam_total:.1%}")
    usual = [g for signs, _ in items for g in signs]
    rate = pools["last"]["n"] / sum(pools["last"].values())
    print(f"     glyphs of the groups: {' '.join(f'{g} {n}' for g, n in Counter(usual).most_common())}; n among them {usual.count('n')}, expected if drawn from the last glyphs of words {rate * len(usual):.1f}")


if __name__ == "__main__":
    main()
