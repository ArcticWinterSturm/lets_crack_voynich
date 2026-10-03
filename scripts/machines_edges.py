"""
Machines derived from the edges of the line and from the chain of words (RemoteFox, 2 Oct 2026)

Part "rates": what turns how often. For six parts of the word (beginning, front piece, count of e, back piece,
first glyph, last glyph), on the paragraph text of hands 1, 2 and 3:
- the ladder: bits the sheet says about the part, the page inside the sheet, the paragraph inside the page, the
  line inside the paragraph, the neighbouring word inside the line; every step above the same words shuffled
  inside the next coarser unit; and what the place in the line and the first line of the paragraph say,
- the memory: the part of word n against the same part of word n+1, n+2, n+3 inside the line, across the line
  break, and down the left and the right edge,
- the seam inside the line and across the line break,
- what the first word of a line, the first word of a paragraph and the last word of a line do in every part,
- whether the first glyph of the line or of the paragraph, or the last word of the line, says anything about
  the words of the line,
- the stepping of the first glyph of the line: by hand, by section, by the place of the line in the paragraph;
  a fixed cycle, or avoidance with a direction,
- controls: the same text shuffled, and a text with a setting planted on one level only.

Part "machines": ten ciphers built on those properties, each written over one text of every language group
and measured as the family of scripts/cipher_family.py, with the measures of the edges next to the manuscript.
Part "examples": AQUA and one sentence by every machine. Part "figures": images/stroje/okraje_NN_*.svg.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/machines_edges.py rates
"""

from __future__ import annotations

import re
import sys
import json
import math
import random
import textwrap
import statistics
from pathlib import Path
from lines import GLYPHS
from facts import FACTS
from facts import Context
from q_marker import LOCUS
from slot_rings import cut
from core_gain import gain
from functools import cache
from core_gain import cores
from slot_rings import three
from q_marker import tokenize
from q_marker import PAGE_VAR
from lm_gain import read_text
from slot_rings import mutual
from figure_parts import svg
from figure_parts import text
from figure_parts import BLUE
from figure_parts import PALE
from figure_parts import RUST
from figure_parts import SOFT
from figure_parts import GREEN
from figure_parts import arrow
from figure_parts import polar
from figure_parts import table
from figure_parts import wheel
from figure_parts import turning
from slot_rings import entropy
from cipher_family import GAIN
from collections import Counter
from cipher_family import onset
from q_marker import PAGE_HEADER
from cipher_family import traces
from cipher_family import VOWELS
from dataclasses import dataclass
from multiprocessing import Pool
from cipher_family import variety
from cipher_family import ranking
from syllable_id import syllabify
from collections import defaultdict
from lines import voynich_paragraphs

PARTS = ("beginning", "front piece", "count of e", "back piece", "first glyph", "last glyph")
SHUFFLES = 10
HANDS = "123"
STORE = Path("machines_edges")
N = 17
OUTPUT = 20000
SHEET_LINES = 30
SOURCE = "latin_herbarium_egerton747"
PHRASE = "aqua vite bis in die"
MARKS = ["", "y", "d", "s", "o"]
TALL = ["p", "t", "k", "f"]
CHECK = ["", "o", "qo"]
COUNTS = ["am", "aiin", "al", "ar", "y"]
STARTS = ["daiin", "saiin", "dain", "sain", "y", "sol", "sar", "dar"]
ENDS = ["dam", "am", "daiin", "dy", "dal", "oly", "otam", "aiin"]
GLUE = {"t": "y", "k": "y", "l": "o", "a": "s", "sh": "d", "ch": "y", "e": "o"}
CORES = ["", "k", "ch", "t", "sh", "kch", "tch", "lk", "l", "s", "cth", "lch", "d", "pch", "r", "ckh", "p"]

Word = tuple[str, ...]


@dataclass
class Token:
    parts: tuple
    hand: str
    section: str
    sheet: str
    page: str
    paragraph: int
    line: int
    at: int
    size: int
    row: int


@dataclass
class Tool:
    """
    One machine: what marks the line (free, counter, column, glued), what the line sets (mark, row), the chain
    between words (stop, check), the first word of a paragraph (key, plain), the return to rest at the end of
    the line, words without a message at the edges, a word that counts the line, and the ring of bare cores.
    """

    code: str
    name: str
    mark: str = ""
    sets: str = ""
    chain: str = ""
    paragraph: str = ""
    rest: bool = False
    nulls: bool = False
    count: bool = False
    bare: bool = False


TOOLS = [
    Tool("O1", "wheel set by the line mark", mark="free", sets="mark"),
    Tool("O2", "chain with a stop", chain="stop", rest=True),
    Tool("O3", "strip moved line by line", sets="row"),
    Tool("O4", "paragraph key by the tall glyph", paragraph="key"),
    Tool("O5", "two passes, the column is a second message", mark="column"),
    Tool("O6", "words without a message at the edges", nulls=True),
    Tool("O7", "seam as a check sign", chain="check", bare=True),
    Tool("O8", "line counter", mark="counter", sets="mark"),
    Tool("O9", "check word at the end of the line", count=True),
    Tool("O10", "chain with a stop and the habits of the edges", mark="glued", chain="stop", paragraph="plain", rest=True),
]


@dataclass
class Leaf:
    name: str
    hand: str
    section: str
    sheet: str
    paragraphs: list


def main() -> None:
    STORE.mkdir(exist_ok=True)
    chosen = sys.argv[1:] or ["rates"]
    if "rates" in chosen:
        rates()
    if "machines" in chosen:
        machines([c for c in chosen if c.startswith("O")])
    if "marks" in chosen:
        remark()
    if "summary" in chosen:
        summary()
    if "examples" in chosen:
        examples()
    if "figures" in chosen:
        figures()


def leaves() -> list[Leaf]:
    out, page, running = [], None, False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            marks = dict(PAGE_VAR.findall(header.group(2)))
            page = Leaf(header.group(1), marks.get("H", "?"), marks.get("I", "?"), marks.get("Q", "?") + marks.get("B", "?"), [])
            out.append(page)
            running = False
            continue
        locus = LOCUS.match(raw)
        if not locus or page is None or locus.group(4) != "P":
            continue
        body = locus.group(6)
        words = [tuple(GLYPHS.findall(w)) for w in tokenize(body) if w and "?" not in w]
        if "<%>" in body or locus.group(3) in "@*" or not running:
            page.paragraphs.append([])
            running = True
        if words:
            page.paragraphs[-1].append(words)
        if "<$>" in body:
            running = False
    return out


def features(word: Word) -> tuple:
    found = cut(word)
    first = {"f": "p", "cfh": "cph"}.get(word[0], word[0])
    if not found:
        return (None, None, None, None, first, word[-1])
    front, count, back = three(found)
    return (found[0], front or "-", count or "-", back or "-", first, word[-1])


def tokens(pages: list[Leaf], hands: str) -> list[Token]:
    out, paragraph, line = [], 0, 0
    for page in pages:
        if page.hand not in hands:
            continue
        for block in page.paragraphs:
            paragraph += 1
            for row, words in enumerate(block):
                line += 1
                for at, word in enumerate(words):
                    out.append(Token(features(word), page.hand, page.section, page.sheet, page.name, paragraph, line, at, len(words), row))
    return out


def grouped(text: list[Token], key, keep=None) -> list[list[int]]:
    found = defaultdict(list)
    for i, token in enumerate(text):
        if keep is None or keep(token):
            found[key(token)].append(i)
    return list(found.values())


def excess(values: list, groups: list[list[int]], score, rng: random.Random, shuffles: int = SHUFFLES) -> float:
    """
    The score of the values minus its mean when the values are shuffled inside every group.
    """
    mixed = []
    for _ in range(shuffles):
        dealt = values[:]
        for members in groups:
            moved = [values[i] for i in members]
            rng.shuffle(moved)
            for i, value in zip(members, moved):
                dealt[i] = value
        mixed.append(score(dealt))
    return score(values) - statistics.mean(mixed)


def by_unit(text: list[Token], k: int, unit):
    keys = [unit(t) for t in text]
    return lambda values: mutual([(key, v[k]) for key, v in zip(keys, values) if key is not None and v[k] is not None])


def by_pairs(pairs: list[tuple[int, int]], a: int, b: int):
    return lambda values: mutual([(values[i][a], values[j][b]) for i, j in pairs if values[i][a] is not None and values[j][b] is not None])


def paired(text: list[Token], pairs: list[tuple[int, int]], a: int, b: int, rng: random.Random, key=lambda t: t.page, shuffles: int = SHUFFLES, within: bool = False, whole: bool = False) -> float:
    """
    Bits part a of the first word of a pair says about part b of the second, above the second words dealt again
    among the pairs whose first word stands in the same unit (the page). With within, the bits are counted
    inside every unit apart and averaged, so that a tie that means something else on every page is seen too.
    With whole, the first words are dealt again among themselves instead (one first word with all its second
    words stays together), so that second words which resemble each other because they share a line or a
    paragraph do not count as a tie to the first word.
    """
    found = [(i, j) for i, j in pairs if text[i].parts[a] is not None and text[j].parts[b] is not None]
    groups = defaultdict(list)
    heads = defaultdict(list)
    for n, (i, _) in enumerate(found):
        groups[key(text[i])].append(n)
        if i not in heads[key(text[i])]:
            heads[key(text[i])].append(i)
    firsts = [text[i].parts[a] for i, _ in found]
    seconds = [text[j].parts[b] for _, j in found]
    mixed = []

    def score(left: list, right: list) -> float:
        if not within:
            return mutual(list(zip(left, right)))
        return sum(len(members) / len(found) * mutual([(left[n], right[n]) for n in members]) for members in groups.values())

    for _ in range(shuffles):
        if whole:
            swap = {}
            for members in heads.values():
                swap.update(zip(members, rng.sample(members, len(members))))
            mixed.append(score([text[swap[i]].parts[a] for i, _ in found], seconds))
            continue
        dealt = seconds[:]
        for members in groups.values():
            moved = [seconds[n] for n in members]
            rng.shuffle(moved)
            for n, value in zip(members, moved):
                dealt[n] = value
        mixed.append(score(firsts, dealt))
    return score(firsts, seconds) - statistics.mean(mixed)


