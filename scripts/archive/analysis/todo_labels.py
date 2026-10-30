"""
Deferred questions about the labels at the drawings, one function per question.

Labels of one drawing are taken from the transliteration: a group is a run of label loci not broken by
another locus; in the circles (zodiac, astronomy, cosmology) a locus starting with @ opens a new group (a
ring), in the baths and the pharma pages a comment line does (a pool, a row of plant parts). The nearest
label on the scan comes from labels/<page>.json. A label counts by its first word of MINIMUM glyphs or more.

series        1. Do the labels of one group share prefix, core, first glyph of the core or ending more often
                 than labels dealt at random inside the section, and inside the page? Also for neighbours in
                 the transliteration and nearest labels on the scan. Planted: a share of groups given one core.
fashion       2. Own page against the other pages of the sheet: label words against words that are not
                 labels of the page but have the same core and ending, or the same ending and a similar
                 count. Null: the label drawn at random from itself and its controls; text shuffled inside
                 the sheet; planted: controls boosted on their own page.
merged        3. The same with the beginning cut off (and a line letter before o/qo), and how many rare
                 labels turn into a common word of the text when cut.
position      4. Share of occurrences of label words at line start, line end and in the first line of a
                 paragraph, against non-label words of the same count, and of the same count and shape.
neighbours    5. Do labels next to each other at a drawing stand within two lines of each other in the
                 text more often than pairs of labels from different pages, or other pairs of the page?
pairs         6. qokal dar, qokal dal, daiin chey qo-, shedy qokaiin: counts against words shuffled in the
                 page, in the line, and in the page with the first and last glyph of every place kept
                 (order_beyond_seam.seam_shuffle). All pairs of the book and period texts for scale.
kinds         7. Does a word used as a label more than once stand at the same kind of thing more often than
                 with the kinds dealt at random (everywhere, inside the section, inside the page)?
beside        The f82v cases: how many labels have all their own-page lines beside their figure by chance.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/todo_labels.py
"""

from __future__ import annotations

import sys
import json
import math
import numpy
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from label_pages import read
from word_parts import split
from lm_gain import read_text
from collections import Counter
from q_marker import PAGE_HEADER
from dataclasses import dataclass
from itertools import combinations
from collections import defaultdict
from order_beyond_seam import seam_shuffle

MINIMUM = 2
MINIMUM_TEXT = 40
PERMUTATIONS = 1000
SIZE = 10_000
SECTIONS = {"B": "lázně", "Z": "zodiak", "P": "farmacie", "A": "astronomie", "C": "kosmologie"}
MERGE = {"t": "k", "f": "p", "sh": "ch", "cth": "ckh", "cfh": "cph"}
COARSE = {"Ln": "postava", "Lz": "postava", "Lt": "voda", "Ls": "hvězda", "Lf": "kus rostliny", "Lc": "nádoba", "Lp": "rostlina", "La": "diagram"}
NAMED = ("dshedy", "lol", "sary", "okary", "opchor", "ykeedy", "ytedy", "ykedy", "sal", "daiin")
TARGETS = (("qokal", "dar"), ("qokal", "dal"), ("daiin", "chey"), ("daiin", "chey", "qo*"), ("shedy", "qokaiin"), ("qokain", "shedy"))

Word = tuple[str, ...]


@dataclass
class Label:
    page: str
    section: str
    locus: str
    kind: str
    words: list[Word]
    group: int
    centre: tuple[float, float] | None

    @property
    def word(self) -> Word:
        return self.words[0]


@dataclass
class TextLine:
    locus: str
    words: list[Word]
    opening: bool


@dataclass
class Book:
    pages: dict
    labels: list[Label]
    text: dict[str, list[TextLine]]


def main() -> None:
    wanted = sys.argv[1:] or ["series", "fashion", "merged", "position", "neighbours", "pairs", "kinds", "beside"]
    book = load()
    for name in wanted:
        print(f"\n=== {name}")
        globals()[name](book, random.Random(len(name) * 101))


def load() -> Book:
    pages = read()
    marks = markers()
    labels = []
    text = {}
    for page in pages.values():
        located = Path(f"labels/{page.name}.json")
        boxes = {entry["n"]: entry["boxes"][0] for entry in json.loads(located.read_text())["labels"] if entry["boxes"]} if located.exists() else {}
        group, previous, number = -1, False, 0
        for line in page.lines:
            is_label = line.kind.startswith("L")
            if is_label and line.words:
                number += 1
                marker, comment, _ = marks[line.locus]
                if not previous or (marker in "@*" if page.section in "ZAC" else comment):
                    group += 1
                words = [w for w in line.words if len(w) >= MINIMUM]
                box = boxes.get(number)
                if words:
                    labels.append(Label(page.name, page.section, line.locus, line.kind, words, group, ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2) if box else None))
            previous = is_label
        text[page.name] = [TextLine(line.locus, line.words, marks[line.locus][2]) for line in page.lines if line.kind.startswith("P") and line.words]
    return Book(pages, labels, text)


