"""
The step of the reading on the whole book: where else do seven of nine words in a row begin alike?

Question: is a line like f66r.51 a thing of that leaf, or does the running text of the book do it everywhere?
And is it made by the order of the words (a list, a row of numbers), or does it come out of the words of a
page dealt in any order?

Measure: windows of nine words in a row in the text of paragraphs of a page (lines one after another, the
window does not leave the page), and the same with the window kept inside one line. A window hits when seven
or more of its words begin with the same two signs under the table. Places are hits more than nine words
apart (the reader's rule).

Nulls, DEALS deals each: (1) the words of every page dealt anew among its places: no order of words is left,
so no list and no sentence; (2) the same, but a word goes only to a place that held a word with the same
first and last glyph (keeps the seam, the known tie between neighbours).

Six forms of the text (corpus.py layers), four tables. Nothing is merged except what a table says.
Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file>
"""

from __future__ import annotations

import numpy
import corpus
from lines import GLYPHS
from starts import TABLES
from starts import NEEDED
from starts import WINDOW
from starts import places
from starts import ids_of
from starts import PROPOSAL
from starts import starts_of
from collections import Counter
from collections import defaultdict
from starts import alike_in_windows

FORMS = (
    ("as written", ()),
    ("without noise and the letters of the line", ("noise", "letters")),
    ("cut carefully", ("noise", "letters", "careful")),
    ("cut loosely", ("noise", "letters", "loose")),
    ("cut into standing words", ("noise", "letters", "standing")),
    ("cut into buckets", ("noise", "letters", "bucket")),
)
DEALS = 300
SEED = 57
SECTIONS = {"H": "herbal", "B": "baths", "S": "recipes", "P": "pharmacy", "Z": "zodiac", "C": "cosmology", "A": "astronomy", "T": "text only"}
SHOWN = 14


def main() -> None:
    rng = numpy.random.default_rng(SEED)
    for name, layers in FORMS:
        text = read_text(layers, "P")
        print(f"=== form: {name}; {len(text.words)} words of paragraph text on {len(set(text.page))} pages")
        for table in TABLES:
            report(text, table, rng, with_nulls=(table == PROPOSAL))
        print()

    text = read_text((), "P")
    by_group(text, text.hand, "hand", rng)
    by_group(text, text.section, "kind of page", rng)
    by_page(text)
    examples(text)
    labels()


def report(text: Text, table: str, rng: numpy.random.Generator, with_nulls: bool) -> None:
    starts = starts_of(text.words, table)
    ids = ids_of(starts)
    start, count = Counter(s for s in starts if s is not None).most_common(1)[0]
    share = 100 * count / len(starts)

    hits = alike_in_windows(ids) >= NEEDED
    on_page = hits & text.inside_page
    in_line = hits & text.inside_line
    print(
        f"  {table:<34} commonest start {start.replace('.', ''):<4} {share:4.1f} % | windows on a page with {NEEDED}+ alike: {int(on_page.sum()):>4} "
        f"of {int(text.inside_page.sum())} ({len(places(on_page))} places) | inside one line: {int(in_line.sum()):>3} of {int(text.inside_line.sum())} ({len(places(in_line))} places)"
    )
    if not with_nulls:
        return

    nulls = (("words of the page dealt anew", text.page_group), ("dealt anew, first and last glyph of the place kept", text.seam_group))
    for null, groups in nulls:
        tallies = defaultdict(list)
        for _ in range(DEALS):
            dealt = alike_in_windows(deal_inside(ids, groups, rng)) >= NEEDED
            tallies["page windows"].append(int((dealt & text.inside_page).sum()))
            tallies["page places"].append(len(places(dealt & text.inside_page)))
            tallies["line windows"].append(int((dealt & text.inside_line).sum()))
            tallies["line places"].append(len(places(dealt & text.inside_line)))
        print(f"      null: {null}, {DEALS} deals")
        print(f"        windows on a page: {spread(tallies['page windows'])} (real {int(on_page.sum())}); places: {spread(tallies['page places'])} (real {len(places(on_page))})")
        print(f"        inside one line:   {spread(tallies['line windows'])} (real {int(in_line.sum())}); places: {spread(tallies['line places'])} (real {len(places(in_line))})")


