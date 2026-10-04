"""
Are the labels names of things written with a key that depends on the page? (RemoteFox, 4 Oct 2026)

The reading under test: the same thing has another label on every page and the same label stands for another
thing on every page, so there is a rule f(label, page A, page B) that turns the label of a thing on page A into
its label on page B. The rival readings: labels are general words; labels carry nothing and are only words in
the fashion of their page (then there is no rule). Five measures, each with a null and with planted keys.

ALIGNED      The zodiac as the natural experiment: every page has 15 or 30 labelled figures in rings. If every
             page carries the same list of things in the same order under another key, the label at place k of
             page A and at place k of page B are one thing. For seven features of a label (beginning, head of
             the core, ending, length, first glyph, last glyph, tall glyph) the mutual information (bits,
             plug-in) between the feature at the same place of two pages, averaged over the pairs of pages of
             the same size; once with the start of the rings as transcribed, once with the best turn and
             direction of the whole sequence for every pair. Null: the labels shuffled inside their ring (the
             fashion of the page and of the ring is kept, the place is lost); the best turn of the manuscript
             is compared with the best turn of the shuffled pages.
SUBSTITUTED  Is the difference between two pages one substitution? A word is cut into a slot and the rest
             (slots: beginning, core, ending, the first tall glyph). For two pages every pair of label words
             with the same rest gives a pair of slot values; counted are the pairs with the same value
             (identical words), the pairs explained by the best single substitution of the slot between the
             two pages (assignment, each value to one value) and the gain of that substitution over "every
             value is itself", as a share of the pairs. Null: the slot values dealt again among the label words
             of their page by swaps that keep the words of a page different (the rests and the fashion of the
             page are kept). A free substitution covers a permutation as well as a step along any ring of
             values. The slot core has no planted key (a key over cores needs a table of hundreds of cores for
             every page); its row only describes.
RENAMED      The measure of group_keys.py (H17) for labels: the label pages of a section are cut in two at the
             median of the main axis of their shares of endings, and the endings of one half are matched with
             the endings of the other by their profile over the company (beginning and first glyph of the
             core). Null: the labels dealt anew into two sets; planted: the commonest endings of one half
             turned by a step.
PAIRS        The same plant drawn in the pharma section and in the herbal: the pairs of the literature
             (plants/label_test.py) and the pairs judged from the pictures alone (plants/rating/labels.tsv).
             Rank of the herbal page of the plant among all herbal pages by the nearest word to the label
             (0 nearest, 0.5 no relation), with the parts of the word a key by page could change left free.
             Null: the page replaced by a herbal page taken at random. Planted: the label with another ending
             written into the herbal page of a share of the pairs.
SHARED       The same word as a label on two pages: what do the two pages have in common? Every property of
             a pair of pages (same section, hand, quire, sheet; likeness of the endings, of the commonest
             words, of the first glyphs of the lines and of the letters before the lines of their text) is
             averaged over the pairs of pages with the number of shared label words as weight. Null: the label
             words dealt among all label places, and among the places of their section.
CARRIED      How strongly do the labels carry the fashion of their page? Shares of the values of a slot among
             the labels and in the other text of the page, both centred inside the section; the correlation
             over pages and values, against the text of the pages dealt among the pages of the section, and
             the same with the text of the other pages of the sheet. Control: instead of the labels as many
             words taken out of the text of the page and compared with the rest of that text, which is what
             a key or a fashion that treats every word of the page alike would give.

Planted keys (every measure that is to exclude something is shown on them): a fixed list of 30 things written
on every zodiac page with a key by page over the 8 commonest endings, in two forms: a permutation of the
endings drawn for every page, and a step of every page along one secret ring of the endings. A share of the
labels follows the list, the rest are labels of the page taken at random. In ALIGNED the beginning and the core
come from a random label of the page, so only the ending carries the thing, and the start is lost (the whole
sequence turned and mirrored on every page, or every ring on its own). In SUBSTITUTED the beginning and core
of the thing are kept. The opposite control: labels dealt from the fashion of the page (beginning, core and
ending each from a random label of the page).

Text: labels as transcribed, nothing merged (k and t, ch and sh are kept apart; a key may sit there). A label
of several words is one string in ALIGNED and its words of three and more glyphs elsewhere; a label with an
unreadable glyph keeps its place in the ring and is left out of the counts.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/label_key.py > label_key_run.txt
"""

from __future__ import annotations

import re
import math
import numpy
import random
import functools
import statistics
from pathlib import Path
from lines import GLYPHS
from corpus import tokens
from q_marker import LOCUS
from label_pages import Page
from label_pages import read
from word_parts import parts
from word_parts import split
from q_marker import tokenize
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import PAGE_HEADER
from collections import defaultdict
from plants.label_test import PAIRS
from burst_structure import edit_distance
from scipy.optimize import linear_sum_assignment