def markers() -> dict[str, tuple[str, bool, bool]]:
    """
    Locus -> (unit marker, a comment line stands right before it, the locus opens a paragraph).
    """
    out = {}
    comment = False
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        if PAGE_HEADER.match(raw):
            comment = False
        elif raw.startswith("#"):
            comment = True
        else:
            locus = LOCUS.match(raw)
            if locus:
                out[f"{locus.group(1)}.{locus.group(2)}"] = (locus.group(3), comment, "<%>" in locus.group(6))
                comment = False
    return out


def name(word: Word) -> str:
    return "".join(word)


def merged_core(word: Word) -> Word:
    return tuple(MERGE.get(g, g) for g in split(word)[1])


def bare(word: Word) -> Word:
    """
    Core and ending; a line letter (d, y, s) standing before o or qo goes as well.
    """
    prefix, core, ending = split(word)
    rest = core + ending
    if prefix in (("d",), ("y",), ("s",)) and rest[:1] in (("o",), ("q",)):
        _, core, ending = split(rest)
        rest = core + ending
    return rest


FEATURES = {
    "začátek": lambda w: split(w)[0],
    "jádro": lambda w: split(w)[1],
    "jádro k=t": merged_core,
    "první znak jádra": lambda w: split(w)[1][:1],
    "první znak jádra k=t": lambda w: merged_core(w)[:1],
    "koncovka": lambda w: split(w)[2],
    "celé slovo": lambda w: w,
}


def series(book: Book, rng: random.Random) -> None:
    generator = numpy.random.default_rng(rng.randrange(10**9))
    print("  share of label pairs with the same part, %: observed | labels dealt inside the section (p) | inside the page (p)")
    for section, title in SECTIONS.items():
        labels = [l for l in book.labels if l.section == section]
        codes = {}
        for feature, function in FEATURES.items():
            index = {}
            codes[feature] = numpy.array([index.setdefault(function(l.word), len(index)) for l in labels])
        groups = defaultdict(list)
        pages = defaultdict(list)
        for i, label in enumerate(labels):
            groups[label.page, label.group].append(i)
            pages[label.page].append(i)
        sets = {
            "same page": [pair for members in pages.values() for pair in combinations(members, 2)],
            "same group": [pair for members in groups.values() for pair in combinations(members, 2)],
            "neighbours in transliteration": [pair for members in groups.values() for pair in zip(members, members[1:])],
            "nearest on the scan": nearest(labels, pages),
        }
        sizes = sorted(len(m) for m in groups.values())
        print(f"\n  {title}: {len(labels)} labels on {len(pages)} pages, {len(groups)} groups ({sum(1 for s in sizes if s > 1)} with two or more labels, largest {sizes[-1]})")
        nulls = {}
        for which in ("section", "page"):
            orders = []
            for _ in range(PERMUTATIONS):
                order = generator.permutation(len(labels))
                if which == "page":
                    order = numpy.arange(len(labels))
                    for members in pages.values():
                        order[members] = generator.permutation(members)
                orders.append(order)
            nulls[which] = orders
        for title_pairs, pairs in sets.items():
            if len(pairs) < 5:
                continue
            pairs = numpy.array(pairs)
            cells = []
            for feature in FEATURES:
                values = codes[feature]
                observed = shared(values, pairs)
                cell = f"{feature:<21}{observed:5.1%}"
                for which in ("section", "page"):
                    if which == "page" and title_pairs == "same page":
                        continue
                    null = [shared(values[order], pairs) for order in nulls[which]]
                    cell += f" | {statistics.fmean(null):5.1%} (p {sum(n >= observed for n in null) / len(null):.3f})"
                cells.append(cell)
            print(f"    {title_pairs} ({len(pairs)} pairs)\n      " + "\n      ".join(cells))
        pairs = numpy.array(sets["same group"])
        if len(pairs) < 5:
            continue
        for which in ("section", "page"):
            null = sorted(shared(codes["jádro"][order], pairs) for order in nulls[which])
            limit = null[int(0.95 * len(null))]
            powers = []
            for share in (0.1, 0.25, 0.5):
                found = 0
                for order in nulls[which][:300]:
                    values = codes["jádro"][order].copy()
                    for members in groups.values():
                        if len(members) > 1 and generator.random() < share:
                            values[members] = values[members[0]]
                    found += shared(values, pairs) > limit
                powers.append(f"{share:.0%} of groups -> found {found / 300:.0%}")
            print(f"    planted (labels dealt inside the {which}, then a share of groups given one core): " + "; ".join(powers))


def shared(values: numpy.ndarray, pairs: numpy.ndarray) -> float:
    return float((values[pairs[:, 0]] == values[pairs[:, 1]]).mean())


def nearest(labels: list[Label], pages: dict[str, list[int]]) -> list[tuple[int, int]]:
    out = set()
    for members in pages.values():
        placed = [i for i in members if labels[i].centre]
        for i in placed:
            others = [j for j in placed if j != i]
            if others:
                j = min(others, key=lambda j: math.dist(labels[i].centre, labels[j].centre))
                out.add((min(i, j), max(i, j)))
    return sorted(out)


