"""
The operations of a cipher that wipe out the link word -> word and what they keep (word_order_operations): the words
of a book (BookWords), a cipher of slots (Cipher, Slot, build, cell, lay_out), the text written with scribal errors
(Written, with_errors, reorder, shuffled_across), the hands of the manuscript (manuscript_hands), the measures
(measure_text, f1_gain, seam_bits, slot_links, page_colour, r_squared) and their report (report_fit, print_summary,
fmt). Taken verbatim from word_order_operations.py in phase 1b of the refactor.
"""

from __future__ import annotations

import math
import random
import lm_gain
import word_link
import numpy as np
import cipher_units as cu
import core_vocabulary as cv
import cipher_units_slots as cus
from box import sources
from collections import Counter
from box.language.bigram_gain import gain
from dataclasses import dataclass

DRAWS = 20
SIZE = 10000
GAPS = (1, 2, 3, 4)
PAGE_SHUFFLES = 3
MIN_PAGE_WORDS = 30
COLOUR_DRAWS = 100
COLOUR_UNITS = 3
MIN_LINE_WORDS = 5
PHI = 0.5
SHIFTS = 17
CONTENT_SHARE = 0.15
CONTENT_TYPES = 100
F1_BLOCK = 20
ERRORS = cv.ERRORS
SEAM_FLOOR = cv.SEAM_FLOOR
START = cv.START
SCOPES = {"a line": "line", "a paragraph": "paragraph", "a page": "page", "null text": "text"}
LINK_MEASURES = ("F1", "g1", "g2", "g3", "g4", "link word", "link inner")
SHAPE_MEASURES = ("colour", "seam", "s-e", "c-e", "types M0", "types M1", "H tokens", "H inside")
MEASURES = LINK_MEASURES + SHAPE_MEASURES
Units = tuple[str, ...]


def manuscript_hands(setting: sources.Sources) -> dict[str, Written]:
    """
    Hands 1, 2, 3 under the setting (cipher_units_slots.manuscript_docs) in the reading the MDL inventory of each
    picks, with pages and paragraphs, first SIZE tokens.
    """
    docs = cus.manuscript_docs(setting)
    out = {}
    for hand in cu.HANDS:
        doc = docs[f"hand {hand}"]
        cut = cu.segment(cu.Text(doc.name, doc.lines))
        paragraphs, k = [], -1
        for meta in doc.meta:
            k += meta.paragraph_first
            paragraphs.append(f"{meta.page}:{k}")
        lines = [[cut.best[key][0] for key in line] for line in doc.lines]
        out[doc.name] = Written(doc.name, lines, [m.page for m in doc.meta], paragraphs).first(SIZE)
    return out


def shuffled_across(text: Written, rng: random.Random) -> Written:
    pool = [w for line in text.lines for w in line]
    rng.shuffle(pool)
    lines, at = [], 0
    for line in text.lines:
        lines.append(pool[at : at + len(line)])
        at += len(line)
    return Written(f"{text.name}, shuffled", lines, text.pages, text.paragraphs)


def build(candidate: str, words: list[str], names: list[tuple[str, ...]], ciphers: dict[str, Cipher], shape: Written, seam: cv.SeamTable, units: list[str], book: BookWords, rng: random.Random) -> Written:
    """The text a candidate writes from one period text (one cipher for every candidate of the text), on the lines, paragraphs and pages of the shape."""
    if candidate.startswith("e "):
        letters = [c for w in words for c in w]
        return write_filler(letters, candidate, shape, seam, units, book, rng)

    if candidate == "d dictionary":
        types = sorted(set(words))
        source: list[tuple[str, ...]] = []
        while len(source) < min(SIZE, len(words)):
            source += [tuple(w) for w in rng.sample(types, len(types))]
    elif candidate == "d names":
        source = [rng.choice(names) for _ in range(SIZE)]
    else:
        source = [tuple(w) for w in words]
    source = source[:SIZE]
    layout = lay_out(len(source), shape)
    order = reorder(len(source), layout, SCOPES.get(candidate), rng)
    cipher = ciphers["names" if candidate == "d names" else "text"]
    rewrite = {"b first": "first", "b word": "word"}.get(candidate)
    return write_cipher([source[i] for i in order], layout, cipher, rewrite, seam, units, rng)


def lay_out(n: int, shape: Written) -> list[Slot]:
    """n tokens on the lines of the shape in reading order, cycling through it."""
    slots, at, cycle = [], 0, 0
    while at < n:
        for line, page, paragraph in zip(shape.lines, shape.pages, shape.paragraphs):
            if at >= n:
                break

            k = min(len(line), n - at)
            slots.append(Slot(at, k, f"{cycle}:{page}", f"{cycle}:{paragraph}"))
            at += k
        cycle += 1
    return slots