TALL = ("k", "t", "p", "f", "ckh", "cth", "cph", "cfh")
KEYS = ("permutation of endings", "step along a ring of endings")
WHEEL = 8
THINGS = 30
SHUFFLES = 200
DEALS = 100
FOLLOW = (1.0, 0.7, 0.5)
LEAST_WORDS = 5
LEAST_ENDING = 6
LEAST_TEXT = 30
TRIALS = 40
DRAWS = 30
SAMPLES = 4000
GROUPS = {"zodiac": "Z", "pharma": "P", "baths": "B", "astronomy and cosmology": "AC", "all pages with labels": "ZPBACHT"}

Word = tuple[str, ...]
Text = dict[str, list[list["Word | None"]]]


def main() -> None:
    rng = random.Random(4)
    pages = read()
    zodiac = zodiac_rings()
    words = label_words(pages)
    print(f"{len(words)} pages with label words, {sum(map(len, words.values()))} label words of three and more glyphs; zodiac: {len(zodiac)} pages, rings " + ", ".join(f"{name} {'+'.join(str(len(r)) for r in rings)}" for name, rings in zodiac.items()))
    aligned(zodiac, rng)
    substituted(zodiac, words, pages, rng)
    renamed(words, pages, rng)
    plant_pairs(pages, rng)
    shared(words, pages, rng)
    carried(words, pages, rng)


def zodiac_rings() -> Text:
    out: Text = {}
    section, page = None, ""
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            section, page = dict(PAGE_VAR.findall(header.group(2))).get("I"), header.group(1)
            continue

        locus = LOCUS.match(raw)
        if not locus or section != "Z" or locus.group(4) + locus.group(5) != "Lz":
            continue

        written = tokenize(re.sub(r"<![^>]*>", "", locus.group(6)))
        readable = written and not any("?" in w for w in written)
        rings = out.setdefault(page, [])
        if locus.group(3) == "@" or not rings:
            rings.append([])
        rings[-1].append(tuple(g for w in written for g in GLYPHS.findall(w)) if readable else None)
    return out


def label_words(pages: dict[str, Page]) -> dict[str, list[tuple[str, Word]]]:
    """
    For every page the words of its labels (three glyphs and more) with the kind of the label.
    """
    out = {}
    for page in pages.values():
        found = [(line.kind, word) for line in page.lines if line.kind.startswith("L") for word in line.words if len(word) >= 3]
        if found:
            out[page.name] = found
    return out


def aligned(zodiac: Text, rng: random.Random) -> None:
    print("\n\nALIGNED: bits a feature of the label at a place of one zodiac page says about the feature at the same place of another page")
    print(f"  mean over the pairs of pages of the same size; in brackets the labels shuffled inside their ring ({SHUFFLES} times, mean ± sd), then z")
    texts = {"manuscript": zodiac, "control: labels dealt from the fashion of the page": dealt(zodiac, rng)}
    for key in KEYS:
        for start in ("lost", "rings"):
            for follow in FOLLOW:
                texts[f"planted: {key}, {follow:.0%} of the labels follow, start {'of the page' if start == 'lost' else 'of every ring'} lost"] = planted(zodiac, key, follow, start, False, rng)

    mixer = numpy.random.default_rng(4)
    for title, text in texts.items():
        sizes = [sum(map(len, rings)) for rings in text.values()]
        pairs = [(i, j) for i in range(len(sizes)) for j in range(i + 1, len(sizes)) if (sizes[i] >= 25) == (sizes[j] >= 25)]
        print(f"\n  {title} ({len(pairs)} pairs of pages, {sum(min(sizes[i], sizes[j]) for i, j in pairs)} places)")
        for name, feature in FEATURES.items():
            codes, cuts = coded(text, feature)
            real = dependence(codes, pairs)
            null = numpy.array([dependence([mixed(page, cut, mixer) for page, cut in zip(codes, cuts)], pairs) for _ in range(SHUFFLES)])
            cells = []
            for k, label in enumerate(("start as transcribed", "best turn")):
                mean, spread = null[:, k].mean(), max(null[:, k].std(), 1e-9)
                cells.append(f"{label} {real[k]:.3f} ({mean:.3f} ± {spread:.3f}) z {(real[k] - mean) / spread:+5.1f}")
            print(f"    {name:<18}" + "    ".join(cells))


def dealt(text: Text, rng: random.Random) -> Text:
    out = {}
    for name, rings in text.items():
        own = [split(label) for ring in rings for label in ring if label]
        out[name] = [[rng.choice(own)[0] + rng.choice(own)[1] + rng.choice(own)[2] for _ in ring] for ring in rings]
    return out


