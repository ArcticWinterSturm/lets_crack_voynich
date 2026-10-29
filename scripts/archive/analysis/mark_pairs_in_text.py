"""
Does the text of one scribe do something with the pairs of marks of the wheel of f57v that it does not do with
other pairs of glyphs? (RemoteFox, hypothesis 9 of remotefox_analyza_kola.md, 8 Oct 2026)

In rings 1 and 3 of the wheel single glyphs stand between the words in twos and threes (`o d`, `l o`, `s y`,
`l g`, `f o`, `a r`, `v r`, `o k`, `l y`, `y f`, `d o l`). RemoteFox reads them as rewrite rules: a pair says
what is written for what, or what a word is dressed in (`o d` -> `okeeod`, `l o` -> `lkeeol`). On f66r, the
other half of the same sheet, groups of two and three glyphs stand next to the fifteen words of the column.
If the pairs are rules the text was made by, the text should treat them unlike other pairs.

Text      Paragraph text without f57v and f66r, in the six forms of metrics.STACKS, for hands 1, 2, 3, 5 and
          for the whole text. Nothing is merged: `f` and `p`, `k` and `t`, `sh` and `ch` stay apart, because
          the marks tell them apart.
Measures  For every ordered pair of glyphs (a, b) that stand FLOOR times and more in the text, 56 numbers:
          - a next to b inside a word, as the last two glyphs of a word, as the first two glyphs of a word,
            on the seam (a ends a word, b starts the next one in the line), on the two edges of one word (a
            first, b last), the first glyphs of two words in a row, the last glyphs of two words in a row,
            the first glyphs of two lines one under the other, the first and the last glyph of a line; each
            as log2 of seen against the product of the two margins, in both orders. A pair has a number when
            EXPECTED are expected or RARE are seen;
          - inside a word, the seam and the edges again as a difference between a place and the rest (first
            word of the line, last word of the line, first line of a paragraph), and as the spread of the
            count among pages;
          - swap: how many frames (a word with one glyph taken out) hold both a and b, against the product of
            how many hold each, at the start of the word, at its end and anywhere;
          - twins (two words that differ by a for b at one place): how often they stand on one page, in one
            line and in two lines one under the other, against words placed at random; which of the two
            forms the first word of a line, the last word and the first line of a paragraph prefer; how the
            share of the two forms moves among pages;
          - dress: words that start with a and end with a and b in either order (the frame of okeeod and
            lkeeol), against the margins, and against the margins inside words with the same middle.
Null      A pair is ranked among the pairs of glyphs that are about as common (within FREQ times) and stand
          at like places of the word (the shares start / inside / end / alone differ by PLACE at most); the
          rank is a share between 0 and 1. The pairs of the wheel as a group: the mean share (level) and the
          mean distance of the share from the middle (spread), against the same set of pairs moved onto
          other glyphs (every glyph of the set replaced by another glyph of the text, the same one in all
          the pairs), DEALS times. That keeps how the pairs of the set share glyphs. The margins hold what
          is known: the frequencies of glyphs at the edges of words, the seam, the first word of a line and
          the first line of a paragraph are counted inside their own places.
Control   The rules of a set of pairs are planted in the text of hand 1: in a share of the lines (or pages,
          or first lines of paragraphs) a rule is followed KEPT of the times. Two sets: the pairs of the
          wheel themselves (would the test see the wheel if its pairs were rules of that strength?) and the
          wheel moved onto like glyphs (a false wheel). Every measure has its own plant. The plant starts at
          a fifth of the units; when the measure sees it (the median p of the level or of the spread under
          SAW), a twentieth is tried, otherwise the whole (half of the pages). Shown: the set on the text
          as it is, on the planted text, and on the planted text with its words dealt anew among the places
          (where the measure depends on the order of words). The plant is put into the text of a form after
          its layers; the controls run on three forms (CONTROL_STACKS). The test itself is checked on false
          wheels over the text as it is: the share of cells under 0.05 has to be one in twenty.

`v`, `g`, `x` and the numbered glyphs hardly stand in the text: `l g`, `v r`, `v 169` of the wheel and
`f 169`, `c 172`, `x t`, `x air d`, `o 172 l`, `o x p` of f66r are not tested, and `f f` is no pair of two
glyphs. A triple gives its two neighbouring pairs.

Prediction, written before the first run: the pairs of the wheel as a group stand out in no measure once the
best cell is multiplied by the number of cells. Closest comes "next to each other inside a word" in the order
as written (od, ol, ar, ok, ly, do are common neighbours in the script), with the level above the middle and p
between 0.05 and 0.2, and the same in every hand, not in hand 1 alone. Swap, twins and dress do not stand out.
The groups of f66r stand out in nothing. Controls: a rule planted in a fifth of the lines is found by the
measures of neighbours, of the seam, of the swap and of the dress; the measures of the first line of a
paragraph do not find a rule of that strength.

After the first run (mark_pairs_in_text_run_first.txt): the control was blind where a planted rule makes
something the text does not write (fewer than EXPECTED expected left the pair without a number: the dress, the
edges of a line), so a pair now has a number also when RARE are seen; the false wheels moved onto like glyphs
had too few pairs with a number, so the wheel itself is planted too; the control now reads the spread as well
(a measure that changes sign with the order of the pair cancels in the level of a set that holds both orders,
and the wheel holds `l o` and `o l`, `o d` and `d o`); a plant for the swap anywhere in the lines was missing.
Two measures were added after the first run had shown the pairs next to each other inside words: the pair as
the last two and as the first two glyphs of a word. After the second run the control on the wheel itself showed
the swap to be weak (a rule followed in a fifth of the lines moves the level of the wheel from 0.36 to 0.55,
onto the middle, because pairs of glyphs differ in how well they swap more than such a rule adds). So the
plants of the swap are read by the measures of the twins too, and one more test was added, hand against hand:
the level of the set in hand 1 minus its level in hand 2 (and 3; hand 2 minus hand 3 for comparison), against
the same difference of the set moved onto other glyphs. What the script does with a pair in every hand cancels
in it; it is the direct form of "the same scribe".

Run from data/:
PYTHONPATH=../scripts uv run --project .. --with quickjs --with cairosvg python ../scripts/mark_pairs_in_text.py > mark_pairs_in_text_run.txt
"""

from __future__ import annotations

import math
import time
import numpy
import corpus
import random
import metrics
import statistics
from typing import Callable
from typing import Iterator
from dataclasses import field
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from collections import defaultdict

LEFT_OUT = ("f57v", "f66r")
SAMPLES = {"ruka 1": "1", "ruka 2": "2", "ruka 3": "3", "ruka 5": "5", "celý text": None}
NAMES = {"written": "jak je psán", "clean": "očištěný", "careful": "opatrný řez", "loose": "volný řez", "standing": "samostatná slova", "bucket": "bucket"}
WHEEL = (("o", "d"), ("l", "o"), ("s", "y"), ("l", "g"), ("f", "o"), ("a", "r"), ("v", "r"), ("o", "k"), ("l", "y"), ("y", "f"), ("d", "o"), ("o", "l"))
LEAF = (("y", "o"), ("s", "sh"), ("y", "d"), ("d", "o"), ("sh", "y"), ("d", "s"), ("s", "f"), ("r", "t"))
SETS = {"kolo f57v": WHEEL, "list f66r": LEAF}
FLOOR = 50
FREQ = 4.0
PLACE = 0.3
EXPECTED = 2.0
RARE = 5
KINDS = 20
COUNTED = 20
SEEN = 10
TWINS = 5
LONG = 4
LEAST = 4
DEALS = 20_000
MORE = 1_000_000
CHUNK = 100_000
REFINED = 0.001
EXTREME = 0.1
AMONG = 6
EVENTS = ("inside", "ending", "beginning", "seam", "edges", "firsts", "lasts", "column", "line edges")
PLACED = ("inside", "seam", "edges")
PLACES = {"first": 2, "last": 3, "opening": 4}
FAMILIES = ("events", "twins", "dress")
SAW = 0.025
ALREADY = "already"
ORDER_FREE = ("inside", "ending", "beginning", "edges", "swap start", "swap end", "swap anywhere", "dress", "dress|middle")
TESTS = {"": "test skupiny", " apart": "rozdíl proti ruce 2"}
APART = (("ruka 1", "ruka 2"), ("ruka 1", "ruka 3"), ("ruka 2", "ruka 3"))
CONTROL_STACKS = ("written", "standing", "bucket")
CALIBRATION = 10
MOVED = 6
SHARES = (0.05, 0.2, 1.0)
PAGE_SHARES = (0.05, 0.2, 0.5)
KEPT = 0.8
SHOWN_RAW = (("ruka 1", "written"), ("ruka 1", "standing"), ("ruka 1", "bucket"), ("celý text", "written"), ("celý text", "standing"))
EVENT_NAMES = {
    "inside": "vedle sebe ve slově",
    "ending": "poslední dva znaky slova",
    "beginning": "první dva znaky slova",
    "seam": "šev: konec slova, začátek dalšího",
    "edges": "kraje slova: první a poslední znak",
    "firsts": "začátky dvou slov za sebou",
    "lasts": "konce dvou slov za sebou",
    "column": "začátky dvou řádků pod sebou",
    "line edges": "kraje řádku: první a poslední znak",
}
PLACE_NAMES = {"first": "první slovo řádku proti ostatním", "last": "poslední slovo řádku proti ostatním", "opening": "první řádek odstavce proti ostatním", "pages": "kolísání mezi stránkami"}
SWAP_NAMES = {"swap start": "záměna na začátku slova", "swap end": "záměna na konci slova", "swap anywhere": "záměna kdekoli ve slově"}
TWIN_NAMES = {"twins page": "dvojčata na téže stránce", "twins line": "dvojčata v témže řádku (proti stránce)", "twins next": "dvojčata v řádcích pod sebou (proti stránce)"}