def deal_inside(ids: numpy.ndarray, groups: numpy.ndarray, rng: numpy.random.Generator) -> numpy.ndarray:
    """
    The words dealt anew inside every group: the places of a group keep the words of the group in random order.
    """
    home = numpy.argsort(groups, kind="stable")
    drawn = numpy.lexsort((rng.random(len(ids)), groups))
    out = numpy.empty_like(ids)
    out[home] = ids[drawn]
    return out


def spread(values: list[int]) -> str:
    low, high = numpy.percentile(values, [2.5, 97.5])
    return f"mean {numpy.mean(values):.1f}, 95 % of deals {low:.0f} to {high:.0f}"


def by_group(text: Text, labels_of_words: list[str], name: str, rng: numpy.random.Generator) -> None:
    print(f"=== as written, the proposal's table, by {name} (null: words of the page dealt anew, {DEALS} deals)")
    starts = starts_of(text.words, PROPOSAL)
    ids = ids_of(starts)
    hits = (alike_in_windows(ids) >= NEEDED) & text.inside_page
    window_label = numpy.array(labels_of_words[: len(hits)])
    dealt_total: Counter = Counter()
    for _ in range(DEALS):
        dealt = (alike_in_windows(deal_inside(ids, text.page_group, rng)) >= NEEDED) & text.inside_page
        for label in set(labels_of_words):
            dealt_total[label] += int((dealt & (window_label == label)).sum())

    for label in sorted(set(labels_of_words)):
        chosen = window_label == label
        mine = [s for s, l in zip(starts, labels_of_words) if l == label]
        start, count = Counter(s for s in mine if s is not None).most_common(1)[0]
        print(
            f"  {SECTIONS.get(label, label):<10} {len(mine):>6} words, commonest start {start.replace('.', '')} {100 * count / len(mine):4.1f} %, "
            f"windows that hit {int((hits & chosen).sum()):>4} (dealt anew: mean {dealt_total[label] / DEALS:6.1f}), places {len(places(hits & chosen)):>3}"
        )
    print()


def by_page(text: Text) -> None:
    print("=== as written, the proposal's table: pages by lines like f66r.51")
    per_page: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for page, _, words in text.lines():
        if len(words) < WINDOW:
            continue
        per_page[page][0] += 1
        per_page[page][1] += line_hits(words)

    long_lines = sum(t[0] for t in per_page.values())
    hit_lines = sum(t[1] for t in per_page.values())
    with_hit = [page for page, t in per_page.items() if t[1]]
    print(f"  lines of nine words and more: {long_lines}; lines with {NEEDED} of nine in a row alike: {hit_lines} ({100 * hit_lines / long_lines:.1f} %), on {len(with_hit)} pages of {len(per_page)}")
    leaf = per_page["f66r"]
    print(f"  f66r: {leaf[0]} lines of nine and more, {leaf[1]} with a hit")
    ranked = sorted(per_page.items(), key=lambda pair: (-pair[1][1], pair[0]))
    print("  pages with the most such lines: " + ", ".join(f"{page} {t[1]} of {t[0]}" for page, t in ranked[:25]))
    more = sum(1 for _, t in ranked if t[1] > leaf[1])
    same = sum(1 for _, t in ranked if t[1] == leaf[1])
    print(f"  pages with more such lines than f66r: {more}; with as many: {same}")
    print()


def line_hits(words: list[str]) -> bool:
    ids = ids_of(starts_of(words, PROPOSAL))
    return bool((alike_in_windows(ids) >= NEEDED).any())