def planted(text: Text, key: str, follow: float, start: str, kept: bool, rng: random.Random) -> Text:
    """
    The same list of things on every page under a key by page over the commonest endings. With kept the
    beginning and core of the thing are written as they are, otherwise they come from a random label of the page.
    """
    pool = [label for rings in text.values() for ring in rings for label in ring if label]
    things = [split(rng.choice(pool)) for _ in range(THINGS)]
    wheel = [e for e, _ in Counter(split(label)[2] for label in pool).most_common(WHEEL)]
    rng.shuffle(wheel)
    out = {}
    for name, rings in text.items():
        own = [label for ring in rings for label in ring if label]
        table = page_key(key, wheel, rng)
        written = []
        for ring, places in zip(rings, places_of(rings, start, rng)):
            written.append([])
            for place in places:
                if rng.random() >= follow:
                    written[-1].append(rng.choice(own))
                    continue

                beginning, core, ending = things[place % THINGS]
                if not kept:
                    beginning, core, _ = split(rng.choice(own))
                written[-1].append(beginning + core + table.get(ending, ending))
        out[name] = written
    return out


def page_key(key: str, wheel: list[Word], rng: random.Random) -> dict[Word, Word]:
    if key == KEYS[0]:
        return dict(zip(wheel, rng.sample(wheel, len(wheel))))

    step = rng.randrange(len(wheel))
    return {e: wheel[(k + step) % len(wheel)] for k, e in enumerate(wheel)}


def places_of(rings: list[list], start: str, rng: random.Random) -> list[list[int]]:
    """
    Which thing of the list stands at every place: in order, the whole page turned, or every ring turned.
    """
    order = list(range(sum(map(len, rings))))
    if start == "lost":
        order = turned(order, rng)
    out, at = [], 0
    for ring in rings:
        places = order[at : at + len(ring)]
        out.append(turned(places, rng) if start == "rings" else places)
        at += len(ring)
    return out


def turned(order: list[int], rng: random.Random) -> list[int]:
    at = rng.randrange(len(order))
    order = order[at:] + order[:at]
    return order[::-1] if rng.random() < 0.5 else order


def coded(text: Text, feature) -> tuple[list[numpy.ndarray], list[list[int]]]:
    """
    Every page as a row of numbers of the feature (-1 for an unreadable label) and the sizes of its rings.
    """
    numbers: dict[str, int] = {}
    codes = [numpy.array([numbers.setdefault(feature(label), len(numbers)) if label else -1 for ring in rings for label in ring]) for rings in text.values()]
    return codes, [[len(ring) for ring in rings] for rings in text.values()]


def mixed(page: numpy.ndarray, cut: list[int], mixer: numpy.random.Generator) -> numpy.ndarray:
    out, at = [], 0
    for size in cut:
        out.append(mixer.permutation(page[at : at + size]))
        at += size
    return numpy.concatenate(out)


def dependence(codes: list[numpy.ndarray], pairs: list[tuple[int, int]]) -> tuple[float, float]:
    found = [information(codes[i], codes[j]) for i, j in pairs]
    return statistics.fmean(f[0] for f in found), statistics.fmean(f[1] for f in found)


def information(first: numpy.ndarray, second: numpy.ndarray) -> tuple[float, float]:
    """
    Mutual information of the two rows place by place: as they stand, and the largest over all turns and both
    directions of the second row.
    """
    n = min(len(first), len(second))
    other = second[:n][turns(n)]
    mine = numpy.broadcast_to(first[:n], other.shape)
    seen = (mine >= 0) & (other >= 0)
    size = int(max(first.max(), second.max())) + 1
    cells = (numpy.arange(len(other))[:, None] * size + mine) * size + other
    table = numpy.bincount(cells[seen], minlength=len(other) * size * size).reshape(len(other), size, size)
    share = table / table.sum(axis=(1, 2), keepdims=True)
    product = share.sum(axis=2, keepdims=True) * share.sum(axis=1, keepdims=True)
    with numpy.errstate(divide="ignore", invalid="ignore"):
        bits = numpy.where(share > 0, share * numpy.log2(share / product), 0.0).sum(axis=(1, 2))
    return float(bits[0]), float(bits.max())


@functools.lru_cache(maxsize=None)
def turns(n: int) -> numpy.ndarray:
    places = numpy.arange(n)
    return numpy.array([(direction * places + shift) % n for direction in (1, -1) for shift in range(n)])