def sheet_view(book: Book, key, rng: random.Random | None = None) -> dict[str, tuple[Counter, Counter, float]]:
    """
    Page -> (counts on the page, counts on the other pages of the sheet, share of the sheet's text on the page).
    With rng the words are first shuffled among the pages of the sheet.
    """
    sheets = defaultdict(list)
    for page in book.pages.values():
        words = [key(w) for line in book.text[page.name] for w in line.words]
        if len(words) >= MINIMUM_TEXT:
            sheets[page.sheet].append((page.name, words))
    out = {}
    for members in sheets.values():
        if len(members) < 2:
            continue
        if rng:
            pool = [w for _, words in members for w in words]
            rng.shuffle(pool)
            cut = 0
            shuffled = []
            for page, words in members:
                shuffled.append((page, pool[cut : cut + len(words)]))
                cut += len(words)
            members = shuffled
        counts = {page: Counter(words) for page, words in members}
        total = sum(len(words) for _, words in members)
        for page, words in members:
            mates = Counter()
            for other, count in counts.items():
                if other != page:
                    mates.update(count)
            out[page] = (counts[page], mates, len(words) / total)
    return out


def slots(book: Book, view: dict, chosen: list[Label], key, mode: str) -> tuple[list, int]:
    """
    For every label word of a page: (own count, expected own count, share) of the word and of its controls.
    Controls are never labels of that page. Returns the slots and the number of label words absent from the sheet.
    """
    on_page = defaultdict(set)
    for label in book.labels:
        on_page[label.page].update(key(w) for w in label.words)
    wanted = defaultdict(set)
    for label in chosen:
        wanted[label.page].update(label.words)
    out = []
    absent = 0
    for page, words in wanted.items():
        if page not in view:
            continue
        own, mates, share = view[page]
        candidates = [k for k in set(own) | set(mates) if k not in on_page[page]]
        totals = {k: own[k] + mates[k] for k in candidates}
        for k in sorted({key(w) for w in words}):
            total = own[k] + mates[k]
            if not total:
                absent += 1
                continue
            near = [c for c in candidates if total / 1.5 <= totals[c] <= total * 1.5]
            if mode == "count":
                controls = near
            elif mode == "core and ending":
                controls = [c for c in candidates if split(c)[1:] == split(k)[1:]]
            else:
                controls = [c for c in near if split(c)[2] == split(k)[2] and split(c)[1] != split(k)[1]]
            out.append(((own[k], total * share, share), [(own[c], totals[c] * share, share) for c in controls]))
    return out, absent


def ratio(cells: list[tuple[float, float, float]]) -> float:
    expected = sum(c[1] for c in cells)
    return sum(c[0] for c in cells) / expected if expected else float("nan")


def excess(found: list, rng: random.Random) -> str:
    """
    Own-page ratio of the labels, of their controls, p of the label being one draw among itself and its
    controls, and how often a control boosted on its own page (x 1.25, x 1.5) would be found.
    """
    generator = numpy.random.default_rng(rng.randrange(10**9))
    found = [s for s in found if s[1]]
    if len(found) < 8:
        return f"{len(found)} words with controls: too few"
    observed = ratio([s[0] for s in found])
    control = sum(statistics.fmean(c[0] for c in s[1]) for s in found) / sum(statistics.fmean(c[1] for c in s[1]) for s in found)
    draws = sorted(ratio([rng.choice([s[0]] + s[1]) for s in found]) for _ in range(PERMUTATIONS))
    limit = draws[int(0.95 * len(draws))]
    powers = []
    for boost in (1.25, 1.5):
        hits = 0
        for _ in range(300):
            cells = []
            for s in found:
                own, expected, share = rng.choice(s[1])
                extra = int(generator.poisson((boost - 1) * expected))
                cells.append((own + extra, expected + extra * share, share))
            hits += ratio(cells) > limit
        powers.append(f"x{boost} found {hits / 300:.0%}")
    return f"{len(found):3d} words | labels {observed:.2f} | controls {control:.2f} | p {sum(d >= observed for d in draws) / len(draws):.3f} | null 5-95 % {draws[int(0.05 * len(draws))]:.2f}-{limit:.2f} | planted: {', '.join(powers)}"


def subsets(book: Book) -> dict[str, list[Label]]:
    return {
        "lázně, postavy (Ln)": [l for l in book.labels if l.kind == "Ln"],
        "lázně, voda (Lt)": [l for l in book.labels if l.kind == "Lt"],
        "lázně, vše": [l for l in book.labels if l.section == "B"],
        "farmacie": [l for l in book.labels if l.section == "P"],
        "zodiak, astronomie, kosmologie": [l for l in book.labels if l.section in "ZAC"],
        "všechny": list(book.labels),
    }