Word = tuple[str, ...]
Pair = tuple[str, str]
Rules = dict[str, list[str]]
Rewrite = Callable[[list[list[str]], "list[list[str]] | None", Rules, random.Random, str], int]


def main() -> None:
    started = time.time()
    texts = {(sample, stack): read_text(hand, layers) for sample, hand in SAMPLES.items() for stack, layers in metrics.STACKS.items()}
    measured = {key: measure(lines) for key, lines in texts.items()}
    print("# Dvojice značek z kola f57v a skupiny znaků z f66r v běžném textu\n")
    print(f"Odstavcový text bez f57v a f66r, šest podob, ruce zvlášť. Měr na dvojici je {len(CELLS)}; nic se neslučuje.\n")
    report_texts(texts, measured)
    report_glyphs(measured)
    cells_tried = 0
    best = 1.0
    any_pair = extremes_of_any_pair(measured)
    for number, (label, pairs) in enumerate(SETS.items()):
        found = {key: group_cells(text, pairs, (number, place)) for place, (key, text) in enumerate(measured.items())}
        tried, lowest = report_groups(label, pairs, found)
        cells_tried += tried
        best = min(best, lowest)
        report_pairs(label, pairs, measured, any_pair)

    tried, lowest = report_differences(measured)
    cells_tried += tried
    best = min(best, lowest)

    print("## Kolik se zkoušelo\n")
    print(f"- Políček s výsledkem („skupina × míra × ruka × podoba × (hladina, rozptyl)“ a „dvě ruce × míra × podoba“): {cells_tried}.")
    print(f"- Nejmenší p mezi nimi: {told_p(best)}; vynásobeno počtem políček: {told_p(min(1.0, best * cells_tried))}.")
    print(f"- Rodin (šest podob je jeden text šestkrát): {len(SETS) * len(CELLS) * len(SAMPLES) * 2} „skupina × míra × ruka × (hladina, rozptyl)“ a {len(APART) * len(CELLS)} „dvě ruce × míra“, dohromady {FAMILIES_TRIED}.\n")
    report_calibration(measured)
    report_controls(texts, measured)
    print(f"\nBěh trval {czech(time.time() - started, 0)} s.")


def read_text(hand: str | None, layers: tuple[str, ...]) -> list[Line]:
    out = []
    for number, paragraph in enumerate(corpus.paragraph_tokens(hands=hand)):
        for place, row in enumerate(paragraph):
            if row[0].page in LEFT_OUT:
                continue

            words = [word for token in row for word in corpus.words_of(token, layers)]
            if words:
                out.append(Line(row[0].page, number, place == 0, words))

    return out


def measure(lines: list[Line], families: tuple[str, ...] = FAMILIES) -> Measured:
    """
    Every table of the given families over the glyphs that stand FLOOR times and more in the text.
    """
    counts = Counter(glyph for line in lines for word in line.words for glyph in word)
    alphabet = sorted(counts, key=lambda glyph: (-counts[glyph], glyph))
    place = {glyph: number for number, glyph in enumerate(alphabet)}
    common = [glyph for glyph in alphabet if counts[glyph] >= FLOOR]
    tables: dict[str, numpy.ndarray] = {}
    raw: dict[str, tuple[numpy.ndarray, numpy.ndarray]] = {}
    makers = {"events": event_tables, "twins": twin_tables, "dress": dress_tables}
    for family in families:
        made, counted = makers[family](lines, place)
        tables.update(made)
        raw.update(counted)

    size = len(common)
    return Measured(
        glyphs=common,
        counts=counts,
        similar=similar_glyphs(lines, common, counts),
        tables={name: table[:size, :size] for name, table in tables.items()},
        raw={name: (seen[:size, :size], expected[:size, :size]) for name, (seen, expected) in raw.items()},
        words=sum(len(line.words) for line in lines),
    )


def event_tables(lines: list[Line], place: dict[str, int]) -> tuple[dict[str, numpy.ndarray], dict[str, tuple[numpy.ndarray, numpy.ndarray]]]:
    """
    The tables of two glyphs met at a pair of places: seen against the product of the margins, the same as
    a difference between a place of the line or paragraph and the rest, and the spread among pages.
    """
    size = len(place)
    met = meetings(lines, place)
    tables: dict[str, numpy.ndarray] = {}
    raw: dict[str, tuple[numpy.ndarray, numpy.ndarray]] = {}
    for kind, rows in met.items():
        found = numpy.array(rows, dtype=numpy.int64).reshape(-1, 6)
        first, second = found[:, 0], found[:, 1]
        tables[kind], raw[kind] = lift(first, second, size)
        if kind not in PLACED:
            continue

        for name, column in PLACES.items():
            there = found[:, column].astype(bool)
            tables[f"{kind}@{name}"] = lift(first[there], second[there], size)[0] - lift(first[~there], second[~there], size)[0]
        tables[f"{kind}@pages"] = spread_among_pages(first, second, found[:, 5], size)

    return tables, raw


def meetings(lines: list[Line], place: dict[str, int]) -> dict[str, list[tuple[int, int, bool, bool, bool, int]]]:
    """
    Every meeting of two glyphs as (first glyph, second glyph, first word of the line, last word of the line,
    first line of a paragraph, page).
    """
    met: dict[str, list[tuple[int, int, bool, bool, bool, int]]] = {kind: [] for kind in EVENTS}
    pages: dict[str, int] = {}
    for number, line in enumerate(lines):
        page = pages.setdefault(line.page, len(pages))
        words = [[place[glyph] for glyph in word] for word in line.words]
        end = len(words) - 1
        for at, word in enumerate(words):
            where = (at == 0, at == end, line.opening, page)
            for first, second in zip(word, word[1:]):
                met["inside"].append((first, second, *where))
            if len(word) > 1:
                met["edges"].append((word[0], word[-1], *where))
                met["ending"].append((word[-2], word[-1], *where))
                met["beginning"].append((word[0], word[1], *where))
            if at == end:
                continue

            after = words[at + 1]
            across = (at == 0, at + 1 == end, line.opening, page)
            met["seam"].append((word[-1], after[0], *across))
            met["firsts"].append((word[0], after[0], *across))
            met["lasts"].append((word[-1], after[-1], *across))

        if end > 0:
            met["line edges"].append((words[0][0], words[-1][-1], False, False, line.opening, page))
        if number + 1 < len(lines) and lines[number + 1].page == line.page:
            met["column"].append((words[0][0], place[lines[number + 1].words[0][0]], False, False, line.opening, page))

    return met


def lift(first: numpy.ndarray, second: numpy.ndarray, size: int) -> tuple[numpy.ndarray, tuple[numpy.ndarray, numpy.ndarray]]:
    """
    log2 of seen against the product of the margins; no number where fewer than EXPECTED are expected and
    fewer than RARE are seen.
    """
    seen = numpy.bincount(first * size + second, minlength=size * size).reshape(size, size).astype(float)
    expected = seen.sum(1, keepdims=True) * seen.sum(0, keepdims=True) / max(seen.sum(), 1.0)
    table = numpy.log2((seen + 0.5) / (expected + 0.5))
    table[(expected < EXPECTED) & (seen < RARE)] = numpy.nan
    return table, (seen, expected)


def spread_among_pages(first: numpy.ndarray, second: numpy.ndarray, page: numpy.ndarray, size: int) -> numpy.ndarray:
    """
    log2 of chi square per degree of freedom of the count of a pair among pages, the expected count of a page
    being the product of its own margins scaled to the whole count; pages expecting less than one are left out.
    """
    pages = int(page.max()) + 1
    seen = numpy.bincount((page * size + first) * size + second, minlength=pages * size * size).reshape(pages, size, size).astype(float)
    totals = numpy.maximum(seen.sum((1, 2), keepdims=True), 1.0)
    expected = seen.sum(2, keepdims=True) * seen.sum(1, keepdims=True) / totals
    fitted = expected * (seen.sum(0) / numpy.maximum(expected.sum(0), 1e-9))
    used = fitted >= 1.0
    return chi_per_freedom(seen, fitted, used, used.sum(0) - 1, seen.sum(0) >= COUNTED)