def substituted(zodiac: Text, words: dict[str, list[tuple[str, Word]]], pages: dict[str, Page], rng: random.Random) -> None:
    print("\n\nSUBSTITUTED: pairs of label words of two pages with the same rest and another or the same value of the slot")
    print("  pairs = with the same rest; identical = the same value; explained = by the best single substitution between the two pages;")
    print(f"  gain = (explained - identical) / pairs; in brackets the gain with the slot values dealt again inside every page ({DEALS} times, mean ± sd), then z")
    texts = {}
    for title, sections in GROUPS.items():
        texts[title] = {name: {word for _, word in found} for name, found in words.items() if pages[name].section in sections and len(found) >= LEAST_WORDS}
    texts["control: zodiac labels dealt from the fashion of the page"] = flat(dealt(zodiac, rng))
    for key in KEYS:
        for follow in (1.0, 0.5, 0.25):
            texts[f"planted on the zodiac: {key}, {follow:.0%} of the labels follow"] = flat(planted(zodiac, key, follow, "known", True, rng))

    for title, text in texts.items():
        print(f"\n  {title} ({len(text)} pages, {len(text) * (len(text) - 1) // 2} pairs of pages, {sum(map(len, text.values()))} different label words)")
        for slot in SLOTS:
            cut = [[found for found in (slot_of(word, slot) for word in sorted(group)) if found] for group in text.values()]
            matched, identical, explained = substitution(cut)
            null = []
            for _ in range(DEALS):
                pairs, same, best = substitution([redealt(page, rng) for page in cut])
                null.append((same, (best - same) / max(pairs, 1)))
            gain = (explained - identical) / max(matched, 1)
            gains = [n[1] for n in null]
            spread = max(statistics.pstdev(gains), 1e-9)
            print(f"    {slot:<11} pairs {matched:>5}  identical {identical:>4} (dealt {statistics.fmean(n[0] for n in null):6.1f})  explained {explained:>5}  gain {gain:.3f} ({statistics.fmean(gains):.3f} ± {spread:.3f}) z {(gain - statistics.fmean(gains)) / spread:+5.1f}")
    alone = [sum(n == 1 for n in Counter(split(word)[1] for _, word in found).values()) / len(found) for found in words.values() if len(found) >= 10]
    print(f"\n  cores standing once among the labels of their page (pages with 10 and more label words): mean share {statistics.fmean(alone):.0%}, least {min(alone):.0%}")


def flat(text: Text) -> dict[str, set[Word]]:
    return {name: {label for ring in rings for label in ring if label} for name, rings in text.items()}


def slot_of(word: Word, slot: str) -> tuple[str, tuple] | None:
    """
    The value of the slot in the word and the rest of the word; None when the word has no such slot.
    """
    if slot == "tall glyph":
        at = next((k for k, glyph in enumerate(word) if glyph in TALL), None)
        return None if at is None else (word[at], word[:at] + ("#",) + word[at + 1 :])

    cut = parts(word)
    k = SLOTS.index(slot)
    return cut[k], cut[:k] + cut[k + 1 :]


def redealt(page: list[tuple[str, tuple]], rng: random.Random) -> list[tuple[str, tuple]]:
    """
    The slot values dealt again among the words of the page by swaps that never make two words the same.
    """
    page = list(page)
    present = set(page)
    for _ in range(5 * len(page)):
        i, j = rng.randrange(len(page)), rng.randrange(len(page))
        (value, rest), (other, second) = page[i], page[j]
        if value == other or (other, rest) in present or (value, second) in present:
            continue

        present -= {page[i], page[j]}
        page[i], page[j] = (other, rest), (value, second)
        present |= {page[i], page[j]}
    return page


def substitution(cut: list[list[tuple[str, tuple]]]) -> tuple[int, int, int]:
    matched = identical = explained = 0
    indexed = []
    for page in cut:
        index = defaultdict(list)
        for value, rest in page:
            index[rest].append(value)
        indexed.append(index)

    for i, first in enumerate(cut):
        for second in indexed[i + 1 :]:
            met = Counter((value, other) for value, rest in first for other in second.get(rest, ()))
            if not met:
                continue

            matched += sum(met.values())
            identical += sum(n for (value, other), n in met.items() if value == other)
            explained += best_substitution(met)
    return matched, identical, explained


def best_substitution(met: Counter) -> int:
    rows = sorted({value for value, _ in met})
    columns = sorted({other for _, other in met})
    if len(rows) == len(met) and len(columns) == len(met):
        return sum(met.values())

    table = numpy.array([[met[row, column] for column in columns] for row in rows])
    chosen = linear_sum_assignment(table, maximize=True)
    return int(table[chosen].sum())