def fashion(book: Book, rng: random.Random) -> None:
    view = sheet_view(book, lambda w: w)
    shuffled = [sheet_view(book, lambda w: w, rng) for _ in range(20)]
    print("  own page / expected from the whole sheet (1 = no excess on the own page)")
    for title, chosen in subsets(book).items():
        print(f"\n  {title}")
        for mode in ("core and ending", "ending and count", "count"):
            found, absent = slots(book, view, chosen, lambda w: w, mode)
            print(f"    controls: same {mode:<17} {excess(found, rng)}   (label words not on the sheet at all: {absent})")
        mixed = [ratio([s[0] for s in slots(book, v, chosen, lambda w: w, "count")[0]]) for v in shuffled]
        print(f"    text shuffled inside the sheet: labels {statistics.fmean(mixed):.2f} (sd {statistics.pstdev(mixed):.2f})")


def merged(book: Book, rng: random.Random) -> None:
    print("  own page / expected from the whole sheet; controls: words or stems that are not labels of the page")
    for title, chosen in subsets(book).items():
        print(f"\n  {title}")
        for form, key in (("word as written", lambda w: w), ("beginning cut off", bare)):
            view = sheet_view(book, key)
            mixed = [ratio([s[0] for s in slots(book, sheet_view(book, key, rng), chosen, key, "count")[0]]) for _ in range(10)]
            for mode in ("count", "ending and count"):
                found, absent = slots(book, view, chosen, key, mode)
                print(f"    {form:<18} controls: same {mode:<17} {excess(found, rng)}   (absent from the sheet: {absent}; text shuffled inside the sheet: {statistics.fmean(mixed):.2f})")

    words = Counter(w for lines in book.text.values() for line in lines for w in line.words)
    stems = Counter()
    for w, c in words.items():
        stems[bare(w)] += c
    top_words = {w for w, _ in words.most_common(100)}
    top_stems = {s for s, _ in stems.most_common(100)}
    every = {w for l in book.labels for w in l.words}
    print(f"\n  how many labels become a common word when the beginning is cut (whole paragraph text: {sum(words.values())} words, {len(words)} types, {len(stems)} stems)")
    print(f"    {'':<32}{'labels':>7}{'in text':>9}{'top 100':>9}{'stem in text':>14}{'stem top 100':>14} | of the rare ones (word at most twice in text): n, stem top 100, median stem count")
    rows = {title: [l.word for l in book.labels if l.section == s] for s, title in SECTIONS.items()}
    rows["text words that are no labels, by type"] = [w for w in words if w not in every]
    for title, chosen in rows.items():
        rare = [w for w in chosen if words[w] <= 2]
        n = len(chosen)
        print(f"    {title:<32}{n:>7}{sum(words[w] > 0 for w in chosen) / n:>9.0%}{sum(w in top_words for w in chosen) / n:>9.0%}{sum(stems[bare(w)] > 0 for w in chosen) / n:>14.0%}{sum(bare(w) in top_stems for w in chosen) / n:>14.0%} | {len(rare)}, {sum(bare(w) in top_stems for w in rare) / len(rare):.0%}, {statistics.median(stems[bare(w)] for w in rare):.0f}")
    print("    rare text words that are no labels, matched to the rare labels of each section by having the same beginning:")
    plain = defaultdict(list)
    for w in words:
        if w not in every and words[w] <= 2:
            plain[split(w)[0]].append(w)
    for s, title in SECTIONS.items():
        rare = [l.word for l in book.labels if l.section == s and words[l.word] <= 2]
        observed = sum(bare(w) in top_stems for w in rare) / len(rare)
        null = [sum(bare(rng.choice(plain[split(w)[0]])) in top_stems for w in rare) / len(rare) for _ in range(PERMUTATIONS)]
        print(f"      {title:<12} stem top 100: labels {observed:.0%}, matched text words {statistics.fmean(null):.0%} (p labels >= {sum(x >= observed for x in null) / len(null):.3f}, p labels <= {sum(x <= observed for x in null) / len(null):.3f})")


def places(book: Book, hand: str, rng: random.Random | None = None) -> dict[Word, list[int]]:
    """
    Word -> [occurrences, first in line, last in line, in the first line of a paragraph] in lines of 2+ words.
    With rng the words are shuffled inside every page first.
    """
    out = defaultdict(lambda: [0, 0, 0, 0])
    for page in book.pages.values():
        if page.hand != hand:
            continue
        lines = [line for line in book.text[page.name] if len(line.words) >= 2]
        pool = [w for line in lines for w in line.words]
        if rng:
            rng.shuffle(pool)
        cut = 0
        for line in lines:
            words = pool[cut : cut + len(line.words)]
            cut += len(words)
            for i, w in enumerate(words):
                cell = out[w]
                cell[0] += 1
                cell[1] += i == 0
                cell[2] += i == len(words) - 1
                cell[3] += line.opening
    return out