def examples(text: Text) -> None:
    print(f"=== as written, the proposal's table: lines with {NEEDED} of nine in a row alike, the first {SHOWN} of every kind of page")
    shown: Counter = Counter()
    for page, locus, words in text.lines():
        if len(words) < WINDOW or not line_hits(words):
            continue
        section = text.section_of[page]
        shown[section] += 1
        if shown[section] <= SHOWN:
            print(f"  {SECTIONS.get(section, section):<9} {page}.{locus:<4} hand {text.hand_of[page]}: " + " ".join(words))
    print("  all: " + ", ".join(f"{SECTIONS.get(s, s)} {n}" for s, n in shown.most_common()))
    print()


def labels() -> None:
    print("=== labels (the lists the book surely has): labels of a page in the order of the transliteration, the proposal's table")
    text = read_text((), "L")
    starts = starts_of(text.words, PROPOSAL)
    hits = (alike_in_windows(ids_of(starts)) >= NEEDED) & text.inside_page
    window_section = numpy.array(text.section[: len(hits)])
    for section in sorted(set(text.section)):
        chosen = window_section == section
        mine = [s for s, l in zip(starts, text.section) if l == section]
        start, count = Counter(s for s in mine if s is not None).most_common(1)[0]
        print(
            f"  {SECTIONS.get(section, section):<10} {len(mine):>5} label words, commonest start {start.replace('.', '')} {100 * count / len(mine):4.1f} %, "
            f"windows {int((text.inside_page[: len(hits)] & chosen).sum()):>5}, that hit {int((hits & chosen).sum()):>4}, places {len(places(hits & chosen)):>3}"
        )


def read_text(layers: tuple[str, ...], kind: str) -> Text:
    text = Text()
    for token in corpus.tokens():
        if token.kind != kind:
            continue
        for word in corpus.words_of(token, layers):
            text.add(token, "".join(word))

    text.close()
    return text


class Text:
    """
    The words of the book in reading order, each with its page, line, hand and kind of page.
    """

    def __init__(self) -> None:
        self.words: list[str] = []
        self.page: list[str] = []
        self.locus: list[str] = []
        self.hand: list[str] = []
        self.section: list[str] = []
        self.hand_of: dict[str, str] = {}
        self.section_of: dict[str, str] = {}

    def add(self, token: corpus.Token, word: str) -> None:
        self.words.append(word)
        self.page.append(token.page)
        self.locus.append(token.locus)
        self.hand.append(token.hand)
        self.section.append(token.picture)
        self.hand_of[token.page] = token.hand
        self.section_of[token.page] = token.picture

    def close(self) -> None:
        windows = max(len(self.words) - WINDOW + 1, 0)
        page_number = numbered(self.page)
        line_number = numbered([f"{page}.{locus}" for page, locus in zip(self.page, self.locus)])
        if (numpy.diff(page_number) < 0).any() or (numpy.diff(line_number) < 0).any():
            raise ValueError("pages or lines of the corpus do not run in one piece")

        self.page_group = page_number
        self.inside_page = page_number[:windows] == page_number[WINDOW - 1 :]
        self.inside_line = line_number[:windows] == line_number[WINDOW - 1 :]
        seams = [edges(word) for word in self.words]
        self.seam_group = numbered([f"{page}|{first}|{last}" for page, (first, last) in zip(self.page, seams)])

    def lines(self) -> list[tuple[str, str, list[str]]]:
        out: dict[tuple[str, str], list[str]] = {}
        for word, page, locus in zip(self.words, self.page, self.locus):
            out.setdefault((page, locus), []).append(word)
        return [(page, locus, words) for (page, locus), words in out.items()]


def numbered(names: list[str]) -> numpy.ndarray:
    known: dict[str, int] = {}
    return numpy.array([known.setdefault(name, len(known)) for name in names], dtype=numpy.int64)


def edges(word: str) -> tuple[str, str]:
    glyphs = GLYPHS.findall(word)
    return glyphs[0], glyphs[-1]


if __name__ == "__main__":
    main()