def chi_per_freedom(seen: numpy.ndarray, fitted: numpy.ndarray, used: numpy.ndarray, freedom: numpy.ndarray, enough: numpy.ndarray) -> numpy.ndarray:
    chi = numpy.where(used, (seen - fitted) ** 2 / numpy.where(used, fitted, 1.0), 0.0).sum(0)
    told = enough & (freedom >= LEAST) & (chi > 0)
    return numpy.where(told, numpy.log2(numpy.where(told, chi, 1.0) / numpy.where(told, freedom, 1)), numpy.nan)


def twin_tables(lines: list[Line], place: dict[str, int]) -> tuple[dict[str, numpy.ndarray], dict[str, tuple[numpy.ndarray, numpy.ndarray]]]:
    """
    The tables of the swap (frames that hold both glyphs) and of the twins (two kinds of word that differ by
    one glyph at one place): how near they stand and which form which place prefers.
    """
    size = len(place)
    kinds, chance, pages = kinds_of_words(lines)
    frames: dict[str, dict[tuple[Word, Word], dict[str, Word]]] = {name: defaultdict(dict) for name in SWAP_NAMES}
    for word in kinds:
        if len(word) < 2:
            continue

        for at, glyph in enumerate(word):
            frames["swap anywhere"][(word[:at], word[at + 1 :])][glyph] = word
        if len(word) > 2:
            frames["swap start"][((), word[1:])][word[0]] = word
            frames["swap end"][(word[:-1], ())][word[-1]] = word

    tables: dict[str, numpy.ndarray] = {}
    raw: dict[str, tuple[numpy.ndarray, numpy.ndarray]] = {}
    for name, found in frames.items():
        holds = numpy.zeros(size)
        shared = numpy.zeros((size, size))
        for worn in found.values():
            here = [place[glyph] for glyph in worn]
            for glyph in here:
                holds[glyph] += 1
            for one, other in combinations(here, 2):
                shared[one, other] += 1
                shared[other, one] += 1

        expected = numpy.outer(holds, holds) / len(found)
        table = numpy.log2((shared + 0.5) / (expected + 0.5))
        table[numpy.minimum.outer(holds, holds) < KINDS] = numpy.nan
        tables[name], raw[name] = table, (shared, expected)

    tables.update(nearness_of_twins(frames["swap anywhere"], kinds, chance, place))
    tables.update(forms_of_twins(frames["swap anywhere"], kinds, pages, place))
    return tables, raw


def kinds_of_words(lines: list[Line]) -> tuple[dict[Word, Kind], dict[str, float], int]:
    """
    Where every kind of word stands, and how likely two places taken at random are on one page, in one line
    and in two lines one under the other. Rows are numbered so that only lines of one page differ by one.
    """
    kinds: dict[Word, Kind] = defaultdict(Kind)
    pages: dict[str, int] = {}
    on_page: Counter = Counter()
    in_row: dict[int, int] = {}
    row, before = 0, None
    for line in lines:
        row += 1 if line.page == before else 2
        before = line.page
        page = pages.setdefault(line.page, len(pages))
        end = len(line.words) - 1
        for at, word in enumerate(line.words):
            kind = kinds[word]
            kind.total += 1
            kind.first += at == 0
            kind.last += at == end
            kind.opening += line.opening
            kind.pages[page] += 1
            kind.rows[row] += 1
        on_page[page] += len(line.words)
        in_row[row] = len(line.words)

    places = sum(in_row.values()) ** 2
    chance = {
        "page": sum(count * count for count in on_page.values()) / places,
        "line": sum(count * count for count in in_row.values()) / places,
        "next": sum(2 * count * in_row.get(row + 1, 0) for row, count in in_row.items()) / places,
    }
    return dict(kinds), chance, len(pages)


def nearness_of_twins(frames: dict[tuple[Word, Word], dict[str, Word]], kinds: dict[Word, Kind], chance: dict[str, float], place: dict[str, int]) -> dict[str, numpy.ndarray]:
    size = len(place)
    pairs = numpy.zeros((size, size))
    weight = numpy.zeros((size, size))
    together = {name: numpy.zeros((size, size)) for name in chance}
    for worn in frames.values():
        for (one, word), (other, twin) in combinations(worn.items(), 2):
            first, second = kinds[word], kinds[twin]
            near = (
                sum(times * second.pages[page] for page, times in first.pages.items() if page in second.pages),
                sum(times * second.rows[row] for row, times in first.rows.items() if row in second.rows),
                sum(times * (second.rows.get(row + 1, 0) + second.rows.get(row - 1, 0)) for row, times in first.rows.items()),
            )
            for a, b in ((place[one], place[other]), (place[other], place[one])):
                pairs[a, b] += 1
                weight[a, b] += first.total * second.total
                for name, count in zip(together, near):
                    together[name][a, b] += count

    on_page = together["page"]
    tables = {"twins page": numpy.where(pairs >= TWINS, numpy.log2((on_page + 0.5) / (weight * chance["page"] + 0.5)), numpy.nan)}
    for name in ("line", "next"):
        closer = numpy.log2((together[name] + 0.5) / (on_page + 0.5) / (chance[name] / chance["page"]))
        tables[f"twins {name}"] = numpy.where(on_page >= SEEN, closer, numpy.nan)
    return tables


def forms_of_twins(frames: dict[tuple[Word, Word], dict[str, Word]], kinds: dict[Word, Kind], pages: int, place: dict[str, int]) -> dict[str, numpy.ndarray]:
    """
    For the pair (a, b): log2 of the odds that a twin stands at the place in its form with b and not in its
    form with a, against the same odds elsewhere; and how the share of the two forms moves among pages.
    """
    size = len(place)
    forms = {name: numpy.zeros((size, size)) for name in ("all", *PLACES)}
    by_page = numpy.zeros((pages, size, size))
    for worn in frames.values():
        for (one, word), (other, twin) in combinations(worn.items(), 2):
            for a, b, kind in ((place[one], place[other], kinds[word]), (place[other], place[one], kinds[twin])):
                forms["all"][a, b] += kind.total
                forms["first"][a, b] += kind.first
                forms["last"][a, b] += kind.last
                forms["opening"][a, b] += kind.opening
                for page, times in kind.pages.items():
                    by_page[page, a, b] += times

    whole = forms["all"]
    enough = (whole >= COUNTED) & (whole.T >= COUNTED)
    tables = {}
    for name in PLACES:
        there = forms[name]
        rest = whole - there
        odds = numpy.log2((there.T + 0.5) * (rest + 0.5) / ((there + 0.5) * (rest.T + 0.5)))
        tables[f"balance@{name}"] = numpy.where(enough & (there + there.T >= SEEN), odds, numpy.nan)

    both = by_page + by_page.transpose(0, 2, 1)
    with_a = both * (whole / numpy.maximum(whole + whole.T, 1.0))
    seen = numpy.concatenate([by_page, by_page.transpose(0, 2, 1)])
    fitted = numpy.concatenate([with_a, both - with_a])
    used = numpy.concatenate([both >= 5, both >= 5]) & (fitted > 0)
    tables["balance@pages"] = chi_per_freedom(seen, fitted, used, (both >= 5).sum(0) - 1, enough)
    return tables


def dress_tables(lines: list[Line], place: dict[str, int]) -> tuple[dict[str, numpy.ndarray], dict[str, tuple[numpy.ndarray, numpy.ndarray]]]:
    """
    Words of LONG glyphs and more that start with a and end with a and b in either order, against the product
    of the margins, and against the same product taken inside every middle (the word without its first glyph
    and its last two) and summed.
    """
    size = len(place)
    words = Counter(word for line in lines for word in line.words if len(word) >= LONG)
    starts: dict[Word, Counter] = defaultdict(Counter)
    ends: dict[Word, Counter] = defaultdict(Counter)
    worn = numpy.zeros((size, size))
    started = numpy.zeros(size)
    ended = numpy.zeros((size, size))
    for word, times in words.items():
        first, one, other = place[word[0]], place[word[-2]], place[word[-1]]
        starts[word[1:-2]][first] += times
        ends[word[1:-2]][(one, other)] += times
        started[first] += times
        ended[one, other] += times
        if one != other and first in (one, other):
            worn[first, other if first == one else one] += times

    given = numpy.zeros((size, size))
    for middle, firsts in starts.items():
        wearing = sum(firsts.values())
        for (one, other), times in ends[middle].items():
            if one == other:
                continue

            for first, partner in ((one, other), (other, one)):
                given[first, partner] += firsts.get(first, 0) * times / wearing

    expected = started[:, None] * (ended + ended.T) / max(sum(words.values()), 1)
    tables = {"dress": numpy.log2((worn + 0.5) / (expected + 0.5)), "dress|middle": numpy.log2((worn + 0.5) / (given + 0.5))}
    for table in tables.values():
        table[(expected < EXPECTED) & (worn < RARE)] = numpy.nan
    return tables, {"dress": (worn, expected)}