def position(book: Book, rng: random.Random) -> None:
    every = {w for l in book.labels for w in l.words}
    tables = {hand: places(book, hand) for hand in "123"}
    mixed = {hand: places(book, hand, rng) for hand in "123"}
    sets = {"lázně": "B", "farmacie": "P", "zodiak, astronomie, kosmologie": "ZAC"}
    print("  share of occurrences, %: labels | non-label words of the same count (p labels >=) | of the same count, beginning and ending (p)")
    print("  pooled = all occurrences together; by type = mean over word types")
    for title, sections in sets.items():
        types = {w for l in book.labels if l.section in sections for w in l.words}
        for hand in "123":
            if (title, hand) in (("lázně", "1"), ("farmacie", "2"), ("farmacie", "3")):
                continue
            print(f"\n  labels of {title} in the text of hand {hand}")
            for shaped in (False, True):
                compare(types, tables[hand], every, rng, shaped)
            print("    words shuffled inside the page:")
            compare(types, mixed[hand], every, rng, False)

    whole = defaultdict(lambda: [0, 0, 0, 0])
    for table in (places(book, hand) for hand in "12345"):
        for w, cell in table.items():
            for i in range(4):
                whole[w][i] += cell[i]
    total = [sum(cell[i] for cell in whole.values()) for i in range(4)]
    print(f"\n  named words in the whole text (all words: first {total[1] / total[0]:.1%}, last {total[2] / total[0]:.1%}, first line of paragraph {total[3] / total[0]:.1%})")
    for word in NAMED:
        n, first, last, opening = whole[tuple(GLYPHS.findall(word))]
        print(f"    {word:<8} {n:4d}x: first in line {first:3d}, last in line {last:3d}, in the first line of a paragraph {opening:3d}")


def compare(types: set[Word], table: dict, every: set[Word], rng: random.Random, shaped: bool) -> None:
    by_count = defaultdict(list)
    for w, cell in table.items():
        if w not in every:
            by_count[cell[0]].append(w)
    used = []
    for w in sorted(types):
        if w not in table:
            continue
        count = table[w][0]
        for width in (1.25, 2.0):
            candidates = [c for k in range(math.floor(count / width), math.ceil(count * width) + 1) for c in by_count.get(k, []) if not shaped or (split(c)[0], split(c)[2]) == (split(w)[0], split(w)[2])]
            if candidates:
                break
        if candidates:
            used.append((w, candidates))
    if len(used) < 10:
        print(f"    {'same shape' if shaped else 'same count'}: {len(used)} label words with controls, too few")
        return
    observed = measures([table[w] for w, _ in used])
    draws = [measures([table[rng.choice(c)] for _, c in used]) for _ in range(PERMUTATIONS)]
    cells = []
    for i, title in enumerate(("first pooled", "first by type", "last pooled", "last by type", "opening pooled", "opening by type")):
        null = sorted(d[i] for d in draws)
        cells.append(f"{title} {observed[i]:5.1%} | {statistics.fmean(null):5.1%} (p {sum(x >= observed[i] for x in null) / len(null):.3f}, null sd {statistics.pstdev(null):.1%})")
    print(f"    {'same count and shape' if shaped else 'same count'}: {len(used)} label words, {sum(table[w][0] for w, _ in used)} occurrences\n      " + "\n      ".join(cells))


def measures(cells: list[list[int]]) -> list[float]:
    total = sum(c[0] for c in cells)
    out = []
    for i in (1, 2, 3):
        out.append(sum(c[i] for c in cells) / total)
        out.append(statistics.fmean(c[i] / c[0] for c in cells))
    return out


def line_index(book: Book, rng: random.Random | None = None) -> dict[Word, dict[str, set[int]]]:
    out = defaultdict(lambda: defaultdict(set))
    for page, lines in book.text.items():
        pool = [w for line in lines for w in line.words]
        if rng:
            rng.shuffle(pool)
        cut = 0
        for number, line in enumerate(lines):
            for w in pool[cut : cut + len(line.words)]:
                out[w][page].add(number)
            cut += len(line.words)
    return out


def close(index: dict, a: Word, b: Word) -> tuple[int, int]:
    """
    Number of lines holding both words, and number of line pairs at most two lines apart on one page.
    """
    same = near = 0
    if a in index and b in index:
        for page, lines in index[a].items():
            other = index[b].get(page, ())
            for x in lines:
                for y in other:
                    same += x == y
                    near += abs(x - y) <= 2
    return same, near