def renamed(words: dict[str, list[tuple[str, Word]]], pages: dict[str, Page], rng: random.Random) -> None:
    print("\n\nRENAMED: endings of the labels matched between the two halves of a section by their company (as group_keys.py does for the text)")
    print(f"  endings standing {LEAST_ENDING} times and more in both halves; moved = matched with another ending; gain over 'every ending is itself';")
    print(f"  null = the labels dealt anew into two sets ({DEALS} times); planted = the commonest endings of the second half turned by a step")
    for title, sections in list(GROUPS.items())[:4]:
        names = [name for name, found in words.items() if pages[name].section in sections and len(found) >= LEAST_WORDS]
        side = fashion_side({name: [word for _, word in words[name]] for name in names})
        halves = [[word for name in names if side[name] == k for _, word in words[name]] for k in (0, 1)]
        gain, moved, symbols = matching(halves[0], halves[1])
        wheel = [e for e, _ in Counter(split(word)[2] for word in halves[1]).most_common(WHEEL)]
        step = dict(zip(wheel, wheel[1:] + wheel[:1]))
        turn = [split(word)[0] + split(word)[1] + step.get(split(word)[2], split(word)[2]) for word in halves[1]]
        planted_gain, planted_moved, _ = matching(halves[0], turn)
        both, null = halves[0] + halves[1], []
        for _ in range(DEALS):
            rng.shuffle(both)
            null.append(matching(both[: len(halves[0])], both[len(halves[0]) :]))
        gains = [n[0] for n in null]
        spread = max(statistics.pstdev(gains), 0.002)
        print(f"\n  {title}: {len(halves[0])} and {len(halves[1])} label words ({sum(v == 0 for v in side.values())} and {sum(v == 1 for v in side.values())} pages), {symbols} endings matched")
        print(f"    manuscript moved {moved}, gain {gain:.3f} (dealt {statistics.fmean(gains):.3f} ± {spread:.3f}, moved {statistics.fmean(n[1] for n in null):.1f}) z {(gain - statistics.fmean(gains)) / spread:+.1f}")
        print(f"    planted    moved {planted_moved}, gain {planted_gain:.3f} z {(planted_gain - statistics.fmean(gains)) / spread:+.1f}")


def fashion_side(groups: dict[str, list[Word]]) -> dict[str, int]:
    """
    The pages cut in two at the median of the first main axis of the shares of endings of their labels.
    """
    endings = sorted({parts(word)[2] for found in groups.values() for word in found})
    shares = numpy.array([[sum(parts(word)[2] == e for word in found) / len(found) for e in endings] for found in groups.values()])
    centred = shares - shares.mean(axis=0)
    place = centred @ numpy.linalg.svd(centred, full_matrices=False)[2][0]
    return {name: int(x > numpy.median(place)) for name, x in zip(groups, place)}


def matching(first: list[Word], second: list[Word]) -> tuple[float, int, int]:
    """
    Endings matched between two sets of words by their profile over the company (beginning and first glyph of
    the core): the gain of the matching, the number of endings matched with another one, the number of endings.
    """
    seen = [Counter((parts(word)[2], (parts(word)[0], head(word))) for word in group) for group in (first, second)]
    totals = [Counter() for _ in seen]
    for total, met in zip(totals, seen):
        for (ending, _), n in met.items():
            total[ending] += n
    symbols = sorted(e for e in totals[0] if totals[0][e] >= LEAST_ENDING and totals[1][e] >= LEAST_ENDING)
    if len(symbols) < 2:
        return 0.0, 0, len(symbols)

    company = sorted({c for met in seen for _, c in met})
    profiles = []
    for met in seen:
        table = numpy.array([[met[e, c] for c in company] for e in symbols], dtype=float)
        profiles.append(table / numpy.maximum(numpy.linalg.norm(table, axis=1, keepdims=True), 1e-9))
    cosine = profiles[0] @ profiles[1].T
    rows, columns = linear_sum_assignment(-cosine)
    return float(cosine[rows, columns].sum() - numpy.trace(cosine)), int(sum(r != c for r, c in zip(rows, columns))), len(symbols)