def similar_glyphs(lines: list[Line], common: list[str], counts: Counter) -> list[list[int]]:
    """
    For every common glyph the common glyphs about as frequent and standing at like places of the word.
    """
    profiles = places_in_words(lines)
    similar = []
    for glyph in common:
        like = []
        for number, other in enumerate(common):
            apart = sum(abs(one - two) for one, two in zip(profiles[glyph], profiles[other])) / 2
            if abs(math.log2(counts[other] / counts[glyph])) <= math.log2(FREQ) and apart <= PLACE:
                like.append(number)
        similar.append(like)

    return similar


def places_in_words(lines: list[Line]) -> dict[str, list[float]]:
    """
    For every glyph the shares of its occurrences at the start of a word, inside, at the end and alone.
    """
    seen: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0])
    for line in lines:
        for word in line.words:
            for at, glyph in enumerate(word):
                seen[glyph][3 if len(word) == 1 else 0 if at == 0 else 2 if at == len(word) - 1 else 1] += 1

    return {glyph: [count / sum(places) for count in places] for glyph, places in seen.items()}


def report_texts(texts: dict[tuple[str, str], list[Line]], measured: dict[tuple[str, str], Measured]) -> None:
    print("## Texty\n")
    print("| ruka | podoba | řádků | slov | častých znaků | dvojic kola k měření | dvojic f66r k měření |")
    print("|---|---|---|---|---|---|---|")
    for (sample, stack), lines in texts.items():
        text = measured[(sample, stack)]
        print(f"| {sample} | {NAMES[stack]} | {len(lines)} | {text.words} | {len(text.glyphs)} | {len(text.usable(WHEEL))} z {len(WHEEL)} | {len(text.usable(LEAF))} z {len(LEAF)} |")
    print()
    for label, pairs in SETS.items():
        for sample in SAMPLES:
            missing = sorted({told_pair(pair) for stack in metrics.STACKS for pair in pairs if pair not in measured[(sample, stack)].usable(pairs)})
            print(f"- {label}, {sample}: v některé podobě nejdou měřit {', '.join(missing) or 'žádné'}")
    print()


def report_glyphs(measured: dict[tuple[str, str], Measured]) -> None:
    print("## Které znaky se berou za podobné\n")
    print(f"Podobně častý: nejvýš {czech(FREQ, 0)}krát víc nebo míň. Podobné místo: podíly začátek / uvnitř / konec / samostatně se liší nejvýš o {czech(PLACE, 1)}.\n")
    for key in (("ruka 1", "written"), ("ruka 1", "standing")):
        text = measured[key]
        print(f"{key[0]}, {NAMES[key[1]]}:\n")
        print("| znak | kolikrát | srovnávací znaky |")
        print("|---|---|---|")
        for glyph, like in zip(text.glyphs, text.similar):
            print(f"| `{glyph}` | {text.counts[glyph]} | {' '.join(f'`{text.glyphs[other]}`' for other in like if text.glyphs[other] != glyph) or '–'} |")
        print()


def group_cells(text: Measured, pairs: tuple[Pair, ...], seed: tuple[int, ...]) -> dict[str, Group | None]:
    places = text.places(pairs)
    return {cell.name: group_test(text.share_of(cell), places, len(text.glyphs), seed) for cell in CELLS}


def group_test(share: numpy.ndarray, places: list[tuple[int, int]], size: int, seed: tuple[int, ...], deals: int = DEALS) -> Group | None:
    """
    The mean share of the pairs (level) and their mean distance from the middle (spread), against the same
    set of pairs moved onto other glyphs of the text. The level is tested on both sides, the spread upwards.
    """
    seen = numpy.array([share[first, second] for first, second in places])
    told = seen[~numpy.isnan(seen)]
    if len(told) < LEAST:
        return None

    level, spread = float(told.mean()), float(numpy.abs(2 * told - 1).mean())
    members = sorted({glyph for pair in places for glyph in pair})
    column = {glyph: number for number, glyph in enumerate(members)}
    firsts = [column[first] for first, _ in places]
    seconds = [column[second] for _, second in places]
    levels, spreads = [], []
    for dealt in dealt_glyphs(size, len(members), deals, seed):
        values = share[dealt[:, firsts], dealt[:, seconds]]
        known = ~numpy.isnan(values)
        enough = known.sum(1) >= LEAST
        counted = known.sum(1)[enough]
        levels.append(numpy.where(known, values, 0.0).sum(1)[enough] / counted)
        spreads.append(numpy.where(known, numpy.abs(2 * values - 1), 0.0).sum(1)[enough] / counted)

    dealt_levels, dealt_spreads = numpy.concatenate(levels), numpy.concatenate(spreads)
    centre = float(dealt_levels.mean())
    p_level = (1 + int((numpy.abs(dealt_levels - centre) >= abs(level - centre) - 1e-12).sum())) / (1 + len(dealt_levels))
    p_spread = (1 + int((dealt_spreads >= spread - 1e-12).sum())) / (1 + len(dealt_spreads))
    if min(p_level, p_spread) <= REFINED and deals < MORE:
        return group_test(share, places, size, seed, MORE)

    return Group(len(told), level, centre, p_level, spread, p_spread)


def difference_test(one: Measured, other: Measured, cell: Cell, pairs: tuple[Pair, ...], seed: tuple[int, ...], deals: int = DEALS) -> Group | None:
    """
    The level of the set in one text minus its level in another, over the pairs that have a number in both,
    against the same difference of the set moved onto other glyphs (the same glyphs in both texts). What the
    script does with a pair in every hand cancels; what one hand does stays.
    """
    glyphs = [glyph for glyph in one.glyphs if glyph in other.glyphs]
    here = [one.glyphs.index(glyph) for glyph in glyphs]
    there = [other.glyphs.index(glyph) for glyph in glyphs]
    apart = one.share_of(cell)[numpy.ix_(here, here)] - other.share_of(cell)[numpy.ix_(there, there)]
    places = [(glyphs.index(first), glyphs.index(second)) for first, second in pairs if first in glyphs and second in glyphs]
    found = group_test(apart, places, len(glyphs), seed, deals)
    return None if found is None else Group(found.pairs, found.level, found.centre, found.p_level, found.spread, 1.0)


def dealt_glyphs(size: int, members: int, deals: int, seed: tuple[int, ...]) -> Iterator[numpy.ndarray]:
    dealer = numpy.random.default_rng(seed)
    for start in range(0, deals, CHUNK):
        yield numpy.argsort(dealer.random((min(CHUNK, deals - start), size)), axis=1)[:, :members]


def report_groups(label: str, pairs: tuple[Pair, ...], found: dict[tuple[str, str], dict[str, Group | None]]) -> tuple[int, float]:
    print(f"## Skupina jako celek: {label}\n")
    print("Hladina je průměrné pořadí dvojic skupiny mezi srovnávacími dvojicemi (0 nejníž, 1 nejvýš; 0,5 střed). V závorce p z obou stran proti téže skupině přesazené na jiné znaky a kolik dvojic skupiny má číslo. `–` = méně než čtyři dvojice s číslem.\n")
    for sample in SAMPLES:
        print(f"### {label}, {sample}\n")
        print("| míra | " + " | ".join(NAMES[stack] for stack in metrics.STACKS) + " |")
        print("|---|" + "---|" * len(metrics.STACKS))
        for cell in CELLS:
            row = [found[(sample, stack)][cell.name] for stack in metrics.STACKS]
            print(f"| {cell.name} | " + " | ".join("–" if group is None else f"{czech(group.level, 2)} ({told_p(group.p_level)}; {group.pairs})" for group in row) + " |")
        print()

    results = [(key, name, group) for key, cells in found.items() for name, group in cells.items() if group is not None]
    print(f"### {label}: souhrn\n")
    print("| ruka | políček s výsledkem | hladina p < 0,05 | hladina p < 0,01 | rozptyl p < 0,05 | rozptyl p < 0,01 |")
    print("|---|---|---|---|---|---|")
    for sample in SAMPLES:
        here = [group for (name, _), _, group in results if name == sample]
        if not here:
            print(f"| {sample} | 0 | – | – | – | – |")
            continue

        shares = [sum(1 for group in here if getattr(group, which) < limit) for which in ("p_level", "p_spread") for limit in (0.05, 0.01)]
        print(f"| {sample} | {len(here)} | " + " | ".join(f"{count} ({czech(count / len(here) * 100, 1)} %)" for count in shares) + " |")
    print()
    print("Políčka s p < 0,01 (hladina nebo rozptyl), od nejmenšího:\n")
    print("| ruka | podoba | míra | co | dvojic | hodnota | střed při přesazení | p |")
    print("|---|---|---|---|---|---|---|---|")
    low = [(group.p_level, sample, stack, name, "hladina", group, group.level, group.centre) for (sample, stack), name, group in results]
    low += [(group.p_spread, sample, stack, name, "rozptyl", group, group.spread, None) for (sample, stack), name, group in results]
    for p, sample, stack, name, which, group, value, centre in sorted(low, key=lambda row: row[:4]):
        if p < 0.01:
            print(f"| {sample} | {NAMES[stack]} | {name} | {which} | {group.pairs} | {czech(value, 2)} | {'–' if centre is None else czech(centre, 2)} | {told_p(p)} |")
    print()
    report_families(label, found)
    return 2 * len(results), min((row[0] for row in low), default=1.0)