def neighbours(book: Book, rng: random.Random) -> None:
    index = line_index(book)
    shuffled = [line_index(book, rng) for _ in range(10)]
    print("  share of label pairs whose two words stand somewhere in the text in one line | within two lines; mean number of such places")
    for sections, title in (("B", "lázně"), ("P", "farmacie"), ("Z", "zodiak"), ("AC", "astronomie, kosmologie")):
        labels = [l for l in book.labels if l.section in sections]
        groups = defaultdict(list)
        pages = defaultdict(list)
        for i, label in enumerate(labels):
            groups[label.page, label.group].append(i)
            pages[label.page].append(i)
        adjacent = {pair for members in groups.values() for pair in zip(members, members[1:])}
        beside = set(nearest(labels, pages))
        for kind, chosen in (("neighbours in transliteration", adjacent), ("nearest on the scan", beside)):
            chosen = sorted((a, b) for a, b in chosen if labels[a].word != labels[b].word)
            if len(chosen) < 10:
                continue
            observed = together(index, labels, chosen)
            same_page = [(a, b) for members in pages.values() for a, b in combinations(members, 2) if (a, b) not in adjacent and (a, b) not in beside and labels[a].word != labels[b].word]
            nulls = {"pairs from different pages": [], "other pairs of the same page": []}
            everything = list(range(len(labels)))
            cache = {}
            for _ in range(PERMUTATIONS):
                sample = []
                while len(sample) < len(chosen):
                    a, b = rng.sample(everything, 2)
                    if labels[a].page != labels[b].page and labels[a].word != labels[b].word:
                        sample.append((a, b))
                nulls["pairs from different pages"].append(together(index, labels, sample, cache))
                if len(same_page) >= len(chosen):
                    nulls["other pairs of the same page"].append(together(index, labels, rng.sample(same_page, len(chosen)), cache))
            print(f"\n  {title}, {kind}: {len(chosen)} pairs: one line {observed[0]:.1%} | within two lines {observed[1]:.1%} | places per pair {observed[2]:.2f}")
            for which, null in nulls.items():
                if null:
                    print(f"    {which:<30} one line {statistics.fmean(n[0] for n in null):.1%} (p {sum(n[0] >= observed[0] for n in null) / len(null):.3f}) | within two lines {statistics.fmean(n[1] for n in null):.1%} (p {sum(n[1] >= observed[1] for n in null) / len(null):.3f}) | places {statistics.fmean(n[2] for n in null):.2f} (p {sum(n[2] >= observed[2] for n in null) / len(null):.3f})")
            mixed = [together(i, labels, chosen) for i in shuffled]
            print(f"    text shuffled inside the page:  one line {statistics.fmean(m[0] for m in mixed):.1%} | within two lines {statistics.fmean(m[1] for m in mixed):.1%} | places {statistics.fmean(m[2] for m in mixed):.2f}")
            for which, null in nulls.items():
                if not null:
                    continue
                limit = sorted(n[1] for n in null)[int(0.95 * len(null))]
                powers = []
                for share in (0.05, 0.1, 0.2):
                    hits = sum(min(1.0, n[1] + (1 - n[1]) * numpy.random.default_rng(rng.randrange(10**9)).binomial(len(chosen), share) / len(chosen)) > limit for n in null[:300])
                    powers.append(f"{share:.0%} of pairs -> found {hits / 300:.0%}")
                print(f"    planted on {which} (a share of the pairs written once side by side in the text): " + "; ".join(powers))


def together(index: dict, labels: list[Label], pairs: list[tuple[int, int]], cache: dict | None = None) -> tuple[float, float, float]:
    same = near = places = 0
    for a, b in pairs:
        key = (labels[a].word, labels[b].word)
        if cache is not None and key in cache:
            s, n = cache[key]
        else:
            s, n = close(index, *key)
            if cache is not None:
                cache[key] = s, n
        same += s > 0
        near += n > 0
        places += n
    return same / len(pairs), near / len(pairs), places / len(pairs)


def tally(pages: list[tuple[str, list[list[Word]]]], names: dict[Word, str]) -> dict[tuple[tuple[str, ...], str], int]:
    heads = {target[0] for target in TARGETS}
    out = Counter()
    for section, lines in pages:
        for line in lines:
            words = [names[w] for w in line]
            for i, word in enumerate(words[:-1]):
                if word not in heads:
                    continue
                for target in TARGETS:
                    if len(target) <= len(words) - i and all(words[i + j].startswith(t[:-1]) if t.endswith("*") else words[i + j] == t for j, t in enumerate(target)):
                        out[target, "book"] += 1
                        if section == "B":
                            out[target, "B"] += 1
    return out