def plant_pairs(pages: dict[str, Page], rng: random.Random) -> None:
    print("\n\nPAIRS: the same plant in the pharma section and in the herbal; rank of the herbal page of the plant among all herbal pages")
    print("  by the nearest word to the label (0 nearest, 0.5 no relation); p = share of random herbal pages with a mean rank as low")
    herbal = {}
    for page in pages.values():
        text = {word for line in page.lines if line.kind.startswith("P") for word in line.words}
        if page.section == "H" and sum(len(line.words) for line in page.lines if line.kind.startswith("P")) >= 20:
            herbal[page.name] = text
    names = sorted(herbal)

    groups = defaultdict(list)
    for strength, _, _, label, page, _ in PAIRS:
        if page in herbal:
            groups[f"literature, {strength}"].append((label, page))
    for row in Path("plants/rating/labels.tsv").read_text().splitlines()[1:]:
        _, _, page, label, note = row.split("\t")
        if label and page in herbal and not note.startswith("known pair"):
            groups["judged from the pictures"].append((label, page))
    groups["all"] = [pair for found in groups.values() for pair in found]

    tables = {}
    for form in FORMS:
        views = {name: sorted({FORMS[form](word) for word in herbal[name]} - {()}) for name in names}
        for label, _ in groups["all"]:
            tables[form, label] = distances(label, form, views, names)

    ranks = {found: ranked(table) for found, table in tables.items()}
    for title, group in groups.items():
        print(f"\n  {title} ({len(group)} pairs)")
        for form in FORMS:
            own = statistics.fmean(ranks[form, label][names.index(page)] for label, page in group)
            below = sum(statistics.fmean(rng.choice(ranks[form, label]) for label, _ in group) <= own for _ in range(SAMPLES))
            print(f"    {form:<28} mean rank {own:.3f}  p {below / SAMPLES:.4f}")

    group = groups["all"]
    print(f"\n  planted: the label with another ending written into the herbal page of a share of the {len(group)} pairs (form 'ending free'); found = p under 0.05, {TRIALS} trials")
    for share in (1.0, 0.5, 0.25, 0.125):
        found, means = 0, []
        for _ in range(TRIALS):
            chosen = set(rng.sample(range(len(group)), round(share * len(group))))
            own, pools = [], []
            for k, (label, page) in enumerate(group):
                table = list(tables["ending free", label])
                if k in chosen:
                    table[names.index(page)] = 0.0
                pools.append(ranked(table))
                own.append(pools[-1][names.index(page)])
            below = sum(statistics.fmean(rng.choice(pool) for pool in pools) <= statistics.fmean(own) for _ in range(400))
            found += below / 400 < 0.05
            means.append(statistics.fmean(own))
        print(f"    {round(share * len(group)):>2} of {len(group)} pairs real: mean rank {statistics.fmean(means):.3f}, found in {found / TRIALS:.0%} of trials")


def distances(label: str, form: str, views: dict[str, list[Word]], names: list[str]) -> list[float]:
    """
    For every herbal page the distance of its nearest word to the label; a label of several words gets the
    mean over its words.
    """
    shown = [view for view in (FORMS[form](tuple(GLYPHS.findall(word))) for word in label.split()) if view]
    out = []
    for name in names:
        out.append(statistics.fmean(min(edit_distance(view, word) / max(len(view), len(word)) for word in views[name]) for view in shown) if shown else 0.0)
    return out


def ranked(table: list[float]) -> list[float]:
    order = sorted(table)
    return [(order.index(d) + (order.count(d) - 1) / 2) / (len(table) - 1) for d in table]


def shared(words: dict[str, list[tuple[str, Word]]], pages: dict[str, Page], rng: random.Random) -> None:
    print("\n\nSHARED: what the pages with the same label word have in common")
    names = list(words)
    places = [(k, kind, word) for k, name in enumerate(names) for kind, word in words[name]]
    properties = pair_properties(names, pages)
    real = sharing(places)
    types = Counter(word for _, _, word in places)
    several = defaultdict(set)
    for k, _, word in places:
        several[word].add(k)
    text = Counter(word for page in pages.values() for line in page.lines if not line.kind.startswith("L") for word in line.words)
    more = [text[word] for word, found in several.items() if len(found) > 1]
    once = [text[word] for word, found in several.items() if len(found) == 1]
    print(f"  {len(places)} label words on {len(names)} pages, {len(types)} different; on two and more pages {len(more)}; pairs of pages sharing a word {len(real[0])} (weight {sum(real[0].values())}), sharing it at another kind of thing {len(real[1])} (weight {sum(real[1].values())})")
    print(f"  occurrences in the other text: words on two and more pages median {statistics.median(more)}, words on one page median {statistics.median(once)}; never in the text {sum(n == 0 for n in more) / len(more):.0%} and {sum(n == 0 for n in once) / len(once):.0%}")
    print(f"  weighted mean of the property over the sharing pairs; in brackets the label words dealt among the places ({SHUFFLES} times, mean ± sd), then z")

    nulls = {"all places": [], "places of the section": []}
    for title, null in nulls.items():
        for _ in range(SHUFFLES):
            pools = defaultdict(list)
            for k, _, word in places:
                pools[pages[names[k]].section if "section" in title else ""].append(word)
            for pool in pools.values():
                rng.shuffle(pool)
            null.append(sharing([(k, kind, pools[pages[names[k]].section if "section" in title else ""].pop()) for k, kind, _ in places]))

    for which, label in enumerate(("any shared label word", "shared at another kind of thing")):
        print(f"\n  {label}")
        for title, null in nulls.items():
            weights = [sum(n[which].values()) for n in null]
            print(f"    dealt among {title}: weight {statistics.fmean(weights):.1f} ± {statistics.pstdev(weights):.1f} (manuscript {sum(real[which].values())})")
        for name, values in properties.items():
            observed, pairs = weighted(real[which], values)
            if observed is None:
                print(f"    {name:<42} no sharing pair with the property known")
                continue

            cells = []
            for title, null in nulls.items():
                dealt_means = [weighted(n[which], values)[0] for n in null]
                dealt_means = [m for m in dealt_means if m is not None]
                spread = max(statistics.pstdev(dealt_means), 1e-9)
                cells.append(f"{title} {statistics.fmean(dealt_means):.3f} ± {spread:.3f} z {(observed - statistics.fmean(dealt_means)) / spread:+5.1f}")
            print(f"    {name:<42} {observed:.3f} ({pairs:>3} pairs)   " + "   ".join(cells))