def report_differences(measured: dict[tuple[str, str], Measured]) -> tuple[int, float]:
    """
    The pairs of the wheel in one hand against another: hand 1 wrote the wheel, so hand 1 against hands 2 and
    3 is the question, and hand 2 against hand 3 shows what two hands without the wheel give.
    """
    print("## Ruka proti ruce: kolo f57v\n")
    print("Hladina skupiny v jedné ruce minus hladina v druhé, přes dvojice, které mají číslo v obou; v závorce p z obou stran proti téže skupině přesazené na jiné znaky (v obou rukou stejně) a počet dvojic. Co dělá s dvojicí písmo u všech rukou, se odečte.\n")
    tried = 0
    lowest = 1.0
    for number, (one, other) in enumerate(APART):
        print(f"### {one} minus {other}\n")
        print("| míra | " + " | ".join(NAMES[stack] for stack in metrics.STACKS) + " |")
        print("|---|" + "---|" * len(metrics.STACKS))
        under = held = 0
        for place, cell in enumerate(CELLS):
            row = [difference_test(measured[(one, stack)], measured[(other, stack)], cell, WHEEL, (20 + number, place, at)) for at, stack in enumerate(metrics.STACKS)]
            told = [group for group in row if group is not None]
            tried += len(told)
            under += sum(1 for group in told if group.p_level < 0.05)
            lowest = min([lowest, *(group.p_level for group in told)])
            sides = [sum(1 for group in told if group.p_level < 0.05 and (group.level > group.centre) == above) for above in (True, False)]
            held += max(sides) >= 5
            mark = " **" if max(sides) >= 5 else ""
            print(f"| {cell.name}{mark} | " + " | ".join("–" if group is None else f"{signed(group.level)} ({told_p(group.p_level)}; {group.pairs})" for group in row) + " |")
        print(f"\n{one} minus {other}: p < 0,05 v {under} políčkách; měr, kde je rozdíl v aspoň pěti podobách na téže straně s p < 0,05 (označené `**`): {held} z {len(CELLS)}.\n")

    return tried, lowest


def report_families(label: str, found: dict[tuple[str, str], dict[str, Group | None]]) -> None:
    """
    A family is one measure in one hand over the six forms of the text; it holds when the level lies on one
    side of the middle with p < 0.05 in at least five forms.
    """
    families = FAMILIES_TRIED
    print(f"Rodiny (míra × ruka přes šest podob), kde je hladina v aspoň pěti podobách na téže straně s p < 0,05, a rodiny, kde je v aspoň pěti podobách rozptyl s p < 0,05. Medián p se násobí {families} rodinami.\n")
    print("| ruka | míra | co | hladiny v šesti podobách | medián p | × rodin |")
    print("|---|---|---|---|---|---|")
    held = 0
    for sample in SAMPLES:
        for cell in CELLS:
            row = [found[(sample, stack)][cell.name] for stack in metrics.STACKS]
            told = [group for group in row if group is not None]
            above = [group for group in told if group.p_level < 0.05 and group.level > group.centre]
            below = [group for group in told if group.p_level < 0.05 and group.level < group.centre]
            wide = [group for group in told if group.p_spread < 0.05]
            for which, hit, values in (("hladina", max(above, below, key=len), [g.p_level for g in told]), ("rozptyl", wide, [g.p_spread for g in told])):
                if len(hit) < 5:
                    continue

                held += 1
                middle = statistics.median(values)
                shown = " / ".join("–" if group is None else czech(group.level if which == "hladina" else group.spread, 2) for group in row)
                print(f"| {sample} | {cell.name} | {which} | {shown} | {told_p(middle)} | {told_p(min(1.0, middle * families))} |")
    print(f"\n{label}: takových rodin je {held} z {len(CELLS) * len(SAMPLES) * 2}.\n")


def report_pairs(label: str, pairs: tuple[Pair, ...], measured: dict[tuple[str, str], Measured], any_pair: tuple[int, int]) -> None:
    print(f"## Jednotlivé dvojice: {label}\n")
    print("Číslo je pořadí dvojice mezi srovnávacími dvojicemi v procentech (0 nejníž, 100 nejvýš), medián přes podoby textu, kde dvojice číslo má; `–` = číslo má v méně než třech podobách.\n")
    for sample in SAMPLES:
        print(f"### {label}, {sample}\n")
        print("| míra | " + " | ".join(told_pair(pair) for pair in pairs) + " |")
        print("|---|" + "---|" * len(pairs))
        for cell in CELLS:
            print(f"| {cell.name} | " + " | ".join(told_shares(shares_of_pair(measured, sample, cell, pair)) for pair in pairs) + " |")
        print()

    report_raw(label, pairs, measured)
    report_extremes(label, pairs, measured, any_pair)


def shares_of_pair(measured: dict[tuple[str, str], Measured], sample: str, cell: Cell, pair: Pair) -> list[float]:
    found = []
    for stack in metrics.STACKS:
        text = measured[(sample, stack)]
        if pair not in text.usable((pair,)):
            continue

        first, second = text.places((pair,))[0]
        share = text.share_of(cell)[first, second]
        if not math.isnan(share):
            found.append(float(share))

    return found


def told_shares(shares: list[float]) -> str:
    return "–" if len(shares) < 3 else str(round(statistics.median(shares) * 100))


def report_raw(label: str, pairs: tuple[Pair, ...], measured: dict[tuple[str, str], Measured]) -> None:
    shown = {"inside": "vedle sebe ve slově", "seam": "na švu", "edges": "na krajích slova", "swap anywhere": "společných rámů (záměna kdekoli)", "dress": "oblečených slov"}
    print(f"### {label}: počty\n")
    print("V buňce: viděno / čekáno ze součinu okrajů, pořadí shora mezi srovnávacími dvojicemi. U míry se dvěma pořadími nejdřív pořadí ab, za středníkem ba.\n")
    for key in SHOWN_RAW:
        text = measured[key]
        print(f"{key[0]}, {NAMES[key[1]]}:\n")
        print("| dvojice | " + " | ".join(shown.values()) + " |")
        print("|---|" + "---|" * len(shown))
        for pair in pairs:
            if pair not in text.usable((pair,)):
                print(f"| {told_pair(pair)} | " + " | ".join("nelze" for _ in shown) + " |")
                continue

            first, second = text.places((pair,))[0]
            print(f"| {told_pair(pair)} | " + " | ".join(told_raw(text, table, first, second) for table in shown) + " |")
        print()


def told_raw(text: Measured, table: str, first: int, second: int) -> str:
    orders = [(first, second)] if table.startswith("swap") else [(first, second), (second, first)]
    out = []
    for a, b in orders:
        seen, expected = text.raw[table]
        share, among = text.ranked(table)
        if math.isnan(share[a, b]):
            out.append(f"{seen[a, b]:.0f} / {czech(expected[a, b], 1)}, bez pořadí")
        else:
            above = round((1 - share[a, b]) * among[a, b] + 0.5)
            out.append(f"{seen[a, b]:.0f} / {czech(expected[a, b], 1)}, {above}. z {among[a, b]}")
    return "; ".join(out)


def report_extremes(label: str, pairs: tuple[Pair, ...], measured: dict[tuple[str, str], Measured], any_pair: tuple[int, int]) -> None:
    """
    A pair is extreme in a measure and a hand when its share is at most EXTREME or at least 1 - EXTREME in
    every form where it has a number (five forms at least) and it is ranked among AMONG pairs or more.
    """
    print(f"### {label}: dvojice na kraji pořadí ve všech podobách\n")
    print(f"Dvojice, která je v míře a ruce v nejnižší nebo nejvyšší desetině pořadí v každé podobě, kde má číslo (aspoň v pěti), mezi aspoň {AMONG} srovnávacími dvojicemi. Vedle: jak často totéž splní libovolná dvojice častých znaků.\n")
    print("| ruka | míra | dvojice | pořadí v podobách (%) |")
    print("|---|---|---|---|")
    tried = extreme = 0
    for sample in SAMPLES:
        for cell in CELLS:
            for pair in pairs:
                shares = shares_judged(measured, sample, cell, pair)
                if shares is None:
                    continue

                tried += 1
                if all(share <= EXTREME for share in shares) or all(share >= 1 - EXTREME for share in shares):
                    extreme += 1
                    print(f"| {sample} | {cell.name} | {told_pair(pair)} | {' / '.join(str(round(share * 100)) for share in shares)} |")

    any_tried, any_extreme = any_pair
    print(f"\n{label}: {extreme} z {tried} posuzovaných políček „dvojice × míra × ruka“ ({czech(extreme / max(tried, 1) * 100, 1)} %). Libovolná dvojice častých znaků: {any_extreme} z {any_tried} ({czech(any_extreme / max(any_tried, 1) * 100, 1)} %).\n")