def reorder(n: int, layout: list[Slot], scope: str | None, rng: random.Random) -> list[int]:
    """The source index written at every position: the identity, or the words permuted inside each line / paragraph / page / the text."""
    order = list(range(n))
    if scope is None:
        return order

    groups: dict[object, list[int]] = {}
    for k, slot in enumerate(layout):
        key = {"line": k, "paragraph": slot.paragraph, "page": slot.page, "text": 0}[scope]
        groups.setdefault(key, []).extend(range(slot.at, slot.at + slot.length))
    for positions in groups.values():
        drawn = rng.sample(positions, len(positions))
        for p, i in zip(positions, drawn):
            order[p] = i
    return order


def write_cipher(plain: list[tuple[str, ...]], layout: list[Slot], cipher: Cipher, rewrite: str | None, seam: cv.SeamTable, units: list[str], rng: random.Random) -> Written:
    """The plain words enciphered in writing order: rewrite by the state, substitution, start rule, local errors."""
    lines, pages, paragraphs = [], [], []
    for slot in layout:
        previous = START
        line = []
        for token in plain[slot.at : slot.at + slot.length]:
            if rewrite == "first":
                token = (cipher.first_letter[previous],) + token[1:]
            elif rewrite == "word":
                shift = cipher.shift[previous]
                token = tuple(cipher.letters[(cipher.index[c] + shift) % len(cipher.letters)] for c in token)
            core = tuple(cipher.substitution[c] for c in token)
            start = cipher.rule[previous] if rng.random() < PHI else ()
            word = with_errors(start, core, seam, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return Written("plant", lines, pages, paragraphs)


def with_errors(start: Units, core: Units, seam: cv.SeamTable, units: list[str], rng: random.Random) -> Units:
    """core_vocabulary.plant's local errors: one unit miswritten, one left out, or the start drawn wrong."""
    roll = rng.random()
    if roll < ERRORS / 3:
        k = rng.randrange(len(core))
        core = core[:k] + (rng.choice(units),) + core[k + 1 :]
    elif roll < 2 * ERRORS / 3 and len(core) > 1:
        k = rng.randrange(len(core))
        core = core[:k] + core[k + 1 :]
    elif roll < ERRORS:
        start = seam.draw_overall(rng)
    return start + core


def write_filler(letters: list[str], candidate: str, shape: Written, seam: cv.SeamTable, units: list[str], book: BookWords, rng: random.Random) -> Written:
    """The I140 mode: a word carries the next plain letter (its fixed word type) in CONTENT_SHARE of the words, the rest is filler."""
    alphabet = sorted(set(letters))
    content = dict(zip(alphabet, rng.sample(book.commonest, len(alphabet))))
    rule = {u: seam.draw(u, rng) for u in [*units, START]}
    stream = iter(letters)
    lines, pages, paragraphs = [], [], []
    for slot in lay_out(SIZE, shape):
        previous = START
        line = []
        for _ in range(slot.length):
            letter = next(stream, None) if rng.random() < CONTENT_SHARE else None
            if letter is not None:
                start, core = (), content[letter]
            elif candidate == "e book words":
                start, core = (), book.draw_after(previous, rng)
            else:
                start, core = rule.get(previous, ()) if rng.random() < PHI else (), rng.choice(book.dealt)
            word = with_errors(start, core, seam, units, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
        pages.append(slot.page)
        paragraphs.append(slot.paragraph)
    return Written(candidate, lines, pages, paragraphs)


def measure_text(text: Written, rng: random.Random) -> dict[str, float]:
    tokens = [w for line in text.lines for w in line]
    out = {"F1": f1_gain(text.lines)}
    out.update(zip(("g1", "g2", "g3", "g4"), f16_profile(text, rng)))
    links = word_link.word_link(text.lines, variants=("word", "inner"), draws=DRAWS // 2, seed=rng.randrange(2**31))
    out["link word"] = links["word"].excess
    out["link inner"] = links["inner"].excess
    out["colour"] = page_colour(text, rng)
    out["seam"] = seam_bits(text, rng)
    out["s-e"], out["c-e"] = slot_links(tokens, rng)
    lines = cv.Lines(text.name, text.lines, text.pages)
    m0 = cv.measure(tokens, SIZE)
    if m0 is None:
        out.update({k: math.nan for k in ("types M0", "types M1", "H tokens", "H inside")})
        return out

    passed = cv.derive(lines, rng, DRAWS).passed
    m1 = cv.measure(cv.merge(lines, passed, "M1")[0].tokens(), SIZE)
    out.update({"types M0": m0["types"], "types M1": m1["types"], "H tokens": m0["H tokens"], "H inside": m0["H inside"]})
    return out


def f1_gain(lines: list[list[Units]]) -> float:
    """lm_gain's word bigram over the class bigram, the class the first and last unit; blocks of F1_BLOCK lines alternate train / test."""
    blocks = [lines[i : i + F1_BLOCK] for i in range(0, len(lines), F1_BLOCK)]
    train = [line for i, b in enumerate(blocks) if i % 2 == 0 for line in b]
    test = [line for i, b in enumerate(blocks) if i % 2 == 1 for line in b]
    _, class_bigram, word_bigram = lm_gain.evaluate(train, test, edge_class)
    return class_bigram - word_bigram


def edge_class(word: Units) -> tuple[str, str]:
    return word[0], word[-1]


def f16_profile(text: Written, rng: random.Random) -> list[float]:
    """word_distance.profile on the pages (lines joined): gain as written minus the words shuffled inside the page."""
    by_page: dict[str, list[Units]] = {}
    for line, page in zip(text.lines, text.pages):
        by_page.setdefault(page, []).extend(line)
    pages = [p for p in by_page.values() if len(p) >= MIN_PAGE_WORDS]
    written = [gain(pages, g) for g in GAPS]
    shuffled = [0.0] * len(GAPS)
    for _ in range(PAGE_SHUFFLES):
        mixed = [rng.sample(p, len(p)) for p in pages]
        for k, g in enumerate(GAPS):
            shuffled[k] += gain(mixed, g) / PAGE_SHUFFLES
    return [w - s for w, s in zip(written, shuffled)]


def page_colour(text: Written, rng: random.Random) -> float:
    """Mean over the text's commonest units of R squared (page -> mean count per inner word in the line) minus its null."""
    counts = Counter(u for line in text.lines for w in line for u in w)
    top = [u for u, _ in counts.most_common(COLOUR_UNITS)]
    rows, labels = [], []
    for line, page in zip(text.lines, text.pages):
        if len(line) < MIN_LINE_WORDS:
            continue

        inner = line[1:-1]
        rows.append([sum(w.count(u) for w in inner) / len(inner) for u in top])
        labels.append(page)
    x = np.array(rows)
    g = cus.encode(labels)
    nrng = np.random.default_rng(rng.randrange(2**32))
    observed = np.array([r_squared(g, x[:, k]) for k in range(len(top))])
    null = np.zeros(len(top))
    for _ in range(COLOUR_DRAWS):
        h = nrng.permutation(g)
        null += np.array([r_squared(h, x[:, k]) for k in range(len(top))]) / COLOUR_DRAWS
    return float((observed - null).mean())


def r_squared(groups: np.ndarray, values: np.ndarray) -> float:
    n = np.bincount(groups)
    sums = np.bincount(groups, values)
    mean = values.mean()
    total = ((values - mean) ** 2).sum()
    between = (sums[n > 0] ** 2 / n[n > 0]).sum() - len(values) * mean**2
    return float(between / total) if total else 0.0


def seam_bits(text: Written, rng: random.Random) -> float:
    """I(last unit of the word before; first unit of the word) inside lines, minus the words shuffled in their lines."""
    observed = edge_mi(text.lines)
    null = [edge_mi([rng.sample(line, len(line)) for line in text.lines]) for _ in range(DRAWS)]
    return observed - float(np.mean(null))


def edge_mi(lines: list[list[Units]]) -> float:
    pairs = [(a[-1], b[0]) for line in lines for a, b in zip(line, line[1:])]
    return cus.mi_bits(cus.encode([p[0] for p in pairs]), cus.encode([p[1] for p in pairs]))[0]


def slot_links(tokens: list[Units], rng: random.Random) -> tuple[float, float]:
    """cipher_units_slots' excess MI start-end and core-end of the units2 slots, normed by the smaller entropy."""
    nrng = np.random.default_rng(rng.randrange(2**32))
    labels = [cus.slots(cus.Word(w, ()), "units2")[0] for w in tokens[:SIZE]]
    start_end = cus.excess_mi([(s, e) for s, _, e in labels], DRAWS, nrng)
    core_end = cus.excess_mi([(c, e) for _, c, e in labels], DRAWS, nrng)
    return start_end.value, core_end.value


def print_summary(group: str, by_candidate: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]]) -> None:
    hands = [manuscript[f"hand {h}"] for h in cu.HANDS]
    for block in (LINK_MEASURES, SHAPE_MEASURES):
        print(f"\n  {group}: median [min max] over the texts")
        print(f"  {'candidate':16}" + "".join(f"{m:>22}" for m in block))
        for candidate, rows in by_candidate.items():
            print(f"  {candidate:16}" + "".join(f"{cell([r[m] for r in rows]):>22}" for m in block))
        print(f"  {'hands 1/2/3':16}" + "".join(f"{' / '.join(fmt(h[m]) for h in hands):>22}" for m in block))


def cell(values: list[float]) -> str:
    xs = [v for v in values if math.isfinite(v)]
    if not xs:
        return "-"
    return f"{fmt(float(np.median(xs)))} [{fmt(min(xs))} {fmt(max(xs))}]"


def fmt(x: float) -> str:
    if not math.isfinite(x):
        return "-"
    if abs(x) >= 100:
        return f"{x:.0f}"
    return f"{x:.3f}"


def report_fit(group: str, by_candidate: dict[str, list[dict[str, float]]], manuscript: dict[str, dict[str, float]]) -> None:
    hands = [manuscript[f"hand {h}"] for h in cu.HANDS]
    print(f"\n  {group}   (Y = overlaps the hands, lo / hi = the texts lie below / above)")
    print(f"  {'candidate':16}" + "".join(f"{m:>10}" for m in MEASURES) + "   fits")
    for candidate, rows in by_candidate.items():
        marks = []
        for m in MEASURES:
            xs = [r[m] for r in rows if math.isfinite(r[m])]
            low, high = min(h[m] for h in hands), max(h[m] for h in hands)
            marks.append("-" if not xs else "hi" if min(xs) > high else "lo" if max(xs) < low else "Y")
        print(f"  {candidate:16}" + "".join(f"{x:>10}" for x in marks) + f"   {marks.count('Y')}/{len(MEASURES)}")


class Cipher:
    """The fixed parts of one plant: substitution, start rule per last unit, the state tables of (b)."""

    def __init__(self, letters: list[str], substitution: dict[str, str], rule: dict[str, Units], first_letter: dict[str, str], shift: dict[str, int]):
        self.letters = letters
        self.index = {c: i for i, c in enumerate(letters)}
        self.substitution = substitution
        self.rule = rule
        self.first_letter = first_letter
        self.shift = shift

    @classmethod
    def of(cls, source: list[tuple[str, ...]], seam: cv.SeamTable, units: list[str], rng: random.Random) -> Cipher:
        letters = sorted({c for t in source for c in t})
        if len(letters) > len(units):
            raise ValueError(f"{len(letters)} letters for {len(units)} units")
        substitution = dict(zip(letters, rng.sample(units, len(letters))))
        ends = Counter(substitution[t[-1]] for t in source)
        row_of = {u: last for (u, _), last in zip(ends.most_common(), seam.ranked())}
        row_of[START] = START
        states = [*units, START]
        rule = {u: seam.draw(row_of.get(u), rng) for u in states}
        first_letter = {u: rng.choice(letters) for u in states}
        shift = {u: rng.randrange(SHIFTS) for u in states}
        return cls(letters, substitution, rule, first_letter, shift)


class BookWords:
    """The words of hands 1 to 3 for the filler of (e): rows by the last unit of the word before, units dealt anew, the commonest types."""

    def __init__(self, rows: dict[str, tuple[list[Units], list[int]]], overall: tuple[list[Units], list[int]], dealt: list[Units], commonest: list[Units]):
        self.rows = rows
        self.overall = overall
        self.dealt = dealt
        self.commonest = commonest

    @classmethod
    def of(cls, text: cv.Lines, rng: random.Random) -> BookWords:
        counts: dict[str, Counter] = {}
        for line in text.lines:
            previous = START
            for w in line:
                counts.setdefault(previous, Counter())[w] += 1
                previous = w[-1]
        rows = {last: (list(c), list(c.values())) for last, c in counts.items() if sum(c.values()) >= SEAM_FLOOR}
        overall = Counter(text.tokens())
        dealt = cv.units_shuffled(text, rng).tokens()
        return cls(rows, (list(overall), list(overall.values())), dealt, [w for w, _ in overall.most_common(CONTENT_TYPES)])

    def draw_after(self, last: str, rng: random.Random) -> Units:
        words, weights = self.rows.get(last, self.overall)
        return rng.choices(words, weights)[0]


@dataclass
class Written:
    name: str
    lines: list[list[Units]]
    pages: list[str]
    paragraphs: list[str]

    def first(self, n: int) -> Written:
        lines, pages, paragraphs, left = [], [], [], n
        for line, page, paragraph in zip(self.lines, self.pages, self.paragraphs):
            if left <= 0:
                break

            lines.append(line[:left])
            pages.append(page)
            paragraphs.append(paragraph)
            left -= len(line)
        return Written(self.name, lines, pages, paragraphs)


@dataclass(frozen=True)
class Slot:
    at: int
    length: int
    page: str
    paragraph: str