def pairs(book: Book, rng: random.Random) -> None:
    written = [(book.pages[page].section, [line.words for line in lines]) for page, lines in book.text.items() if lines]
    names = {w: name(w) for _, lines in written for line in lines for w in line}
    observed = tally(written, names)
    singles = Counter(names[w] for _, lines in written for line in lines for w in line)
    singles_b = Counter(names[w] for s, lines in written if s == "B" for line in lines for w in line)
    print("  counts of single words, book / lázně: " + ", ".join(f"{w} {singles[w]} / {singles_b[w]}" for w in ("qokal", "dar", "dal", "daiin", "chey", "shedy", "qokaiin", "qokain")))
    shuffles = {
        "words shuffled in the page": lambda lines: deal(lines, rng),
        "words shuffled in the line": lambda lines: [rng.sample(line, len(line)) for line in lines],
        "page shuffle keeping first and last glyph of every place": lambda lines: seam_shuffle([lines], rng)[0],
    }
    rounds = 200
    results = {}
    expected_pairs = Counter()
    fake = []
    for title, shuffle in shuffles.items():
        counts = []
        for number in range(rounds):
            mixed = [(s, shuffle(lines)) for s, lines in written]
            counts.append(tally(mixed, names))
            if title.startswith("page shuffle"):
                found = Counter(pair for _, lines in mixed for line in lines for pair in zip(line, line[1:]))
                expected_pairs.update(found)
                if number < 20:
                    fake.append(found)
        results[title] = counts
    for scope, scope_title in (("book", "whole book"), ("B", "lázně")):
        print(f"\n  {scope_title}: written | for every shuffle: mean (p of the written count or more) | count needed for p < 0.05 with first and last glyph kept")
        for target in TARGETS:
            cells = [f"{' '.join(target):<16} {observed[target, scope]:3d}"]
            for title, counts in results.items():
                values = sorted(c[target, scope] for c in counts)
                cells.append(f"{statistics.fmean(values):5.1f} (p {sum(v >= observed[target, scope] for v in values) / rounds:.3f})")
            cells.append(f"{values[int(0.95 * rounds)] + 1}")
            print("    " + " | ".join(cells))
    print("    columns: " + " | ".join(results))

    real = Counter(pair for _, lines in written for line in lines for pair in zip(line, line[1:]))

    def surplus(pair: tuple[Word, Word], count: int) -> float:
        return count / max(expected_pairs[pair] / rounds, 0.5)

    for least in (5, 8):
        frequent = sorted(((surplus(pair, count), count, expected_pairs[pair] / rounds, pair) for pair, count in real.items() if count >= least), reverse=True)
        shuffled = [[surplus(pair, count) for pair, count in found.items() if count >= least] for found in fake]
        print(f"\n  all pairs of the book written {least} times or more: {len(frequent)} (seam-kept shuffles {statistics.fmean(map(len, shuffled)):.0f}); with twice the seam-kept expectation or more: {sum(1 for f in frequent if f[0] >= 2)} (shuffles {statistics.fmean(sum(1 for x in found if x >= 2) for found in shuffled):.1f}); with 1.5 times: {sum(1 for f in frequent if f[0] >= 1.5)} (shuffles {statistics.fmean(sum(1 for x in found if x >= 1.5) for found in shuffled):.1f})")
        print("    highest: " + ", ".join(f"{names[a]} {names[b]} {count}x/{expected:.1f}" for _, count, expected, (a, b) in frequent[:12]))
        for target in TARGETS:
            rank = [i for i, f in enumerate(frequent) if (names[f[3][0]], names[f[3][1]]) == target]
            if rank:
                print(f"    {' '.join(target)}: written / expected {frequent[rank[0]][0]:.2f}, rank {rank[0] + 1} of {len(frequent)}")

    print(f"\n  scale: first {SIZE} words, pairs written 8x or more, and how many of them stand twice as often as the seam-kept shuffle gives")
    for hand in "123":
        lines = [[line.words for line in book.text[page.name]] for page in book.pages.values() if page.hand == hand and book.text[page.name]]
        print(f"    Voynich hand {hand}: " + collocations(lines, rng))
    groups = {}
    for path in sorted(Path("period").glob("*.txt")):
        groups.setdefault(path.stem.split("_")[0], []).append(path.stem)
    rows = []
    for group in sorted(groups)[::6]:
        words = next((w for w in map(read_text, groups[group]) if len(w) >= SIZE), None)
        if words:
            words = [tuple(w) for w in words[:SIZE]]
            rows.append((group, collocations([[words[i : i + 9] for i in range(start, min(start + 150, len(words)), 9)] for start in range(0, len(words), 150)], rng, numbers=True)))
    print(f"    {len(rows)} language groups (pairs 8x or more / of them twice the expectation): " + ", ".join(f"{g} {v[0]}/{v[1]}" for g, v in rows))


def deal(lines: list[list[Word]], rng: random.Random) -> list[list[Word]]:
    pool = [w for line in lines for w in line]
    rng.shuffle(pool)
    out = []
    cut = 0
    for line in lines:
        out.append(pool[cut : cut + len(line)])
        cut += len(line)
    return out


def collocations(pages: list[list[list[Word]]], rng: random.Random, numbers: bool = False):
    kept = []
    count = 0
    for page in pages:
        if count >= SIZE:
            break
        kept.append(page)
        count += sum(map(len, page))
    real = Counter(pair for page in kept for line in page for pair in zip(line, line[1:]))
    expected = Counter()
    rounds = 15
    for _ in range(rounds):
        expected.update(pair for page in seam_shuffle(kept, rng) for line in page for pair in zip(line, line[1:]))
    frequent = [pair for pair, c in real.items() if c >= 8]
    strong = sum(1 for pair in frequent if real[pair] / max(expected[pair] / rounds, 0.5) >= 2)
    if numbers:
        return len(frequent), strong, strong / len(frequent) if frequent else 0.0
    return f"{len(frequent)} pairs 8x or more, {strong} of them twice the expectation ({strong / len(frequent) if frequent else 0:.0%})"