def shares_judged(measured: dict[tuple[str, str], Measured], sample: str, cell: Cell, pair: Pair) -> list[float] | None:
    shares = []
    for stack in metrics.STACKS:
        text = measured[(sample, stack)]
        if pair not in text.usable((pair,)):
            continue

        first, second = text.places((pair,))[0]
        if cell.turned:
            first, second = second, first
        share, among = text.ranked(cell.table)
        if not math.isnan(share[first, second]):
            if among[first, second] < AMONG:
                return None
            shares.append(float(share[first, second]))

    return shares if len(shares) >= 5 else None


def extremes_of_any_pair(measured: dict[tuple[str, str], Measured]) -> tuple[int, int]:
    """
    How often any ordered pair of glyphs common in all six forms is extreme by the rule of report_extremes.
    """
    tried = extreme = 0
    for sample in SAMPLES:
        glyphs = sorted(set.intersection(*(set(measured[(sample, stack)].glyphs) for stack in metrics.STACKS)))
        for table in sorted({cell.table for cell in CELLS}):
            shares, amongs = [], []
            for stack in metrics.STACKS:
                text = measured[(sample, stack)]
                at = [text.glyphs.index(glyph) for glyph in glyphs]
                share, among = text.ranked(table)
                shares.append(share[numpy.ix_(at, at)])
                amongs.append(among[numpy.ix_(at, at)])

            share, among = numpy.array(shares), numpy.array(amongs)
            told = ~numpy.isnan(share)
            judged = (told.sum(0) >= 5) & ~(told & (among < AMONG)).any(0)
            low = (~told | (share <= EXTREME)).all(0)
            high = (~told | (share >= 1 - EXTREME)).all(0)
            turned = sum(1 for cell in CELLS if cell.table == table)
            tried += int(judged.sum()) * turned
            extreme += int((judged & (low | high)).sum()) * turned

    return tried, extreme