def inside(token: Token) -> bool:
    return 0 < token.at < token.size - 1


def place(token: Token) -> str | None:
    if token.size < 3:
        return None
    return "first" if token.at == 0 else "last" if token.at == token.size - 1 else "inside"


def ladder(text: list[Token], k: int, rng: random.Random) -> list[float]:
    """
    Bits about part k: of the sheet, the page in the sheet, the paragraph in the page, the line in the paragraph,
    the neighbour in the line (words inside the line only), the place in the line, the first line of the paragraph.
    """
    values = [t.parts for t in text]
    lines = grouped(text, lambda t: t.line, inside)
    near = [(a, b) for members in lines for a, b in zip(members, members[1:])]
    return [
        excess(values, [list(range(len(text)))], by_unit(text, k, lambda t: t.sheet), rng),
        excess(values, grouped(text, lambda t: t.sheet), by_unit(text, k, lambda t: t.page), rng),
        excess(values, grouped(text, lambda t: t.page), by_unit(text, k, lambda t: t.paragraph), rng),
        excess(values, grouped(text, lambda t: t.paragraph), by_unit(text, k, lambda t: t.line), rng),
        excess(values, lines, by_pairs(near, k, k), rng),
        excess(values, grouped(text, lambda t: t.line), by_unit(text, k, place), rng),
        excess(values, grouped(text, lambda t: t.paragraph), by_unit(text, k, lambda t: t.row == 0), rng),
    ]


def links(text: list[Token]) -> dict[str, list[tuple[int, int]]]:
    """
    Pairs of words: inside the line 1, 2 and 3 apart (words inside the line only), neighbours of any place, the
    last word of a line with the first of the next, first under first, last under last (lines of one paragraph;
    the first line of a paragraph is left out of the vertical pairs), the first and the last word of a line with
    every word inside it, the first word of a paragraph with every word of its later lines.
    """
    out = defaultdict(list)
    whole = grouped(text, lambda t: t.line)
    for members in whole:
        core = members[1:-1]
        for gap in (1, 2, 3):
            out[f"apart {gap}"] += list(zip(core, core[gap:]))
        out["neighbours"] += list(zip(members, members[1:]))
        if len(members) > 2:
            out["first to inside"] += [(members[0], i) for i in core]
            out["last to inside"] += [(members[-1], i) for i in core]
    for upper, lower in zip(whole, whole[1:]):
        if text[upper[0]].paragraph != text[lower[0]].paragraph:
            continue
        out["across the break"].append((upper[-1], lower[0]))
        if text[upper[0]].row > 0:
            out["first under first"].append((upper[0], lower[0]))
            out["last under last"].append((upper[-1], lower[-1]))
    for members in grouped(text, lambda t: t.paragraph):
        out["paragraph to later lines"] += [(members[0], i) for i in members if text[i].row > 0]
    return out