def sharing(places: list[tuple[int, str, Word]]) -> tuple[Counter, Counter]:
    """
    For every pair of pages the number of label words on both, and of those standing at other kinds of things.
    """
    found = defaultdict(lambda: defaultdict(set))
    for page, kind, word in places:
        found[word][page].add(kind)
    every, other = Counter(), Counter()
    for kinds in found.values():
        on = sorted(kinds)
        for i, first in enumerate(on):
            for second in on[i + 1 :]:
                every[first, second] += 1
                other[first, second] += not kinds[first] & kinds[second]
    return every, +other


def weighted(weights: Counter, values: dict[tuple[int, int], float]) -> tuple[float | None, int]:
    known = [(n, values[pair]) for pair, n in weights.items() if pair in values]
    if not known:
        return None, 0

    return sum(n * v for n, v in known) / sum(n for n, _ in known), len(known)


def pair_properties(names: list[str], pages: dict[str, Page]) -> dict[str, dict[tuple[int, int], float]]:
    text = {name: [word for line in pages[name].lines if not line.kind.startswith("L") for word in line.words] for name in names}
    firsts = {name: Counter(line.words[0][0] for line in pages[name].lines if line.kind.startswith("P") and line.words) for name in names}
    letters = {name: Counter() for name in names}
    for token in tokens():
        if token.page in letters and token.letter != "-":
            letters[token.page][token.letter] += 1
    endings = {name: Counter(parts(word)[2] for word in text[name]) for name in names}
    common = {name: {word for word, _ in Counter(text[name]).most_common(20)} for name in names}

    out = defaultdict(dict)
    for i, first in enumerate(names):
        for j in range(i + 1, len(names)):
            second = names[j]
            a, b = pages[first], pages[second]
            out["same section"][i, j] = float(a.section == b.section)
            out["same hand"][i, j] = float(a.hand == b.hand)
            out["same quire"][i, j] = float(a.sheet[0] == b.sheet[0])
            out["same sheet"][i, j] = float(a.sheet == b.sheet)
            if min(len(text[first]), len(text[second])) >= LEAST_TEXT:
                out["endings of the text (cosine)"][i, j] = cosine(endings[first], endings[second])
                out["20 commonest words of the text (Jaccard)"][i, j] = len(common[first] & common[second]) / len(common[first] | common[second])
            if min(sum(firsts[first].values()), sum(firsts[second].values())) >= 5:
                out["first glyphs of the lines (cosine)"][i, j] = cosine(firsts[first], firsts[second])
            if min(sum(letters[first].values()), sum(letters[second].values())) >= 5:
                out["letters before the lines (cosine)"][i, j] = cosine(letters[first], letters[second])
    return out


def cosine(first: Counter, second: Counter) -> float:
    dot = sum(n * second[key] for key, n in first.items())
    return dot / math.sqrt(sum(n * n for n in first.values()) * sum(n * n for n in second.values()))