def report_calibration(measured: dict[tuple[str, str], Measured]) -> None:
    """
    False wheels on the text as it is: the share of cells under 0.05 must be about one in twenty. A wheel
    moved onto any glyphs is the null itself; a wheel moved onto like glyphs says whether a set of pairs
    of the same kinds of glyph as the wheel is fairly judged by it.
    """
    print("## Kontrola testu: falešná kola na nezměněném textu\n")
    print(f"Dvojice kola přesazené na jiné znaky ({CALIBRATION} přesazení každého druhu), ruka 1, šest podob, všechny míry; p z {DEALS // 10} dalších přesazení. Má vyjít kolem 5 % a 1 %.\n")
    print("| přesazení | co | políček | p < 0,05 | p < 0,01 |")
    print("|---|---|---|---|---|")
    for like, name in ((False, "na libovolné znaky"), (True, "na podobné znaky")):
        dealer = random.Random(1)
        under = {0.05: 0, 0.01: 0}
        spread_under = {0.05: 0, 0.01: 0}
        tried = 0
        for stack in metrics.STACKS:
            text = measured[("ruka 1", stack)]
            for number in range(CALIBRATION):
                places = text.places(false_wheel(text, dealer, like))
                for cell in CELLS:
                    group = group_test(text.share_of(cell), places, len(text.glyphs), (7, number), DEALS // 10)
                    if group is None:
                        continue

                    tried += 1
                    for limit in under:
                        under[limit] += group.p_level < limit
                        spread_under[limit] += group.p_spread < limit

        print(f"| {name} | hladina | {tried} | {czech(under[0.05] / tried * 100, 1)} % | {czech(under[0.01] / tried * 100, 1)} % |")
        print(f"| {name} | rozptyl | {tried} | {czech(spread_under[0.05] / tried * 100, 1)} % | {czech(spread_under[0.01] / tried * 100, 1)} % |")
    print()


def false_wheel(text: Measured, dealer: random.Random, like: bool) -> tuple[Pair, ...]:
    """
    The pairs of the wheel with every glyph replaced by another glyph of the text, the same one in all the
    pairs: by any common glyph, or (like) by a glyph about as frequent that stands at like places of the
    word. At least MOVED glyphs are moved.
    """
    members = sorted({glyph for pair in text.usable(WHEEL) for glyph in pair})
    while True:
        moved: dict[str, str] = {}
        for glyph in members:
            fitting = [text.glyphs[other] for other in text.similar[text.glyphs.index(glyph)]] if like else list(text.glyphs)
            free = [other for other in fitting if other not in moved.values()]
            if not free:
                break
            moved[glyph] = dealer.choice(free)

        if len(moved) == len(members) and sum(1 for glyph, other in moved.items() if glyph != other) >= MOVED:
            return tuple((moved[first], moved[second]) for first, second in text.usable(WHEEL))


def report_controls(texts: dict[tuple[str, str], list[Line]], measured: dict[tuple[str, str], Measured]) -> None:
    print("## Kontrola se známou odpovědí: zasazené pravidlo\n")
    print(f"Ruka 1, podoby {', '.join(NAMES[stack] for stack in CONTROL_STACKS)}. Pravidla sady dvojic se zasadí do textu každé podoby: v daném podílu řádků (stránek, prvních řádků odstavců) se pravidlo dodrží v {czech(KEPT * 100, 0)} % příležitostí. Sady jsou dvě: dvojice kola samy a falešné kolo (dvojice kola přesazené na podobné znaky). Nejdřív podíl {czech(SHARES[1], 2)}; když ho míra vidí, zkusí se slabší, jinak silnější. Míra zásah vidí, když je medián p hladiny nebo rozptylu pod {czech(SAW, 3)}; rozdíl proti ruce 2, když je pod ní medián p rozdílu. V buňce skupiny: hladina, medián přes podoby, v závorce medián p hladiny a medián p rozptylu. V buňce rozdílu: hladina zasazené ruky 1 minus hladina ruky 2, v závorce medián p. „Zamíchané“ = zasazený text se slovy rozdanými znovu mezi místa, při nejslabším podílu, který některá míra zásahu viděla; „nezávisí“ = míra na pořadí slov nestojí, `–` = zásah vidět nebyl.\n")
    base = measured[("ruka 1", "clean")]
    sets = {"kolo": tuple(base.usable(WHEEL)), "falešné kolo": false_wheel(base, random.Random(2), like=True)}
    print(f"Falešné kolo: {', '.join(told_pair(pair) for pair in sets['falešné kolo'])}\n")
    print("| zasazené pravidlo | míra | sada | podíl | bez zásahu | se zásahem | zamíchané | rozdíl proti ruce 2 bez zásahu | rozdíl se zásahem | zásahů (medián) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    weakest: dict[tuple[str, str, str, str], float | str | None] = {}
    for plant in PLANTS:
        for number, (label, pairs) in enumerate(sets.items()):
            for (table, test), share in report_plant(plant, number, label, pairs, texts, measured).items():
                weakest[(plant.name, table, test, label)] = share
    print()
    print("Nejslabší podíl, při kterém test zasazené pravidlo viděl. „ne“ = neviděl při žádném ze dvou zkoušených podílů (druhý podíl se volí podle první míry zásahu: slabší, když ji test skupiny viděl, jinak silnější); „už bez zásahu“ = sada v míře vybočuje i v nezměněném textu, takže kontrola o ní nic neříká.\n")
    print("| zasazené pravidlo | míra | " + " | ".join(f"{name}: {label}" for name in TESTS.values() for label in sets) + " |")
    print("|---|---|" + "---|" * (len(TESTS) * len(sets)))
    for plant in PLANTS:
        for table in plant.tables:
            found = [weakest[(plant.name, table, test, label)] for test in TESTS for label in sets]
            print(f"| {plant.name} | {TABLE_NAMES[table]} | " + " | ".join("ne" if share is None else "už bez zásahu" if share == ALREADY else czech(share, 2) for share in found) + " |")
    print()


def report_plant(plant: Plant, number: int, label: str, pairs: tuple[Pair, ...], texts: dict[tuple[str, str], list[Line]], measured: dict[tuple[str, str], Measured]) -> dict[tuple[str, str], float | str | None]:
    """
    Plant the rule at the middle share, then at the weaker one when the first table of the plant saw it and at
    the stronger one when it did not; print a row for every share and table. Returns for every table of the
    plant and each of the two tests the weakest share it saw the rule at: None when at none, ALREADY when the
    set stands out in the table before anything is planted.
    """
    weak, middle, strong = PAGE_SHARES if plant.unit == "pages" else SHARES
    found = {middle: planted_groups(plant, middle, number, pairs, texts, measured)}
    other = weak if saw(found[middle].rows[(plant.tables[0], "planted")]) else strong
    found[other] = planted_groups(plant, other, number, pairs, texts, measured)
    weakest: dict[tuple[str, str], float | str | None] = {}
    for table in plant.tables:
        for test in TESTS:
            seen_at = [share for share, control in found.items() if saw(control.rows[(table, f"planted{test}")])]
            weakest[(table, test)] = ALREADY if saw(found[middle].rows[(table, f"plain{test}")]) else min(seen_at, default=None)

    to_deal = [share for (_, test), share in weakest.items() if test == "" and isinstance(share, float)]
    if plant.ordered and to_deal:
        add_dealt_words(found[min(to_deal)], plant, number, pairs)

    for share, control in sorted(found.items()):
        for table in plant.tables:
            cells = [told_groups(control.rows[(table, state)]) for state in ("plain", "planted")]
            cells.append("nezávisí" if table in ORDER_FREE else told_groups(control.rows[(table, "dealt")]) if (table, "dealt") in control.rows else "–")
            cells += [told_differences(control.rows[(table, state)]) for state in ("plain apart", "planted apart")]
            print(f"| {plant.name} | {TABLE_NAMES[table]} | {label} | {czech(share, 2)} | " + " | ".join(cells) + f" | {statistics.median(control.changes):.0f} |")
    return weakest


def planted_groups(plant: Plant, share: float, number: int, pairs: tuple[Pair, ...], texts: dict[tuple[str, str], list[Line]], measured: dict[tuple[str, str], Measured]) -> Control:
    """
    The group test of the set of pairs in every table of the plant, over the forms of the text of hand 1 that
    the controls are run on: on the text as it is and on the planted text, each also as a difference from
    hand 2.
    """
    control = Control()
    for stack in CONTROL_STACKS:
        planted, changed = plant_rules(texts[("ruka 1", stack)], plant, pairs, share, random.Random(f"{plant.name} {share} {number} {stack}"))
        control.changes.append(changed)
        control.planted[stack] = planted
        for state, text in (("plain", measured[("ruka 1", stack)]), ("planted", measure(planted, (plant.family,)))):
            for table in plant.tables:
                cell = Cell(table, table, False)
                control.rows[(table, state)].append(group_test(text.share_of(cell), text.places(pairs), len(text.glyphs), (9, number), DEALS // 10))
                control.rows[(table, f"{state} apart")].append(difference_test(text, measured[("ruka 2", stack)], cell, pairs, (10, number), DEALS // 10))

    return control


def add_dealt_words(control: Control, plant: Plant, number: int, pairs: tuple[Pair, ...]) -> None:
    for stack, planted in control.planted.items():
        text = measure(dealt_words(planted, random.Random(f"dealt {plant.name} {number} {stack}")), (plant.family,))
        for table in plant.tables:
            control.rows[(table, "dealt")].append(group_test(text.share_of(Cell(table, table, False)), text.places(pairs), len(text.glyphs), (9, number), DEALS // 10))


def saw(groups: list[Group | None]) -> bool:
    told = [group for group in groups if group is not None]
    return bool(told) and min(statistics.median(group.p_level for group in told), statistics.median(group.p_spread for group in told)) < SAW


def told_differences(groups: list[Group | None]) -> str:
    told = [group for group in groups if group is not None]
    if not told:
        return "bez čísla"

    return f"{signed(statistics.median(group.level for group in told))} ({told_p(statistics.median(group.p_level for group in told))})"


def told_groups(groups: list[Group | None]) -> str:
    told = [group for group in groups if group is not None]
    if not told:
        return "bez čísla"

    return f"{czech(statistics.median(group.level for group in told), 2)} ({told_p(statistics.median(group.p_level for group in told))} / {told_p(statistics.median(group.p_spread for group in told))})"


def plant_rules(lines: list[Line], plant: Plant, pairs: tuple[Pair, ...], share: float, dealer: random.Random) -> tuple[list[Line], int]:
    """
    The text with the rules of the pairs followed in a share of its units; returns it with the number of
    rewrites done.
    """
    rules: Rules = defaultdict(list)
    for first, second in pairs:
        rules[first].append(second)

    pages = sorted({line.page for line in lines})
    live_pages = {page for page in pages if dealer.random() < share}
    text = [[list(word) for word in line.words] for line in lines]
    changed = 0
    for number, line in enumerate(lines):
        live = line.page in live_pages if plant.unit == "pages" else line.opening and dealer.random() < share if plant.unit == "opening" else dealer.random() < share
        if not live:
            continue

        below = text[number + 1] if number + 1 < len(lines) and lines[number + 1].page == line.page else None
        changed += REWRITES[plant.rewrite](text[number], below, rules, dealer, plant.where)

    return [Line(line.page, line.paragraph, line.opening, [tuple(word) for word in words]) for line, words in zip(lines, text)], changed


def dealt_words(lines: list[Line], dealer: random.Random) -> list[Line]:
    words = [word for line in lines for word in line.words]
    dealer.shuffle(words)
    dealt = iter(words)
    return [Line(line.page, line.paragraph, line.opening, [next(dealt) for _ in line.words]) for line in lines]


def picked(words: list[list[str]], where: str) -> list[list[str]]:
    return words if where == "any" else words[:1] if where == "first" else words[-1:]


def seams(words: list[list[str]], where: str) -> list[int]:
    if len(words) < 2:
        return []

    return list(range(len(words) - 1)) if where == "any" else [0] if where == "first" else [len(words) - 2]


def followed(dealer: random.Random) -> bool:
    return dealer.random() < KEPT


def rewrite_inside(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for word in picked(words, where):
        for at in range(len(word) - 1):
            if word[at] in rules and followed(dealer):
                word[at + 1] = dealer.choice(rules[word[at]])
                changed += 1
    return changed


def rewrite_ending(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for word in picked(words, where):
        if len(word) > 1 and word[-2] in rules and followed(dealer):
            word[-1] = dealer.choice(rules[word[-2]])
            changed += 1
    return changed


def rewrite_beginning(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for word in picked(words, where):
        if len(word) > 1 and word[0] in rules and followed(dealer):
            word[1] = dealer.choice(rules[word[0]])
            changed += 1
    return changed


def rewrite_seam(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for at in seams(words, where):
        if words[at][-1] in rules and followed(dealer):
            words[at + 1][0] = dealer.choice(rules[words[at][-1]])
            changed += 1
    return changed


def rewrite_edges(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for word in picked(words, where):
        if len(word) > 1 and word[0] in rules and followed(dealer):
            word[-1] = dealer.choice(rules[word[0]])
            changed += 1
    return changed


def rewrite_firsts(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for at in seams(words, where):
        if words[at][0] in rules and followed(dealer):
            words[at + 1][0] = dealer.choice(rules[words[at][0]])
            changed += 1
    return changed


def rewrite_lasts(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    changed = 0
    for at in seams(words, where):
        if words[at][-1] in rules and followed(dealer):
            words[at + 1][-1] = dealer.choice(rules[words[at][-1]])
            changed += 1
    return changed


def rewrite_column(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    if below is None or words[0][0] not in rules or not followed(dealer):
        return 0

    below[0][0] = dealer.choice(rules[words[0][0]])
    return 1


def rewrite_line_edges(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    if len(words) < 2 or words[0][0] not in rules or not followed(dealer):
        return 0

    words[-1][-1] = dealer.choice(rules[words[0][0]])
    return 1


def rewrite_swap_start(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    return swap_at(picked(words, where), rules, dealer, lambda word: [0])


def rewrite_swap_end(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    return swap_at(picked(words, where), rules, dealer, lambda word: [len(word) - 1])


def rewrite_swap_anywhere(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    return swap_at(picked(words, where), rules, dealer, lambda word: list(range(len(word))))


def swap_at(words: list[list[str]], rules: Rules, dealer: random.Random, places: Callable[[list[str]], list[int]]) -> int:
    changed = 0
    for word in words:
        if len(word) < 2:
            continue

        for at in places(word):
            if word[at] in rules and followed(dealer):
                word[at] = dealer.choice(rules[word[at]])
                changed += 1
    return changed


def rewrite_twin_beside(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    twin, at = twin_of_a_word(words, rules, dealer)
    if twin is None:
        return 0

    words.insert(at + 1, twin)
    return 1


def rewrite_twin_below(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    twin, at = twin_of_a_word(words, rules, dealer)
    if twin is None or below is None:
        return 0

    below.insert(min(at, len(below)), twin)
    return 1


def twin_of_a_word(words: list[list[str]], rules: Rules, dealer: random.Random) -> tuple[list[str] | None, int]:
    """
    One word of the line with one of its glyphs rewritten by a rule, and the place of the word.
    """
    able = [(at, place) for at, word in enumerate(words) if len(word) > 1 for place, glyph in enumerate(word) if glyph in rules]
    if not able or not followed(dealer):
        return None, 0

    at, place = dealer.choice(able)
    twin = list(words[at])
    twin[place] = dealer.choice(rules[twin[place]])
    return twin, at


def rewrite_dress(words: list[list[str]], below: list[list[str]] | None, rules: Rules, dealer: random.Random, where: str) -> int:
    long = [word for word in words if len(word) >= LONG]
    if not long or not followed(dealer):
        return 0

    word = dealer.choice(long)
    first = dealer.choice(sorted(rules))
    second = dealer.choice(rules[first])
    word[:] = [first, *word[1:-2], *dealer.choice(((first, second), (second, first)))]
    return 1


REWRITES: dict[str, Rewrite] = {
    "inside": rewrite_inside,
    "ending": rewrite_ending,
    "beginning": rewrite_beginning,
    "seam": rewrite_seam,
    "edges": rewrite_edges,
    "firsts": rewrite_firsts,
    "lasts": rewrite_lasts,
    "column": rewrite_column,
    "line edges": rewrite_line_edges,
    "swap start": rewrite_swap_start,
    "swap end": rewrite_swap_end,
    "swap anywhere": rewrite_swap_anywhere,
    "twin beside": rewrite_twin_beside,
    "twin below": rewrite_twin_below,
    "dress": rewrite_dress,
}


def cells() -> tuple[Cell, ...]:
    out = []
    for kind in EVENTS:
        out += [Cell(f"{EVENT_NAMES[kind]}, {order}", kind, turned) for order, turned in (("ab", False), ("ba", True))]
    out += [Cell(name, table, False) for names in (SWAP_NAMES, TWIN_NAMES) for table, name in names.items()]
    out += [Cell(f"{name}, {order}", table, turned) for table, name in (("dress", "oblek: a + střed + a a b"), ("dress|middle", "oblek při stejném středu")) for order, turned in (("ab", False), ("ba", True))]
    for kind in PLACED:
        for place in (*PLACES, "pages"):
            out += [Cell(f"{EVENT_NAMES[kind]}; {PLACE_NAMES[place]}, {order}", f"{kind}@{place}", turned) for order, turned in (("ab", False), ("ba", True))]
    out += [Cell(f"dvojčata: tvar s b místo a; {PLACE_NAMES[place]}", f"balance@{place}", False) for place in PLACES]
    out.append(Cell(f"dvojčata: podíl tvarů; {PLACE_NAMES['pages']}", "balance@pages", False))
    return tuple(out)


def plants() -> tuple[Plant, ...]:
    out = []
    ordered = {"seam", "firsts", "lasts", "column", "line edges"}
    told = {"inside": "za a uvnitř slova piš b", "ending": "slovo s předposledním a ukonči -b", "beginning": "slovo na a- pokračuj znakem b", "seam": "po slově na -a začni další slovo b-", "edges": "slovo na a- ukonči -b", "firsts": "po slově na a- začni další b-", "lasts": "po slově na -a ukonči další -b", "column": "pod řádkem na a- začni řádek b-", "line edges": "řádek na a- ukonči -b"}
    for kind in EVENTS:
        out.append(Plant(f"{told[kind]}; v podílu řádků", kind, "lines", "any", (kind,), "events", kind in ordered))
    for kind in PLACED:
        out.append(Plant(f"{told[kind]}; jen u prvního slova, v podílu řádků", kind, "lines", "first", (f"{kind}@first",), "events", True))
        out.append(Plant(f"{told[kind]}; jen u posledního slova, v podílu řádků", kind, "lines", "last", (f"{kind}@last",), "events", True))
        out.append(Plant(f"{told[kind]}; v podílu prvních řádků odstavců", kind, "opening", "any", (f"{kind}@opening",), "events", True))
        out.append(Plant(f"{told[kind]}; v podílu stránek", kind, "pages", "any", (f"{kind}@pages",), "events", True))

    out += [
        Plant("a piš b kdekoli ve slově; v podílu řádků", "swap anywhere", "lines", "any", ("swap anywhere", "twins page", "twins line", "twins next"), "twins", True),
        Plant("koncové a piš b; v podílu řádků", "swap end", "lines", "any", ("swap end", "swap anywhere", "twins page", "twins line", "twins next"), "twins", True),
        Plant("počáteční a piš b; v podílu řádků", "swap start", "lines", "any", ("swap start", "swap anywhere", "twins page", "twins line", "twins next"), "twins", True),
        Plant("počáteční a piš b; jen první slovo, v podílu řádků", "swap start", "lines", "first", ("balance@first",), "twins", True),
        Plant("koncové a piš b; jen poslední slovo, v podílu řádků", "swap end", "lines", "last", ("balance@last",), "twins", True),
        Plant("a piš b kdekoli; v podílu prvních řádků odstavců", "swap anywhere", "opening", "any", ("balance@opening",), "twins", True),
        Plant("koncové a piš b; v podílu stránek", "swap end", "pages", "any", ("balance@pages",), "twins", True),
        Plant("za slovo s a napiš jeho dvojče s b; v podílu řádků", "twin beside", "lines", "any", ("twins line", "twins page"), "twins", True),
        Plant("pod slovo s a napiš jeho dvojče s b; v podílu řádků", "twin below", "lines", "any", ("twins next", "twins page"), "twins", True),
        Plant("slovo oblékni: a + střed + a a b; jedno v podílu řádků", "dress", "lines", "any", ("dress", "dress|middle"), "dress", False),
    ]
    return tuple(out)


def told_pair(pair: Pair) -> str:
    return f"`{pair[0]} {pair[1]}`"


def told_p(p: float) -> str:
    if p >= 0.001:
        return czech(p, 3)

    return f"{p:.1e}".replace(".", ",")


def signed(number: float) -> str:
    return f"{number:+.2f}".replace(".", ",")


def czech(number: float, places: int) -> str:
    return f"{number:.{places}f}".replace(".", ",")


@dataclass
class Measured:
    """
    The tables of one text over its common glyphs, with the ranks of every pair among like pairs kept once
    counted.
    """

    glyphs: list[str]
    counts: Counter
    similar: list[list[int]]
    tables: dict[str, numpy.ndarray]
    raw: dict[str, tuple[numpy.ndarray, numpy.ndarray]]
    words: int
    ranks: dict[str, tuple[numpy.ndarray, numpy.ndarray]] = field(default_factory=dict)

    def usable(self, pairs: tuple[Pair, ...]) -> list[Pair]:
        return [pair for pair in pairs if pair[0] in self.glyphs and pair[1] in self.glyphs]

    def places(self, pairs: tuple[Pair, ...]) -> list[tuple[int, int]]:
        return [(self.glyphs.index(first), self.glyphs.index(second)) for first, second in self.usable(pairs)]

    def share_of(self, cell: Cell) -> numpy.ndarray:
        share = self.ranked(cell.table)[0]
        return share.T if cell.turned else share

    def ranked(self, table: str) -> tuple[numpy.ndarray, numpy.ndarray]:
        """
        For every ordered pair with a number: the share of the like pairs under it (ties count half) and how
        many like pairs there are, itself among them. Like pairs: a glyph like the first with a glyph like the
        second.
        """
        if table in self.ranks:
            return self.ranks[table]

        values = self.tables[table].tolist()
        size = len(values)
        share = numpy.full((size, size), numpy.nan)
        among = numpy.zeros((size, size), dtype=int)
        for first in range(size):
            for second in range(size):
                own = values[first][second]
                if first == second or own != own:
                    continue

                like = [values[one][other] for one in self.similar[first] for other in self.similar[second] if one != other]
                like = [value for value in like if value == value]
                share[first, second] = (sum(1 for value in like if value < own) + sum(1 for value in like if value == own) / 2) / len(like)
                among[first, second] = len(like)

        self.ranks[table] = (share, among)
        return self.ranks[table]


@dataclass
class Kind:
    """
    One kind of word in a text: how many times it stands, how many of them first and last in a line and in
    the first line of a paragraph, and on which pages and rows.
    """

    total: int = 0
    first: int = 0
    last: int = 0
    opening: int = 0
    pages: Counter = field(default_factory=Counter)
    rows: Counter = field(default_factory=Counter)


@dataclass
class Control:
    """
    One plant at one strength: the group tests by (table, state of the text) over the forms of the text, the
    number of rewrites in every form and the planted texts.
    """

    rows: dict[tuple[str, str], list[Group | None]] = field(default_factory=lambda: defaultdict(list))
    changes: list[int] = field(default_factory=list)
    planted: dict[str, list[Line]] = field(default_factory=dict)


@dataclass(frozen=True)
class Group:
    pairs: int
    level: float
    centre: float
    p_level: float
    spread: float
    p_spread: float


@dataclass(frozen=True)
class Cell:
    """
    One measure of a pair: its Czech name, the table it reads and whether it reads it for the pair turned
    round (b before a).
    """

    name: str
    table: str
    turned: bool


@dataclass(frozen=True)
class Plant:
    name: str
    rewrite: str
    unit: str
    where: str
    tables: tuple[str, ...]
    family: str
    ordered: bool


@dataclass(frozen=True)
class Line:
    page: str
    paragraph: int
    opening: bool
    words: list[Word]


CELLS = cells()
PLANTS = plants()
FAMILIES_TRIED = len(SETS) * len(CELLS) * len(SAMPLES) * 2 + len(APART) * len(CELLS)
TABLE_NAMES = {cell.table: cell.name.removesuffix(", ab") for cell in CELLS if not cell.turned}


if __name__ == "__main__":
    main()