def kinds(book: Book, rng: random.Random) -> None:
    uses = []
    skipped = 0
    for label in book.labels:
        for w in label.words:
            if len(w) >= 3:
                if label.kind in COARSE:
                    uses.append((w, COARSE[label.kind], label.section, label.page))
                else:
                    skipped += 1
    by_word = defaultdict(list)
    for i, use in enumerate(uses):
        by_word[use[0]].append(i)
    repeated = {w: members for w, members in by_word.items() if len(members) > 1}
    print(f"  {len(uses)} label words of 3+ glyphs with a known kind of thing ({skipped} at unspecified labels L0/Lx left out); kinds: " + ", ".join(f"{k} {c}" for k, c in Counter(u[1] for u in uses).most_common()))
    print(f"  words used as a label more than once: {len(repeated)}, uses {sum(map(len, repeated.values()))}")
    scopes = {
        "all pairs of uses of one word": lambda a, b: True,
        "pairs inside one section": lambda a, b: uses[a][2] == uses[b][2],
        "pairs inside lázně": lambda a, b: uses[a][2] == uses[b][2] == "B",
        "pairs inside farmacie": lambda a, b: uses[a][2] == uses[b][2] == "P",
        "pairs inside astronomie and kosmologie": lambda a, b: uses[a][2] in "AC" and uses[b][2] in "AC",
        "pairs across sections": lambda a, b: uses[a][2] != uses[b][2],
    }
    deals = {"everywhere": lambda u: 0, "inside the section": lambda u: u[2], "inside the page": lambda u: u[3]}
    for title, scope in scopes.items():
        chosen = [(a, b) for members in repeated.values() for a, b in combinations(members, 2) if scope(a, b)]
        if len(chosen) < 5:
            print(f"\n  {title}: {len(chosen)} pairs, too few")
            continue
        given = [u[1] for u in uses]
        observed = statistics.fmean(given[a] == given[b] for a, b in chosen)
        whole = sum(1 for members in repeated.values() if len({given[i] for i in members}) == 1)
        print(f"\n  {title}: {len(chosen)} pairs, the same kind of thing in {observed:.1%}" + (f"; words with every use at one kind: {whole} of {len(repeated)}" if title.startswith("all") else ""))
        for deal_title, block in deals.items():
            blocks = defaultdict(list)
            for i, use in enumerate(uses):
                blocks[block(use)].append(i)
            null = []
            for _ in range(PERMUTATIONS):
                dealt = list(given)
                for members in blocks.values():
                    values = [given[i] for i in members]
                    rng.shuffle(values)
                    for i, v in zip(members, values):
                        dealt[i] = v
                null.append(dealt)
            shares = sorted(statistics.fmean(d[a] == d[b] for a, b in chosen) for d in null)
            limit = shares[int(0.95 * len(shares))]
            powers = []
            for share in (0.25, 0.5):
                hits = 0
                for dealt in null[:300]:
                    planted = list(dealt)
                    for members in repeated.values():
                        if rng.random() < share:
                            for i in members:
                                planted[i] = planted[members[0]]
                    hits += statistics.fmean(planted[a] == planted[b] for a, b in chosen) > limit
                powers.append(f"{share:.0%} of words -> found {hits / 300:.0%}")
            print(f"    kinds dealt {deal_title:<19} {statistics.fmean(shares):.1%} (p {sum(s >= observed for s in shares) / len(shares):.3f}); planted (a share of repeated words made faithful to one kind): " + "; ".join(powers))
    both = sorted((name(w), Counter(uses[i][1] for i in members)) for w, members in repeated.items() if len({uses[i][1] for i in members}) > 1)
    print(f"\n  words standing at two or more kinds of thing: {len(both)}, e.g. " + "; ".join(f"{w} ({', '.join(f'{k} {c}' for k, c in found.items())})" for w, found in sorted(both, key=lambda b: -sum(b[1].values()))[:12]))


def beside(book: Book, rng: random.Random) -> None:
    """
    A figure spans about a third of the text lines (f82v: lines 18-29 of 34). Chance that every own-page line
    of a label word falls into a window of that size, and that a line falls into the two lines nearest a drawing.
    """
    print("  labels of lázně whose word (3+ glyphs) stands in the text of the own page; chance that all its lines fall beside the figure (window of 12/34 of the lines) and that one falls into two given lines")
    totals = defaultdict(lambda: [0, 0.0, 0.0])
    for label in book.labels:
        if label.section != "B":
            continue
        lines = book.text[label.page]
        for w in label.words:
            found = sum(w in line.words for line in lines)
            if len(w) < 3 or not found:
                continue
            window = round(len(lines) * 12 / 34)
            inside = math.comb(window, found) / math.comb(len(lines), found)
            edge = 1 - math.comb(len(lines) - 2, found) / math.comb(len(lines), found)
            for scope in ("all lázně", "f84r f80r f82v f82r" if label.page in ("f84r", "f80r", "f82v", "f82r") else "", label.page if label.page == "f82v" else ""):
                if scope:
                    totals[scope][0] += 1
                    totals[scope][1] += inside
                    totals[scope][2] += edge
            if label.page == "f82v":
                print(f"    f82v {name(w):<10} on {found} of {len(lines)} lines: all beside the figure {inside:.3f}, one in two given lines {edge:.3f}")
    for scope, (count, inside, edge) in totals.items():
        print(f"    {scope}: {count} such labels; expected with all lines beside the figure {inside:.2f}; expected with a line in two given lines {edge:.2f}")


if __name__ == "__main__":
    main()