def rates() -> None:
    pages = leaves()
    rng = random.Random(1)
    report = {}
    for hand in HANDS:
        text = tokens(pages, hand)
        values = [t.parts for t in text]
        fit = sum(v[0] is not None for v in values)
        print(f"\n  hand {hand}: {len(text)} words of paragraph text, {fit / len(text):.1%} fit the pattern, {len({t.sheet for t in text})} sheets, {len({t.page for t in text})} pages, {len({t.paragraph for t in text})} paragraphs, {len({t.line for t in text})} lines", flush=True)
        print("   1. the ladder (bits above the same words shuffled inside the next coarser unit)")
        print(f"     {'part':<12}{'bits':>6}{'sheet':>8}{'page':>8}{'paragr.':>8}{'line':>8}{'neighb.':>8}  |{'place in line':>14}{'first line':>11}")
        for k, name in enumerate(PARTS):
            steps = ladder(text, k, rng)
            size = entropy(Counter(v[k] for v in values if v[k] is not None))
            report[f"ladder {hand} {name}"] = [size, *steps]
            print(f"     {name:<12}{size:6.2f}" + "".join(f"{s:8.3f}" for s in steps[:5]) + "  |" + f"{steps[5]:14.3f}{steps[6]:11.3f}", flush=True)
        found = links(text)
        lasts = grouped(text, lambda t: t.page, lambda t: t.at == t.size - 1)
        lines = grouped(text, lambda t: t.line)
        cores = grouped(text, lambda t: t.line, inside)
        print("   2. the memory: the same part of two words (bits above shuffling; inside the line the words inside it are shuffled, at the edges the second words of the pairs of the page)")
        print(f"     {'part':<12}{'n+1':>8}{'n+2':>8}{'n+3':>8}{'break':>8}{'left':>8}{'right':>8}")
        for k, name in enumerate(PARTS):
            row = [excess(values, cores, by_pairs(found[f"apart {gap}"], k, k), rng) for gap in (1, 2, 3)]
            row += [paired(text, found[key], k, k, rng) for key in ("across the break", "first under first", "last under last")]
            report[f"memory {hand} {name}"] = row
            print(f"     {name:<12}" + "".join(f"{v:8.3f}" for v in row), flush=True)
        print("   3. the seam: a part of a word against a part of the next word, inside the line (any place, shuffled inside the line) and across the break")
        for a, b in ((5, 4), (5, 0), (3, 0), (3, 1), (1, 1), (3, 3), (3, 2)):
            here = excess(values, lines, by_pairs(found["neighbours"], a, b), rng)
            there = paired(text, found["across the break"], a, b, rng)
            report[f"seam {hand} {PARTS[a]} -> {PARTS[b]}"] = [here, there]
            print(f"     {PARTS[a]:>12} -> {PARTS[b]:<12} inside {here:6.3f}   across the break {there:6.3f}")
        print("   4. the edges: share of a value at the edge against the words inside the line (the three largest moves of every part)")
        middle = [t for t in text if inside(t)]
        edges = {
            "first word of a line": [t for t in text if t.at == 0 and t.row > 0 and t.size > 2],
            "first word of a paragraph": [t for t in text if t.at == 0 and t.row == 0],
            "last word of a line": [t for t in text if t.at == t.size - 1 and t.size > 2],
        }
        for title, edge in edges.items():
            print(f"     {title} ({len(edge)} words, {sum(t.parts[0] is None for t in edge) / len(edge):.0%} do not fit the pattern; inside {sum(t.parts[0] is None for t in middle) / len(middle):.0%})")
            for k, name in enumerate(PARTS):
                a = Counter(t.parts[k] for t in edge if t.parts[k] is not None)
                b = Counter(t.parts[k] for t in middle if t.parts[k] is not None)
                na, nb = sum(a.values()), sum(b.values())
                bits = sum(n / na * math.log2((n / na) / ((b[v] + 0.5) / (nb + 0.5 * len(a)))) for v, n in a.items())
                moved = sorted(set(a) | set(b), key=lambda v: -abs(a[v] / na - b[v] / nb))[:3]
                report[f"edge {hand} {title} {name}"] = [bits, *[(v, a[v] / na, b[v] / nb) for v in moved]]
                print(f"        {name:<12} {bits:5.2f} bits apart   " + "   ".join(f"{v} {a[v] / na:.0%} / {b[v] / nb:.0%}" for v in moved))
        print("     variety of whole words at the edges: words, different words, share of the ten commonest, share of the words that stand once in their place")
        whole = defaultdict(list)
        for page in pages:
            if page.hand == hand:
                for block in page.paragraphs:
                    for row, line in enumerate(block):
                        if len(line) > 2:
                            whole["first word of a line"] += ["".join(line[0])] if row else []
                            whole["last word of a line"].append("".join(line[-1]))
                            whole["inside"] += ["".join(w) for w in line[1:-1]]
        for title, found_words in whole.items():
            for size in (len(whole["first word of a line"]),):
                seen = Counter(found_words[:size])
                total = sum(seen.values())
                report[f"variety {hand} {title}"] = [total, len(seen), sum(n for _, n in seen.most_common(10)) / total, sum(n == 1 for n in seen.values()) / total]
                print(f"        {title:<22} first {total} words: {len(seen)} different, ten commonest {sum(n for _, n in seen.most_common(10)) / total:.0%}, standing once {sum(n == 1 for n in seen.values()) / total:.0%}   " + " ".join(f"{w} {n}" for w, n in seen.most_common(8)))
        print("   5. does an edge word set the line? (bits a part of the edge word says about a part of every word inside the line, above the words dealt again inside the page; for the paragraph inside the sheet)")
        for title, key, pick in (("first glyph of the line", "first to inside", 4), ("beginning of the first word", "first to inside", 0), ("back piece of the last word", "last to inside", 3), ("last glyph of the line", "last to inside", 5), ("first glyph of the paragraph", "paragraph to later lines", 4)):
            row = [paired(text, found[key], pick, k, rng, (lambda t: t.sheet) if "paragraph" in title else (lambda t: t.page)) for k in range(len(PARTS))]
            inner = [paired(text, found[key], pick, k, rng, (lambda t: t.sheet) if "paragraph" in title else (lambda t: t.page), within=True, whole=True) for k in range(len(PARTS))]
            report[f"sets inside {hand} {title}"] = inner
            report[f"sets {hand} {title}"] = row
            print(f"     {title:<30}" + "  ".join(f"{PARTS[k]} {v:.3f}" for k, v in enumerate(row)), flush=True)
            print(f"     {'   inside every page, lines kept whole':<30}" + "  ".join(f"{PARTS[k]} {v:.3f}" for k, v in enumerate(inner)), flush=True)
        length = excess(values, lasts, by_unit(text, 5, lambda t: min(t.size, 12) if t.at == t.size - 1 else None), rng)
        print(f"     last glyph of the line against the number of words in the line: {length:.3f} bits")
    stepping(pages, report)
    controls(pages, rng)
    (STORE / "rates.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))


def column(pages: list[Leaf], hands: str, sections: str | None = None, word: int = 0) -> list[list[str]]:
    """
    The first glyph of the word at the given place of every line, paragraph by paragraph (f read as p).
    """
    out = []
    for page in pages:
        if page.hand in hands and (sections is None or page.section in sections):
            out += [[features(line[word])[4] if len(line) > word else None for line in block] for block in page.paragraphs]
    return out


def steps(blocks: list[list[str]], low: int, high: int) -> list[tuple[str, str]]:
    return [(a, b) for block in blocks for row, (a, b) in enumerate(zip(block, block[1:])) if low <= row < high and a and b]


def lean(pairs: list[tuple[str, str]]) -> int:
    seen = Counter(pairs)
    return sum(abs(n - seen[b, a]) for (a, b), n in seen.items() if a < b) + sum(n for (a, b), n in seen.items() if a > b and (b, a) not in seen)


def stepping(pages: list[Leaf], report: dict) -> None:
    """
    The first glyph of a line against the first glyph of the line under it.

    same: share of pairs with the same glyph, against the lines of the paragraph shuffled (the first line kept).
    lean: sum over pairs of glyphs of |a over b minus b over a|, against (1) every pair turned over by a coin and
    (2) the glyphs dealt again among the lines that stand at the same place of a paragraph (the drift along the
    paragraph is kept, the chain is not). best ring: the share of the steps that go to the commonest follower of
    their glyph; a fixed cycle would have it near 100 %.
    """
    rng = random.Random(2)
    print("\n  6. the first glyph of the line under the first glyph of the line above (lines of one paragraph)")
    groups = [(f"hand {h}", h, None) for h in HANDS] + [(f"section {s}", HANDS, s) for s in "HPBS"] + [("hands 1 2 3", HANDS, None)]
    spans = (("from line 2", 1, 99), ("line 1 to 2", 0, 1), ("line 2 to 3", 1, 2), ("line 3 to 4", 2, 3), ("from line 4", 3, 99))
    for name, hands, sections in groups:
        blocks = column(pages, hands, sections)
        for span, low, high in spans:
            if name.startswith("section") and low != 1 or (span != "from line 2" and name == "hands 1 2 3"):
                continue
            pairs = steps(blocks, low, high)
            if len(pairs) < 60:
                continue
            same = sum(a == b for a, b in pairs) / len(pairs)
            mixed, drift = [], []
            ranks = defaultdict(list)
            for block in blocks:
                for row, glyph in enumerate(block):
                    ranks[min(row, 8)].append(glyph)
            for _ in range(300):
                dealt = [block[:1] + rng.sample(block[1:], len(block) - 1) for block in blocks]
                mixed.append(sum(a == b for a, b in steps(dealt, low, high)) / max(1, len(steps(dealt, low, high))))
                pools = {row: rng.sample(found, len(found)) for row, found in ranks.items()}
                dealt = [[pools[min(row, 8)].pop() for row in range(len(block))] for block in blocks]
                drift.append(lean(steps(dealt, low, high)))
            real = lean(pairs)
            coin = []
            for _ in range(1000):
                coin.append(lean([(a, b) if rng.random() < 0.5 else (b, a) for a, b in pairs]))
            seen = Counter(pairs)
            follow = defaultdict(Counter)
            for a, b in pairs:
                follow[a][b] += 1
            ring = sum(max(row.values()) for row in follow.values()) / len(pairs)
            said = mutual(pairs) - statistics.mean(mutual(list(zip([a for a, _ in pairs], rng.sample([b for _, b in pairs], len(pairs))))) for _ in range(20))
            report[f"step {name} {span}"] = {"pairs": len(pairs), "same": same, "same shuffled": statistics.mean(mixed), "lean": real, "coin": [statistics.mean(coin), statistics.pstdev(coin), sum(c >= real for c in coin)], "drift": [statistics.mean(drift), statistics.pstdev(drift), sum(d >= real for d in drift)], "ring": ring, "bits": said, "q ch": [seen["q", "ch"], seen["ch", "q"]]}
            print(f"     {name:<12}{span:<12}{len(pairs):5} steps   same {same:5.1%} (shuffled {statistics.mean(mixed):5.1%})   lean {real:4} (coin {statistics.mean(coin):5.1f} ± {statistics.pstdev(coin):4.1f}, as high in {sum(c >= real for c in coin)} of 1000; place kept {statistics.mean(drift):5.1f} ± {statistics.pstdev(drift):4.1f}, as high in {sum(d >= real for d in drift)} of 300)   q over ch {seen['q', 'ch']}:{seen['ch', 'q']}   best ring {ring:.0%}   bits {said:.3f}", flush=True)
            if span == "from line 2":
                top = sorted({tuple(sorted(p)) for p in seen}, key=lambda p: -abs(seen[p] - seen[p[::-1]]))[:6]
                print("                             most one-way pairs (upper over lower : turned over): " + "  ".join(f"{a}/{b} {seen[a, b]}:{seen[b, a]}" for a, b in top))
    print("     the same pairs in every hand (upper over lower : turned over), lines from the second of a paragraph")
    for a, b in (("q", "ch"), ("q", "y"), ("y", "d"), ("q", "sh"), ("o", "s"), ("o", "q"), ("d", "q"), ("s", "q")):
        cells = []
        for hand in HANDS:
            seen = Counter(steps(column(pages, hand), 1, 99))
            cells.append(f"hand {hand} {seen[a, b]}:{seen[b, a]}")
        report[f"pair {a} {b}"] = cells
        print(f"        {a} over {b}:  " + "   ".join(cells))
    print("     steps along the ring d, q, y (d over q, q over y, y over d) against the steps the other way round")
    for hand in HANDS:
        seen = Counter(steps(column(pages, hand), 1, 99))
        along = seen["d", "q"] + seen["q", "y"] + seen["y", "d"]
        back = seen["q", "d"] + seen["y", "q"] + seen["d", "y"]
        triples = Counter((a, b, c) for block in column(pages, hand) for a, b, c in zip(block[1:], block[2:], block[3:]))
        report[f"ring {hand}"] = [along, back, triples["d", "q", "y"] + triples["q", "y", "d"] + triples["y", "d", "q"], triples["y", "q", "d"] + triples["q", "d", "y"] + triples["d", "y", "q"]]
        print(f"        hand {hand}: {along}:{back}; three lines in a row along the ring {report[f'ring {hand}'][2]}, the other way {report[f'ring {hand}'][3]}")
    print("     the same first glyph three lines in a row (lines from the second of a paragraph), against two steps free of each other")
    for hand in HANDS:
        blocks = [block[1:] for block in column(pages, hand)]
        pairs = [(a, b) for block in blocks for a, b in zip(block, block[1:])]
        runs = [(a, b, c) for block in blocks for a, b, c in zip(block, block[1:], block[2:])]
        same = sum(a == b for a, b in pairs) / len(pairs)
        report[f"three in a row {hand}"] = [sum(a == b == c for a, b, c in runs), len(runs), same * same * len(runs)]
        print(f"        hand {hand}: {sum(a == b == c for a, b, c in runs)} of {len(runs)} places; two free steps would give {same * same * len(runs):.1f}; a column of pairs that never repeat inside a pair would give 0")
    print("     lags: share of lines with the same first glyph 1, 2, 3, 4 lines below (shuffled inside the paragraph)")
    for hand in HANDS:
        blocks = column(pages, hand)
        cells = []
        for lag in (1, 2, 3, 4):
            real = [(a, b) for block in blocks for a, b in zip(block[1:], block[1 + lag :]) if a and b]
            mixed = []
            for _ in range(200):
                dealt = [block[:1] + rng.sample(block[1:], len(block) - 1) for block in blocks]
                found = [(a, b) for block in dealt for a, b in zip(block[1:], block[1 + lag :]) if a and b]
                mixed.append(sum(a == b for a, b in found) / len(found))
            cells.append(f"{lag}: {sum(a == b for a, b in real) / len(real):.1%} ({statistics.mean(mixed):.1%} ± {statistics.pstdev(mixed):.1%})")
            report[f"lag {hand} {lag}"] = [sum(a == b for a, b in real) / len(real), statistics.mean(mixed), statistics.pstdev(mixed)]
        print(f"        hand {hand}:  " + "   ".join(cells), flush=True)
    print("     the second word of the line, as a control (the same measure on its first glyph)")
    for hand in HANDS:
        pairs = steps(column(pages, hand, word=1), 1, 99)
        real = lean(pairs)
        coin = [lean([(a, b) if rng.random() < 0.5 else (b, a) for a, b in pairs]) for _ in range(1000)]
        same = sum(a == b for a, b in pairs) / len(pairs)
        report[f"second word {hand}"] = [len(pairs), same, real, statistics.mean(coin), statistics.pstdev(coin), sum(c >= real for c in coin)]
        print(f"        hand {hand}: {len(pairs)} steps, same {same:.1%}, lean {real} (coin {statistics.mean(coin):.1f} ± {statistics.pstdev(coin):.1f}, as high in {sum(c >= real for c in coin)} of 1000)", flush=True)


def controls(pages: list[Leaf], rng: random.Random) -> None:
    """
    The ladder on hand 2 with the words shuffled over the whole hand (every step should be zero) and with a made-up
    part planted on one level only: one value per sheet, per line, or copied from the neighbour, each in 30 % of
    the words (the step of that level should stand out and the others stay near zero).
    """
    text = tokens(pages, "2")
    print("\n  7. controls of the ladder (hand 2)")
    print(f"     {'text':<34}{'sheet':>8}{'page':>8}{'paragr.':>8}{'line':>8}{'neighb.':>8}  |{'place in line':>14}{'first line':>11}")
    kinds = ("shuffled over the hand", "planted: one value per sheet", "planted: one value per line", "planted: copied from the neighbour", "planted: own value at the line start")
    for kind in kinds:
        values = [t.parts for t in text]
        rng.shuffle(values)
        if kind.startswith("planted"):
            free = [str(rng.randrange(8)) for _ in text]
            sheet, line = {}, {}
            for i, t in enumerate(text):
                if "sheet" in kind and rng.random() < 0.3:
                    free[i] = sheet.setdefault(t.sheet, str(rng.randrange(8)))
                if "per line" in kind and rng.random() < 0.3:
                    free[i] = line.setdefault(t.line, str(rng.randrange(8)))
                if "neighbour" in kind and t.at and rng.random() < 0.3:
                    free[i] = free[i - 1]
                if "line start" in kind and t.at == 0 and rng.random() < 0.3:
                    free[i] = "x"
            values = [(v,) * len(PARTS) for v in free]
        mixed = [Token(v, t.hand, t.section, t.sheet, t.page, t.paragraph, t.line, t.at, t.size, t.row) for t, v in zip(text, values)]
        row = ladder(mixed, 3, rng)
        print(f"     {kind:<34}" + "".join(f"{s:8.3f}" for s in row[:5]) + "  |" + f"{row[5]:14.3f}{row[6]:11.3f}", flush=True)


@cache
def rings() -> tuple[list[str], list[str]]:
    """
    The seventeen commonest front pieces and back pieces of the paragraph words of hands 1, 2 and 3; the back
    piece am is left out (it is kept for the end of the line) and the next commonest takes its place.
    """
    words = [three(found) for page in leaves() if page.hand in HANDS for block in page.paragraphs for line in block for found in map(cut, line) if found]
    front = [v for v, _ in Counter(w[0] for w in words).most_common(N)]
    back = [v for v, _ in Counter(w[2] for w in words).most_common(N + 1) if v != "am"][:N]
    return front, back


def choices(tool: Tool, state: dict, row: int) -> list:
    if tool.mark in ("free", "column"):
        return list(range(len(MARKS)))
    if tool.mark == "counter":
        return [state["counter"] % len(MARKS)]
    if tool.paragraph == "key" and row == 0:
        return list(range(len(TALL)))
    if tool.paragraph == "plain" and row == 0:
        return [0, 1]
    return [None]


def begin(tool: Tool, state: dict, row: int, choice) -> None:
    if tool.chain == "stop":
        state["front"], state["back"] = 0, 0
    if tool.sets == "mark":
        state["back"] = 3 * choice
    if tool.sets == "row":
        state["back"] = row
    if tool.paragraph == "key" and row == 0:
        state["front"] = 4 * choice


def one(tool: Tool, state: dict, unit: tuple[int, int], first: bool, last: bool, row: int, choice) -> tuple | None:
    """
    The word for one syllable with the tool in the given state: the word, the places of its front and back piece,
    and the pieces (what was put before it, front piece, count of e, back piece). None when the choice is not allowed.
    """
    front, back = (CORES, rings()[1]) if tool.bare else rings()
    head, place = unit
    a = (head + state["front"]) % N
    b = (place % N + state["key"] + state["back"]) % N
    count = "e" * (place // N)
    if not front[a] + count + back[b]:
        b = (b + 1) % N
    word = front[a] + count + back[b]
    before = ""
    if first and tool.mark in ("free", "column", "counter"):
        before = MARKS[choice]
        if tool.mark == "free" and choice and word.startswith("q"):
            return None
    if first and tool.mark == "glued":
        before = GLUE.get(GLYPHS.findall(word)[0], "")
        if before and before == state["above"]:
            before = "y" if before == "d" else "d"
    if first and row == 0 and tool.paragraph in ("key", "plain"):
        before = TALL[choice]
    if tool.chain == "check" and front[a][:1] in ("k", "t", "l", "p", "r"):
        seen = state["over"] if first else state["previous"]
        before = CHECK[sum(seen) % len(CHECK)] if seen else ""
    if tool.rest and last and word.endswith("r"):
        word = word[:-1] + "m"
    return before + word, a, b, (before, front[a], count, back[b])


def after(tool: Tool, state: dict, made: tuple, first: bool, choice) -> None:
    word, a, b, pieces = made
    if tool.chain == "stop":
        state["front"], state["back"] = b, a
    state["previous"] = (a, b)
    if first:
        state["over"] = (a, b)
        state["above"] = choice if tool.mark == "free" else pieces[0]


def write(tool: Tool, units: list[tuple[int, int]], rng: random.Random, column: list[int] | None = None, sizes: list[list[int]] | None = None, key: int | None = None) -> tuple[list, int, list]:
    """
    The units written with the tool into paragraphs of lines. Returns the paragraphs, the number of units used
    and, for every line, what is needed to read it back (the state before the line, the choice, the units).
    """
    state = {"key": 0, "front": 0, "back": 0, "above": None, "over": None, "previous": None, "counter": 0}
    out, log, at, lines, total, signs = [], [], 0, 0, 0, 0
    while (total < OUTPUT if sizes is None else len(out) < len(sizes)) and at + 14 < len(units):
        block = []
        plan = sizes[len(out)] if sizes else [rng.randint(7, 12) for _ in range(rng.randint(3, 8))]
        for row, size in enumerate(plan):
            if lines % SHEET_LINES == 0:
                state["key"] = rng.randrange(N) if key is None else key
            body = size - (2 if tool.nulls else 1 if tool.count else 0)
            options = choices(tool, state, row)
            choice = options[0]
            if tool.mark == "free":
                choice = rng.choice([c for c in options if c != state["above"]])
            if tool.mark == "column":
                choice, signs = column[signs % len(column)], signs + 1
            if tool.paragraph and row == 0:
                choice = rng.choice(options) if tool.paragraph == "key" else int(rng.random() < 1 / 3)
            before = dict(state)
            begin(tool, state, row, choice)
            if one(tool, state, units[at], True, body == 1, row, choice) is None:
                choice = 0
                begin(tool, state, row, choice)
            words, steps = [], []
            for k in range(body):
                made = one(tool, state, units[at + k], k == 0, k == body - 1, row, choice)
                steps.append((dict(state), units[at + k], made))
                after(tool, state, made, k == 0, choice)
                words.append(made[0])
            if tool.nulls:
                opening = rng.choice([w for w in STARTS if w != state["above"]])
                state["above"] = opening
                words = [opening, *words, rng.choice(ENDS)]
            if tool.count:
                words.append("d" + COUNTS[body % len(COUNTS)])
            state["counter"] += 1
            log.append((before, row, choice, steps, words))
            at, lines, total = at + body, lines + 1, total + len(words)
            block.append(words)
        out.append(block)
    return out, at, log


def readings(tool: Tool, log: list) -> tuple[int, int]:
    """
    Read back by trial: for every written word all the syllables (and, for the first word of a line, all the
    marks) are tried with the tool in the state the reader would have; returns the number of words read in one
    way only and the number of words tried. The reader knows the setting of the sheet.
    """
    single, tried = 0, 0
    for before, row, choice, steps, _ in log:
        for k, (state, unit, made) in enumerate(steps):
            ways = 0
            for option in choices(tool, before, row) if k == 0 else [choice]:
                trial = dict(before) if k == 0 else state
                if k == 0:
                    begin(tool, trial, row, option)
                for head in range(N):
                    for place in range(3 * N):
                        found = one(tool, trial, (head, place), k == 0, k == len(steps) - 1, row, option)
                        ways += found is not None and found[0] == made[0]
            single += ways == 1
            tried += 1
    return single, tried


def tables(name: str) -> tuple[list[tuple[str, str]], dict, dict]:
    parts = [onset(part) for word in read_text(name) if word for part in syllabify(word, VOWELS)][: OUTPUT + 3000]
    return parts, ranking([head for head, _ in parts]), ranking([rest for _, rest in parts])


def numbered(parts: list[tuple[str, str]], heads: dict, rests: dict) -> list[tuple[int, int]]:
    return [(heads[head] % N, rests[rest] % (3 * N)) for head, rest in parts]


CELLS = [(i, j) for i in range(len(MARKS)) for j in range(len(MARKS)) if i != j]


def second(name: str) -> tuple[list[str], list[str]]:
    words = read_text(name)
    letters = [c for word in words[len(words) // 2 :] for c in word][:6000]
    return letters, [letter for letter, _ in Counter(letters).most_common(len(CELLS))]


def signs(name: str) -> list[int]:
    """
    The second message of the column: the letters of the second half of the text, each as two of the five marks
    that are never the same (twenty pairs for the twenty commonest letters).
    """
    letters, common = second(name)
    place = {letter: CELLS[k] for k, letter in enumerate(common)}
    return [digit for letter in letters if letter in place for digit in place[letter]]


def as_leaves(paragraphs: list) -> list[Leaf]:
    out, lines = [], SHEET_LINES
    for block in paragraphs:
        if lines >= SHEET_LINES:
            out.append(Leaf(f"s{len(out)}", "x", "x", f"s{len(out)}", []))
            lines = 0
        out[-1].paragraphs.append([[tuple(GLYPHS.findall(w)) for w in line] for line in block])
        lines += len(block)
    return out


def edges(pages: list[Leaf], hand: str, rng: random.Random) -> dict[str, float]:
    """
    The measures of the edges and of the chain, the same for the manuscript and for a written text.
    """
    text = tokens(pages, hand)
    values = [t.parts for t in text]
    found = links(text)
    lines = grouped(text, lambda t: t.line)
    lasts = grouped(text, lambda t: t.page, lambda t: t.at == t.size - 1)
    out = {
        "line -> back piece": excess(values, grouped(text, lambda t: t.paragraph), by_unit(text, 3, lambda t: t.line), rng, 5),
        **marks(text, found, rng),
        "seam inside": excess(values, lines, by_pairs(found["neighbours"], 5, 4), rng, 5),
        "seam across": paired(text, found["across the break"], 5, 4, rng, shuffles=5),
        "back -> front inside": excess(values, lines, by_pairs(found["neighbours"], 3, 1), rng, 5),
        "front piece n+2": excess(values, grouped(text, lambda t: t.line, inside), by_pairs(found["apart 2"], 1, 1), rng, 5),
        "last glyph ~ words in line": excess(values, lasts, by_unit(text, 5, lambda t: t.size if t.at == t.size - 1 else None), rng, 5),
    }
    middle = [t for t in text if inside(t)]
    first = [t for t in text if t.at == 0 and t.row > 0 and t.size > 2]
    last = [t for t in text if t.at == t.size - 1 and t.size > 2]
    out["m at the end"] = sum(t.parts[5] == "m" for t in last) / len(last)
    out["m inside"] = sum(t.parts[5] == "m" for t in middle) / len(middle)
    out["no e at the end"] = sum(t.parts[2] == "-" for t in last if t.parts[2]) / max(1, sum(t.parts[2] is not None for t in last))
    out["no e inside"] = sum(t.parts[2] == "-" for t in middle if t.parts[2]) / max(1, sum(t.parts[2] is not None for t in middle))
    for name, edge, k in (("first glyph of the line apart", first, 4), ("last glyph of the line apart", last, 5)):
        a, b = Counter(t.parts[k] for t in edge), Counter(t.parts[k] for t in middle)
        out[name] = sum(n / len(edge) * math.log2((n / len(edge)) / ((b[v] + 0.5) / (len(middle) + 0.5 * len(a)))) for v, n in a.items())
    blocks = column(pages, hand)
    pairs = steps(blocks, 1, 99)
    mixed = []
    for _ in range(40):
        dealt = steps([block[:1] + rng.sample(block[1:], len(block) - 1) for block in blocks], 1, 99)
        mixed.append(sum(a == b for a, b in dealt) / len(dealt))
    coin = [lean([(a, b) if rng.random() < 0.5 else (b, a) for a, b in pairs]) for _ in range(200)]
    follow = defaultdict(Counter)
    for a, b in pairs:
        follow[a][b] += 1
    out["same under same"] = sum(a == b for a, b in pairs) / len(pairs)
    out["same under same, shuffled"] = statistics.mean(mixed)
    out["lean over coin (sd)"] = (lean(pairs) - statistics.mean(coin)) / statistics.pstdev(coin)
    out["best ring"] = sum(max(row.values()) for row in follow.values()) / len(pairs)
    return out


def marks(text: list[Token], found: dict, rng: random.Random) -> dict[str, float]:
    """
    Does the first glyph of the line set the back pieces of the line, and the first glyph of the paragraph the
    front pieces of its later lines? Counted inside every page (sheet), the marks dealt again among the lines
    (paragraphs) of the page, every line kept whole.
    """
    return {
        "mark -> back piece": paired(text, found["first to inside"], 4, 3, rng, shuffles=SHUFFLES, within=True, whole=True),
        "paragraph glyph -> front piece": paired(text, found["paragraph to later lines"], 4, 1, rng, lambda t: t.sheet, SHUFFLES, True, True),
    }


def remark() -> None:
    """
    The two measures of marks() for every machine and text again, without the sieve of facts: the texts are
    written again with the same seed as in run().
    """
    store = STORE / "marks.jsonl"
    store.write_text("")
    for name in texts():
        parts, heads, rests = tables(name)
        units = numbered(parts, heads, rests)
        for tool in TOOLS:
            rng = random.Random(name + tool.code)
            paragraphs, _, _ = write(tool, units, rng, signs(name) if tool.mark == "column" else None)
            text = tokens(as_leaves(paragraphs), "x")
            row = {"text": name, "tool": tool.code, **marks(text, links(text), random.Random(4))}
            with store.open("a") as out:
                out.write(json.dumps(row) + "\n")
            print(f"  {tool.code:<4}{name[:40]:<42}" + "  ".join(f"{k} {v:.3f}" for k, v in row.items() if k not in ("text", "tool")), flush=True)


def run(job: tuple[str, str]) -> dict:
    name, code = job
    tool = next(t for t in TOOLS if t.code == code)
    rng = random.Random(name + code)
    parts, heads, rests = tables(name)
    paragraphs, used, _ = write(tool, numbered(parts, heads, rests), rng, signs(name) if tool.mark == "column" else None)
    written = [w for block in paragraphs for line in block for w in line]
    letters = sum(len(head) + len(rest) for head, rest in parts[:used]) + (sum(len(block) for block in paragraphs) // 2 if tool.mark == "column" else 0)
    glyphs = [[[tuple(GLYPHS.findall(w)) for w in line] for line in block] for block in paragraphs]
    context = Context(glyphs)
    failed, values = [], {}
    for fact in FACTS:
        try:
            value = fact.measure(context)
        except ZeroDivisionError:
            value = math.nan
        values[fact.name] = value
        if not fact.low <= value <= fact.high:
            failed.append(fact.name)
    known = {"".join(w) for p in voynich_paragraphs("B") for line in p for w in line}
    seam, spot, head = traces(glyphs)
    return {
        "text": name,
        "tool": code,
        "words": len(written),
        "passed": len(FACTS) - len(failed),
        "failed": failed,
        "word gain": values[GAIN],
        "core gain": gain(cores(glyphs)),
        "found in B": sum(w in known for w in written) / len(written),
        "length": sum(len(g) for block in glyphs for line in block for g in line) / letters,
        "ending -> core": seam,
        "place -> ending": spot,
        "four cores": head,
        "different words": variety(written)[1][1],
        "edges": edges(as_leaves(paragraphs), "x", rng),
    }


def texts() -> list[str]:
    """
    One text of every language group written in Latin letters (the first file of the group above 400 kB), every
    third group and of those the first nine, to keep the whole run inside the time allowed.
    """
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        if path.stat().st_size > 400_000:
            groups.setdefault(path.stem.split("_")[0], path.stem)
    latin = []
    for name in sorted(groups.values()):
        letters = [c for c in Path(f"period/{name}.txt").read_text()[:20000].lower() if c.isalpha()]
        if sum(c in "abcdefghijklmnopqrstuvwxyz" for c in letters) > 0.9 * len(letters):
            latin.append(name)
    return latin[::3][:9]


def machines(codes: list[str]) -> None:
    store = STORE / "runs.jsonl"
    done = {(row["text"], row["tool"]) for row in map(json.loads, store.read_text().splitlines())} if store.exists() else set()
    jobs = [(name, tool.code) for name in texts() for tool in TOOLS if (not codes or tool.code in codes) and (name, tool.code) not in done]
    print(f"  {len(jobs)} runs to do, {len(done)} done", flush=True)
    with Pool(2) as pool, store.open("a") as out:
        for row in pool.imap_unordered(run, jobs):
            out.write(json.dumps(row) + "\n")
            out.flush()
            print(f"  {row['tool']:<4}{row['text'][:40]:<42}facts {row['passed']:2}  word gain {row['word gain']:.3f}", flush=True)


def summary() -> None:
    rows = [json.loads(line) for line in (STORE / "runs.jsonl").read_text().splitlines()]
    again = {(row["text"], row["tool"]): row for row in map(json.loads, (STORE / "marks.jsonl").read_text().splitlines())}
    for row in rows:
        row["edges"].update({k: v for k, v in again[row["text"], row["tool"]].items() if k not in ("text", "tool")})
    rng = random.Random(3)
    pages = leaves()
    print("\n  8. the measures of the edges on the manuscript, on the manuscript shuffled over the hand, and on every machine (medians)")
    ours = {f"hand {hand}": edges(pages, hand, rng) for hand in HANDS}
    for hand in HANDS:
        mixed = [Leaf(p.name, p.hand, p.section, p.sheet, [[list(line) for line in block] for block in p.paragraphs]) for p in pages if p.hand == hand]
        words = [w for p in mixed for block in p.paragraphs for line in block for w in line]
        rng.shuffle(words)
        for p in mixed:
            p.paragraphs = [[[words.pop() for _ in line] for line in block] for block in p.paragraphs]
        ours[f"hand {hand} shuffled"] = edges(mixed, hand, rng)
    names = list(ours["hand 1"])
    print(f"     {'':<32}" + "".join(f"{k[:16]:>17}" for k in ours) + "".join(f"{t.code:>8}" for t in TOOLS))
    for name in names:
        cells = "".join(f"{ours[k][name]:17.3f}" for k in ours)
        for tool in TOOLS:
            mine = [row["edges"][name] for row in rows if row["tool"] == tool.code]
            cells += f"{statistics.median(mine):8.3f}" if mine else f"{'':>8}"
        print(f"     {name:<32}{cells}")
    print("\n  9. the machines measured as the family of ciphers (medians over the texts)")
    for tool in TOOLS:
        mine = [row for row in rows if row["tool"] == tool.code]
        if not mine:
            continue
        often = Counter(f for row in mine for f in row["failed"])
        middle = lambda key: statistics.median(row[key] for row in mine)
        print(f"\n  {tool.code} {tool.name}: {len(mine)} texts")
        print(f"     facts passed of {len(FACTS)}: median {middle('passed')}, best {max(row['passed'] for row in mine)}")
        print(f"     word gain: median {middle('word gain'):.3f}, lowest {min(row['word gain'] for row in mine):.3f}, at most 0.025 in {sum(row['word gain'] <= 0.025 for row in mine)}")
        print(f"     core gain: median {middle('core gain'):.3f}, lowest {min(row['core gain'] for row in mine):.3f}")
        print(f"     ending -> next core: median {middle('ending -> core'):.3f}; place in line -> ending: median {middle('place -> ending'):.3f}")
        print(f"     four commonest cores: median {middle('four cores'):.0%}; written words found in Voynich B: median {middle('found in B'):.0%}")
        print(f"     glyphs per letter of the input: median {middle('length'):.2f}; different words in 20 000: median {middle('different words')}")
        print(f"     fails in more than half: {', '.join(f'{f} ({n})' for f, n in often.most_common() if n > len(mine) / 2)}")
    (STORE / "summary.json").write_text(json.dumps({"manuscript": ours, "tools": {tool.code: {key: statistics.median(row[key] for row in rows if row["tool"] == tool.code) for key in ("passed", "word gain", "core gain", "ending -> core", "place -> ending", "four cores", "found in B", "length", "different words")} | {"edges": {name: statistics.median(row["edges"][name] for row in rows if row["tool"] == tool.code) for name in names}} for tool in TOOLS if any(row["tool"] == tool.code for row in rows)}}, indent=1))


def sample(tool: Tool, message: str, key: int, sizes: list[list[int]], source: tuple) -> tuple[list, list]:
    parts, heads, rests = source
    spoken = [onset(part) for word in message.split() for part in syllabify(word, VOWELS)]
    spoken += [("", "a")] * 16
    paragraphs, used, log = write(tool, numbered(spoken, heads, rests), random.Random(5), [d for letter in (4, 9, 1, 13) for d in CELLS[letter]], sizes, key)
    return paragraphs, log


def examples() -> None:
    source = tables(SOURCE)
    parts, heads, rests = source
    print("\n  10. AQUA and a sentence by every machine (syllable tables from " + SOURCE + ")")
    front, back = rings()
    print("     front ring: " + " ".join(f or "-" for f in front))
    print("     back ring:  " + " ".join(b or "-" for b in back))
    print("     bare cores: " + " ".join(c or "-" for c in CORES))
    made = {}
    for tool in TOOLS:
        extra = 2 if tool.nulls else 1 if tool.count else 0
        short, _ = sample(tool, "aqua", 5, [[2 + extra]], source)
        turned, _ = sample(tool, "aqua", 12, [[2 + extra]], source)
        long, log = sample(tool, PHRASE, 5, [[4 + extra, 3 + extra]], source)
        units = numbered(parts, heads, rests)
        _, _, trial = write(tool, units, random.Random(7), signs(SOURCE), [[rng_size for rng_size in (9, 10, 8, 11, 9)] for _ in range(8)])
        single, tried = readings(tool, trial)
        made[tool.code] = {"aqua": short[0][0], "aqua turned": turned[0][0], "phrase": long[0], "steps": [[(unit, word[0], word[3]) for _, unit, word in steps] for _, _, _, steps, _ in log], "single": single, "tried": tried}
        print(f"\n     {tool.code} {tool.name}")
        print(f"        aqua: {' '.join(short[0][0])}      on another sheet: {' '.join(turned[0][0])}")
        for line, (_, row, choice, steps, words) in zip(long[0], log):
            print(f"        {' '.join(line)}")
            for _, unit, (word, a, b, pieces) in steps:
                syllable = next(h for h, n in heads.items() if n == unit[0]) + next(r for r, n in rests.items() if n == unit[1])
                print(f"           {syllable:<5} front {a:2} back {b:2}   " + " + ".join(x or "-" for x in pieces) + f" = {word}")
        print(f"        read back by trial: {single} of {tried} words in one way only ({single / tried:.0%})")
    (STORE / "examples.json").write_text(json.dumps(made, ensure_ascii=False, indent=1))


DRAWN = {
    "O1": ("okraje_01_znacka_radku", "O1: kotouč, který se na začátku řádku nastaví značkou", "Značka řádku je klíč: písař pootočí kotouč zadních kusů na jednu z pěti značek a značku napíše před první slovo řádku.", ["Podložka (pevná): na okraji začátky slabik, pod nimi tři kruhy zbytků slabik (bez e, jedno e, dvě e) a kruh předních kusů.", "Zelený kotouč zadních kusů se otáčí. Na začátku archu se nastaví (tady o 5 políček).", "Uprostřed je pět značek řádku: ∅, y, d, s, o. Značka, kterou písař otočí k ukazateli, pootočí zelený kotouč o další 0, 3, 6, 9 nebo 12 políček."], "Dva kotouče z pergamenu na dřevěném kolíčku a podložka. Jedna pohyblivá část."),
    "O2": ("okraje_02_retez_s_dorazem", "O2: řetěz s dorazem", "Každé slovo nastaví pomůcku pro slovo další. Na konci řádku se oba kruhy vrátí do klidu a písař to zapíše tahem m.", ["Podložka (pevná): začátky slabik a tři kruhy zbytků.", "Modrý kruh předních kusů a zelený kotouč zadních kusů se otáčejí oba.", "Doraz: po napsaném slově otoč modrý kruh o tolik políček, kolikátý je právě napsaný zadní kus, a zelený kotouč o tolik, kolikátý je právě napsaný přední kus (pořadí je na kruzích připsané drobně).", "Na začátku řádku se oba kruhy vrátí do klidu. Skončí-li poslední slovo řádku na r, napíše se místo něj m."], "Tři kruhy z pergamenu na jedné ose. Dvě pohyblivé části."),
    "O3": ("okraje_03_pasek_po_radcich", "O3: pásek posouvaný po řádcích", "Pásek zadních kusů se s každým novým řádkem odstavce posune o jedno políčko. Nic se k tomu nepíše, čtenář řádky počítá.", ["Pevné pásky: začátky slabik s předními kusy pod sebou a tři pásky zbytků slabik.", "Posuvný pásek zadních kusů. Na začátku archu se nastaví (tady o 5 políček).", "S každým dalším řádkem odstavce se posune o políčko dál; nový odstavec začíná znovu od nastavení archu."], "Dva proužky pergamenu nebo dvě dřevěná pravítka, jedno se posouvá. Jedna pohyblivá část."),
    "O4": ("okraje_04_klic_odstavce", "O4: klíč odstavce vysokým znakem", "Vysoký znak na začátku odstavce říká, který řádek tabulky předních kusů platí pro celý odstavec.", ["Tabulka na listu: čtyři řádky (p, t, k, f), v každém jsou přední kusy posunuté o čtyři políčka.", "Písař si pro odstavec vybere řádek a jeho znak napíše před první slovo odstavce.", "Zadní kusy jsou na posuvném pásku, který se nastaví jednou za arch (tady o 5 políček)."], "Tabulka na jednom listu a jeden posuvný proužek. Jedna pohyblivá část."),
    "O5": ("okraje_05_dva_pruchody", "O5: dva průchody, sloupec začátků je druhá zpráva", "Nejdřív se napíšou slova. Pak druhý průchod připíše před první slovo každého řádku značku; dvě značky pod sebou jsou písmeno druhé zprávy.", ["Kotouč jako u ostatních: podložka se začátky a zbytky slabik a s předními kusy, zelený kotouč zadních kusů nastavený jednou za arch.", "Lísteček s tabulkou 5 × 5: první značka je řádek, druhá sloupec. Úhlopříčka je prázdná, proto pod sebou v jednom písmenu nikdy nestojí táž značka."], "Kotouč a lísteček s tabulkou. Jedna pohyblivá část."),
    "O6": ("okraje_06_vypln_na_okrajich", "O6: zpráva jen uvnitř řádku, na okrajích výplň", "První a poslední slovo řádku nic nenese. Písař je bere ze dvou krátkých seznamů, aby řádek začal u okraje a skončil u kresby.", ["Kotouč jako u ostatních, zelený kotouč zadních kusů nastavený jednou za arch.", "Dva seznamy výplní po osmi slovech, jeden pro začátek řádku a jeden pro konec. Na začátku se nebere totéž slovo jako o řádek výš."], "Kotouč a dva seznamy připsané na okraj podložky. Jedna pohyblivá část."),
    "O7": ("okraje_07_sev_kontrolni_znak", "O7: šev jako kontrolní znak", "Začátek slova nenese zprávu. Je to značka spočítaná z předchozího slova, podle které čtenář pozná, že žádné slovo nevypadlo.", ["Kotouč jako u ostatních, ale na kruhu předních kusů jsou holá jádra bez začátků.", "Každé políčko obou kruhů má jednu ze tří barevných teček. Tabulka 3 × 3 říká, jaký znak (∅, o, qo) patří k tečce předního a tečce zadního kusu minulého slova.", "Znak se píše jen před jádra na k, t, l, p, r. První slovo řádku bere tečky z prvního slova řádku nad sebou."], "Kotouč s barevnými tečkami a lísteček s tabulkou 3 × 3. Jedna pohyblivá část."),
    "O8": ("okraje_08_pocitadlo_radku", "O8: začátek řádku jako počítadlo řádků", "Písař s každým řádkem přendá kolíček o dírku dál. Značka u dírky se napíše před první slovo a zelený kotouč se pootočí o tři políčka.", ["Kotouč jako u ostatních, zelený kotouč zadních kusů nastavený jednou za arch.", "Destička s pěti dírkami a kolíčkem; u dírek jsou značky ∅, y, d, s, o v pevném pořadí. Po páté dírce se jde znovu od první."], "Kotouč a destička s pěti dírkami a kolíčkem (nebo provázek s pěti uzly). Dvě pohyblivé části."),
    "O9": ("okraje_09_kontrolni_slovo", "O9: kontrolní slovo na konci řádku", "Poslední slovo řádku nenese zprávu. Říká, kolik slov řádek má, aby čtenář poznal vynechané slovo.", ["Kotouč jako u ostatních, zelený kotouč zadních kusů nastavený jednou za arch.", "Pět kamínků v řadě s koncovkami am, aiin, al, ar, y. Za každé napsané slovo písař postoupí o kamínek; na konci řádku napíše d a koncovku, u které stojí."], "Kotouč a pět kamínků (stačí prsty jedné ruky). Jedna pohyblivá část."),
    "O10": ("okraje_10_retez_a_zvyky", "O10: řetěz s dorazem a zvyky okrajů", "Klíč je jen v řetězu a v nastavení archu. Písmeno před řádkem, vysoký znak odstavce a m na konci řádku jsou zvyk písaře a nic nenesou.", ["Kruhy a doraz jako u O2: modrý kruh i zelený kotouč se po každém slově otočí podle právě napsaného slova a na začátku řádku se vrátí do klidu.", "Písmeno před prvním slovem řádku se bere podle slova, ke kterému se lepí (tabulka níž), a nesmí být stejné jako o řádek výš. Před slovem na q se nepíše.", "První slovo odstavce dostane p nebo t. Poslední slovo řádku na r se zakončí m."], "Tři kruhy z pergamenu na jedné ose. Dvě pohyblivé části."),
}


def wrapped(items: list[str], x: float, y: float, value: str, width: int = 70, size: int = 13, weight: str = "normal", fill: str = "#1d2733") -> float:
    for row in textwrap.wrap(value, width):
        items.append(text(x, y, row, size, "start", weight, fill))
        y += size + 6
    return y + 4


def names(source: tuple) -> tuple[list[str], list[str]]:
    _, heads, rests = source
    return [h for h, _ in sorted(heads.items(), key=lambda item: item[1])][:N], [r for r, _ in sorted(rests.items(), key=lambda item: item[1])][: 3 * N]


def body_wheel(items: list[str], cx: float, cy: float, tool: Tool, state: dict, unit: tuple | None, made: tuple | None, source: tuple) -> float:
    """
    The tool as a wheel: the base with the onsets and the three rings of rests, the ring of front pieces and the
    disc of back pieces, each turned as the state says; the places read for the unit are marked.
    """
    front, back = (CORES, rings()[1]) if tool.bare else rings()
    onsets, rests = names(source)
    head, place = unit if unit else (None, None)
    drawn = [
        {"labels": [h or "∅" for h in onsets], "inner": 186, "outer": 208, "picked": head, "size": 11},
        *[{"labels": rests[n * N : n * N + N], "inner": 166 - 20 * n, "outer": 186 - 20 * n, "fill": ("#ffffff", PALE, "#dfe4ea")[n], "picked": place % N if unit and place // N == n else None, "size": 9} for n in range(3)],
        {"labels": [f or "∅" for f in front], "inner": 96, "outer": 126, "fill": BLUE, "offset": state["front"] % N, "picked": made[1] if made else None, "size": 11},
        {"labels": [b or "∅" for b in back], "inner": 56, "outer": 96, "fill": GREEN, "offset": (state["key"] + state["back"]) % N, "picked": made[2] if made else None, "size": 10},
    ]
    if tool.sets == "mark":
        marks = ["·"] * N
        for j, mark in enumerate(MARKS):
            marks[(3 * j) % N] = mark or "∅"
        drawn.append({"labels": marks, "inner": 34, "outer": 56, "fill": "#fff6e0", "offset": state["back"] % N, "size": 11})
    bottom = wheel(items, cx, cy, drawn)
    for n, tag in enumerate(("0", "e", "ee")):
        x, y = polar(cx, cy, 176 - 20 * n, 360 / N / 2)
        items.append(f'<rect x="{x - 9:.1f}" y="{y - 7:.1f}" width="18" height="13" rx="3" fill="#ffffff" stroke="{RUST}" stroke-width="1"/>')
        items.append(text(x, y + 3, tag, 9, weight="bold", fill=RUST, mono=True))
    return bottom


def strips(items: list[str], x: float, y: float, rows: list[tuple[str, list[str], int, str, int | None, bool]], cell: float = 50) -> float:
    """
    Strips under each other, one row each: name, labels, shift (the label with that index stands in the first
    cell), fill, the picked cell, and whether the strip slides (drawn pulled out, with an arrow).
    """
    for name, labels, shift, fill, picked, slides in rows:
        for i in range(len(labels)):
            label = labels[(i + shift) % len(labels)]
            chosen = picked is not None and picked == i
            items.append(f'<rect x="{x + i * cell:.1f}" y="{y:.1f}" width="{cell:.1f}" height="26" fill="{"#ffd98a" if chosen else fill}" stroke="#1d2733" stroke-width="{1.8 if chosen else 0.8}"/>')
            items.append(text(x + i * cell + cell / 2, y + 18, label, 12, weight="bold" if chosen else "normal", mono=True))
        items.append(text(x - 8, y + 17, name, 11, "end", fill=SOFT))
        if slides:
            items.append(arrow(x + len(labels) * cell - 6, y + 40, x + len(labels) * cell - 6 - 28 - 8 * min(shift, 8), y + 40))
            items.append(text(x + len(labels) * cell - 46 - 8 * min(shift, 8), y + 44, f"pásek posunutý o {shift} políček doleva", 11, "end", fill=RUST))
            y += 22
        y += 26
    return y + 8


def device(items: list[str], top: float, tool: Tool, state: dict, unit: tuple | None, made: tuple | None, source: tuple, choice=None) -> float:
    if tool.code not in ("O3", "O4"):
        bottom = body_wheel(items, 230, top + 240, tool, state, unit, made, source)
        if tool.chain == "stop" and made:
            items.append(turning(230, 240 + top, 44, 290, 350))
            items.append(turning(230, 240 + top, 26, 290, 350))
            items.append(text(230, 240 + top + 24, "oba se otočí", 9, fill=RUST))
        if tool.sets == "mark" and unit and state["back"]:
            items.append(turning(230, 240 + top, 22, 300, 350))
        return bottom
    front, back = rings()
    onsets, rests = names(source)
    head, place = unit if unit else (None, None)
    y = top + 30
    if tool.code == "O4":
        cells = [[front[(c + 4 * g) % N] or "∅" for c in range(N)] for g in range(len(TALL))]
        y = table(items, 70, y + 20, [h or "∅" for h in onsets], TALL, cells, pick=(choice, head) if unit else None, cell=(50, 26), head=60, corner="odstavec") + 26
    else:
        y = strips(items, 130, y, [("začátek slabiky", [h or "∅" for h in onsets], 0, "#ffffff", head, False), ("přední kus", [f or "∅" for f in front], 0, BLUE, head, False)]) + 4
    rows = [(("zbytek, bez e", "zbytek, jedno e", "zbytek, dvě e")[n], rests[n * N : n * N + N], 0, ("#ffffff", PALE, "#dfe4ea")[n], place % N if unit and place // N == n else None, False) for n in range(3)]
    rows.append(("zadní kus", [b or "∅" for b in back], (state["key"] + state["back"]) % N, GREEN, place % N if unit else None, True))
    return strips(items, 130, y, rows)


def told(tool: Tool, k: int, last: bool, row: int, unit: tuple, made: tuple, choice, source: tuple, state: dict) -> list[str]:
    onsets, rests = names(source)
    word, a, b, (before, front, count, back) = made
    wheel_like = tool.code not in ("O3", "O4")
    where = ("na vnějším kruhu", "ve třech kruzích zbytků", "na modrém kruhu předních kusů", "na zeleném kotouči") if wheel_like else ("na horním pásku" if tool.code == "O3" else "v záhlaví tabulky", "na třech páscích zbytků", "pod ním na modrém pásku" if tool.code == "O3" else f"v řádku {TALL[choice] if row == 0 and choice is not None else 'odstavce'}", "pod ním na zeleném pásku")
    out = [
        f"Začátek slabiky „{onsets[unit[0]] or '∅'}“ najdi {where[0]}. {'Od něj dovnitř' if wheel_like else 'Čti'} {where[2]}: přední kus {front or '∅'}.",
        f"Zbytek „{rests[unit[1]]}“ najdi {where[1]}. Leží v kruhu {('bez e', 'jedno e', 'dvě e')[unit[1] // N]}." if wheel_like else f"Zbytek „{rests[unit[1]]}“ najdi {where[1]} ({('bez e', 'jedno e', 'dvě e')[unit[1] // N]}).",
        f"{'Od něj dovnitř' if wheel_like else 'Čti'} {where[3]}: zadní kus {back or '∅'}.",
    ]
    if tool.sets == "mark" and k == 0:
        out.insert(0, f"Před tím: Nový řádek: {'kolíček stojí u dírky se značkou' if tool.mark == 'counter' else 'písař volí značku'} {MARKS[choice] or '∅'}; zelený kotouč se pootočí o {3 * choice} políček.")
        out.append(f"Před první slovo řádku napiš značku: {before or 'žádnou (∅)'}.")
    if tool.sets == "row":
        out.insert(0, f"Před tím: Řádek číslo {row + 1} v odstavci: zelený pásek je posunutý o {state['key']} (arch) + {row} (řádek).")
    if tool.paragraph == "key" and k == 0 and row == 0:
        out.insert(0, f"Před tím: Nový odstavec: písař volí řádek tabulky {TALL[choice]}.")
        out.append(f"Před první slovo odstavce napiš znak řádku tabulky: {before}.")
    if tool.mark == "column" and k == 0:
        out.append(f"Druhý průchod: před první slovo řádku připiš značku ze sloupce: {before or 'žádnou (∅)'}.")
    if tool.chain == "check":
        out.append(f"Kontrolní znak z minulého slova: {before or '∅'}." if tool.bare and front[:1] in ("k", "t", "l", "p", "r") else "Před tohle jádro se kontrolní znak nepíše.")
    if tool.mark == "glued" and k == 0:
        out.append(f"První slovo {'odstavce: vysoký znak' if row == 0 else 'řádku: písmeno podle slova'} {before or '∅'}.")
    if tool.chain == "stop":
        if k == 0:
            out.insert(0, "Před tím: Začátek řádku: oba kruhy stojí v klidu.")
        if last:
            out.append("Konec řádku: oba kruhy se vrátí do klidu" + (", r se zapíše jako m." if word.endswith("m") else "."))
        else:
            out.append(f"Doraz: otoč modrý kruh o {b} (pořadí kusu {back or '∅'}), zelený kotouč o {a} (pořadí kusu {front or '∅'}).")
    count = 0
    for n, row_text in enumerate(out):
        if not row_text.startswith("Před tím"):
            out[n] = "①②③④⑤⑥"[count] + " " + row_text
            count += 1
    return out


def extra(items: list[str], x: float, y: float, tool: Tool, pick=None) -> float:
    if tool.mark == "column":
        _, common = second(SOURCE)
        cells = [[common[CELLS.index((i, j))].upper() if i != j else "" for j in range(len(MARKS))] for i in range(len(MARKS))]
        return table(items, x + 30, y + 30, [m or "∅" for m in MARKS], [m or "∅" for m in MARKS], cells, pick=pick, cell=(44, 26), head=60, corner="1. \\ 2.")
    if tool.nulls:
        return table(items, x + 30, y + 30, [str(i + 1) for i in range(len(STARTS))], ["začátek", "konec"], [STARTS, ENDS], pick=pick, cell=(50, 26), head=64)
    if tool.chain == "check":
        cells = [[CHECK[(i + j) % 3] or "∅" for j in range(3)] for i in range(3)]
        return table(items, x + 30, y + 30, ["zadní ●", "zadní ○", "zadní ◐"], ["přední ●", "přední ○", "přední ◐"], cells, pick=pick, cell=(76, 26), head=86, corner="tečky")
    if tool.mark == "counter":
        return table(items, x + 30, y + 30, [f"{i + 1}. dírka" for i in range(len(MARKS))], ["značka"], [[m or "∅" for m in MARKS]], pick=pick, cell=(66, 26), head=70)
    if tool.count:
        return table(items, x + 30, y + 30, [f"{(i - 1) % 5 + 1 if i else 5}. slovo" for i in range(len(COUNTS))], ["kamínek"], [COUNTS], pick=pick, cell=(70, 26), head=70)
    if tool.mark == "glued":
        return table(items, x + 30, y + 30, list(GLUE), ["písmeno"], [list(GLUE.values())], pick=pick, cell=(52, 26), head=70, corner="slovo na")
    return y


def cells_row(items: list[str], x: float, y: float, label: str, values: list[str], fill: str, width: float, bold: bool = True) -> float:
    items.append(text(x - 8, y + 19, label, 11, "end", fill=SOFT))
    for i, value in enumerate(values):
        items.append(f'<rect x="{x + i * width:.1f}" y="{y:.1f}" width="{width:.1f}" height="28" fill="{fill}" stroke="{SOFT}" stroke-width="0.8"/>')
        items.append(text(x + i * width + width / 2, y + 19, value, 13 if len(value) * 8.4 < width - 6 else 11, weight="bold" if bold else "normal", mono=bold))
    return y + 28


def figure(tool: Tool, source: tuple) -> str:
    name, title, lead, parts, built = DRAWN[tool.code]
    onsets, rests = names(source)
    more = 2 if tool.nulls else 1 if tool.count else 0
    short, log = sample(tool, "aqua", 5, [[2 + more]], source)
    turned, _ = sample(tool, "aqua", 12, [[2 + more]], source)
    long, trace = sample(tool, PHRASE, 5, [[4 + more, 3 + more]], source)
    wide = tool.code in ("O3", "O4")
    items = [text(500, 30, title, 20, weight="bold")]
    y = wrapped(items, 40, 56, lead, 125, 13, fill=SOFT)
    items.append(text(20, y + 14, "1. Pomůcka v klidu", 16, "start", "bold"))
    top = y + 24
    rest = {"key": 5, "front": 0, "back": 0}
    bottom = device(items, top, tool, rest, None, None, source)
    ty, tx, width = (bottom + 14, 40, 125) if wide else (top + 50, 480, 68)
    for part in parts:
        ty = wrapped(items, tx, ty, "• " + part, width)
    ty = wrapped(items, tx, ty + 4, "Z čeho: " + built, width - 10, weight="bold", fill=RUST)
    ty = extra(items, tx, ty, tool)
    y = max(bottom, ty) + 26
    items.append(text(20, y, "2. Zápis slova AQUA (slabiky a, qua) krok za krokem", 16, "start", "bold"))
    before, row, choice, steps, words = log[0]
    for k, (state, unit, made) in enumerate(steps):
        top = y + 10
        bottom = device(items, top, tool, state, unit, made, source, choice)
        ty, tx, width = (bottom + 14, 40, 125) if wide else (top + 60, 480, 68)
        syllable = onsets[unit[0]] + rests[unit[1]]
        items.append(text(tx, ty, f"slabika {syllable}", 16, "start", "bold"))
        ty += 26
        for row_text in told(tool, k, k == len(steps) - 1, row, unit, made, choice, source, state):
            ty = wrapped(items, tx, ty, row_text, width)
        items.append(text(tx, ty + 22, "napiš: " + " + ".join(x or "∅" for x in made[3]) + "  =  " + made[0], 17, "start", "bold", mono=True))
        y = max(bottom, ty + 30) + 16
    y += 10
    items.append(text(20, y, "3. Výsledek", 16, "start", "bold"))
    y += 12
    spoken = [onsets[u[0]] + rests[u[1]] for _, u, _ in steps]
    pad = [""] * (1 if tool.nulls else 0)
    tail = [""] * (1 if tool.nulls or tool.count else 0)
    y = cells_row(items, 150, y, "slabika", pad + spoken + tail, "#ffffff", 110, False)
    y = cells_row(items, 150, y, "tenhle arch", short[0][0], "#ffd98a", 110)
    y = cells_row(items, 150, y, "jiný arch", turned[0][0], GREEN, 110) + 26
    items.append(text(20, y, f"Delší ukázka ve dvou řádcích: {PHRASE} (voda života dvakrát denně)", 14, "start", "bold"))
    y += 12
    for n, (line, (_, _, _, moves, _)) in enumerate(zip(long[0], trace)):
        spoken = [onsets[u[0]] + rests[u[1]] for _, u, _ in moves]
        y = cells_row(items, 150, y, f"{n + 1}. řádek, slabiky", pad + spoken + tail, "#ffffff", 110, False)
        y = cells_row(items, 150, y, "zápis", line, "#ffd98a", 110) + 10
    notes = {
        "O1": "Na jiném archu se změní zadní kusy všech slov. V řádku s jinou značkou se změní zadní kusy celého řádku a značka před prvním slovem.",
        "O2": "Každé slovo záleží na slově před ním, takže stejná slabika dá uvnitř řádku pokaždé jiné slovo. První slovo řádku je vždy psané z klidu.",
        "O3": "Stejná slabika dá na každém řádku odstavce jiný zadní kus. Přední kus a počet e se nemění.",
        "O4": "V odstavci s jiným vysokým znakem se změní přední kusy všech slov. Zadní kusy se mění jen s archem.",
        "O5": f"Značky pod sebou ({' nad '.join(MARKS[c] or '∅' for _, _, c, _, _ in trace if c is not None)}) jsou políčko tabulky, tedy písmeno {second(SOURCE)[1][4].upper()} druhé zprávy. Slova řádků se tím nemění.",
        "O6": "První a poslední slovo každého řádku je výplň ze seznamu. Čtenář je přeskočí.",
        "O7": "Čtenář kontrolní znak spočítá z předchozího slova znovu. Nesouhlasí-li, něco vypadlo. Zprávu nese jen jádro, počet e a zadní kus.",
        "O8": "Značky jdou pod sebou v pevném pořadí ∅, y, d, s, o a s každou se zadní kusy řádku posunou o tři políčka.",
        "O9": "Poslední slovo říká počet slov řádku: am pět, aiin jedno, al dvě, ar tři, y čtyři (po pěti se počítá znovu).",
        "O10": "Jako O2. Písmeno před řádkem a vysoký znak odstavce čtenář odloží; m na konci řádku čte jako r.",
    }
    y = wrapped(items, 40, y + 14, notes[tool.code], 130, 13, fill=SOFT)
    return svg(1000, int(y + 10), items)


def figures() -> None:
    out = Path("../images/stroje")
    out.mkdir(parents=True, exist_ok=True)
    source = tables(SOURCE)
    for tool in TOOLS:
        body = figure(tool, source)
        (out / f"{DRAWN[tool.code][0]}.svg").write_text(body, encoding="utf-8")
        print(f"  {DRAWN[tool.code][0]}.svg  {len(body)} bytes")


if __name__ == "__main__":
    main()