def carried(words: dict[str, list[tuple[str, Word]]], pages: dict[str, Page], rng: random.Random) -> None:
    print("\n\nCARRIED: correlation of the shares of a slot among the labels of a page with the shares in its other text (both centred in the section)")
    print(f"  pages with {LEAST_WORDS} label words and {LEAST_TEXT} words of other text; in brackets the text dealt among the pages of the section ({SHUFFLES} times), then z;")
    print("  sheet = the same with the text of the other pages of the sheet instead of the page itself;")
    print(f"  drawn from the text = as many words as the page has label words taken out of its text and compared with the rest of the text ({DRAWS} times): what r a label that is a word of its page would give")
    text = {name: [word for line in pages[name].lines if not line.kind.startswith("L") for word in line.words] for name in words}
    for title, sections in GROUPS.items():
        names = [name for name, found in words.items() if pages[name].section in sections and len(found) >= LEAST_WORDS and len(text[name]) >= LEAST_TEXT]
        print(f"\n  {title} ({len(names)} pages, {sum(len(words[name]) for name in names)} label words, {sum(len(text[name]) for name in names)} words of text)")
        for slot, feature in (("beginning", lambda w: parts(w)[0]), ("head of the core", head), ("ending", lambda w: parts(w)[2]), ("tall glyph", tall)):
            values = [v for v, _ in Counter(feature(word) for name in names for word in text[name] + [w for _, w in words[name]]).most_common(12)]
            labels = centred({name: [word for _, word in words[name]] for name in names}, feature, values, pages)
            other = centred({name: text[name] for name in names}, feature, values, pages)
            own = correlation(labels, other, names)
            null = []
            for _ in range(SHUFFLES):
                pools = defaultdict(list)
                for name in names:
                    pools[pages[name].section].append(name)
                again = {}
                for pool in pools.values():
                    again.update(zip(pool, rng.sample(pool, len(pool))))
                null.append(correlation(labels, {name: other[again[name]] for name in names}, names))
            mates = {name: [m for m in names if m != name and pages[m].sheet == pages[name].sheet] for name in names}
            sheet = {name: numpy.mean([other[m] for m in mates[name]], axis=0) for name in names if mates[name]}
            drawn = [drawn_from_text(names, words, text, feature, values, pages, rng) for _ in range(DRAWS)]
            spread = max(statistics.pstdev(null), 1e-9)
            print(f"    {slot:<18} r {own:+.3f} ({statistics.fmean(null):+.3f} ± {spread:.3f}) z {(own - statistics.fmean(null)) / spread:+5.1f}   sheet r {correlation(labels, sheet, list(sheet)):+.3f} ({len(sheet)} pages)   drawn from the text r {statistics.fmean(drawn):+.3f} ± {statistics.pstdev(drawn):.3f}")


def drawn_from_text(names: list[str], words: dict[str, list[tuple[str, Word]]], text: dict[str, list[Word]], feature, values: list[str], pages: dict[str, Page], rng: random.Random) -> float:
    """
    The correlation when the labels of every page are replaced by as many words taken out of its text (at most
    half of it) and compared with the rest of the text.
    """
    sample, rest = {}, {}
    for name in names:
        mixed = rng.sample(text[name], len(text[name]))
        size = min(len(words[name]), len(mixed) // 2)
        sample[name], rest[name] = mixed[:size], mixed[size:]
    return correlation(centred(sample, feature, values, pages), centred(rest, feature, values, pages), names)


def centred(groups: dict[str, list[Word]], feature, values: list[str], pages: dict[str, Page]) -> dict[str, numpy.ndarray]:
    """
    The shares of the values of the feature on every page, less their mean over the pages of the section.
    """
    shares = {name: numpy.array([sum(feature(word) == v for word in found) / len(found) for v in values]) for name, found in groups.items()}
    means = {}
    for section in {pages[name].section for name in groups}:
        means[section] = numpy.mean([shares[name] for name in groups if pages[name].section == section], axis=0)
    return {name: shares[name] - means[pages[name].section] for name in groups}


def correlation(first: dict[str, numpy.ndarray], second: dict[str, numpy.ndarray], names: list[str]) -> float:
    return float(numpy.corrcoef(numpy.concatenate([first[name] for name in names]), numpy.concatenate([second[name] for name in names]))[0, 1])


def head(word: Word) -> str:
    core = split(word)[1]
    return core[0] if core else "-"


def tall(word: Word) -> str:
    return next((glyph for glyph in word if glyph in TALL), "-")


def without_tall(word: Word) -> Word:
    return tuple("#" if glyph in TALL else glyph for glyph in word)


FEATURES = {
    "beginning": lambda word: parts(word)[0],
    "head of the core": head,
    "ending": lambda word: parts(word)[2],
    "length": lambda word: str(min(len(word), 9)),
    "first glyph": lambda word: word[0],
    "last glyph": lambda word: word[-1],
    "tall glyph": tall,
}
SLOTS = ("beginning", "core", "ending", "tall glyph")
FORMS = {
    "as written": lambda word: word,
    "ending free": lambda word: split(word)[0] + split(word)[1],
    "beginning free": lambda word: split(word)[1] + split(word)[2],
    "beginning and ending free": lambda word: split(word)[1],
    "tall glyph free": without_tall,
}


if __name__ == "__main__":
    main()
