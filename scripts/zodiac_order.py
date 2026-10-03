"""
Are the zodiac labels a count (degrees or days 1 to 30)? (anchor 3 of docs/reserse/anchors.md; RemoteFox, 2 Oct 2026)

Every zodiac page has 15 or 30 labelled figures in rings; the transliteration gives the rings from the outer
one in and every label with its place on the circle. If the labels were a numbered series, then
- a label would not stand twice on one page,
- the pages would share their labels,
- neighbours on the ring would resemble each other more than labels of the page taken at random,
- the label at the same place of two pages would be alike,
- the place in the series would say something about the beginning and the end of the label,
- "ok" and "ot" as tens would come in blocks.
Every measure is compared with the same labels shuffled inside their page (the duplicates with the labels dealt
again over all pages) and shown on four controls written into the very same rings: Roman numerals and Latin
number words, once with the count starting where the transliteration starts every ring and once with a random
start and direction on every page, each with a fifth of the labels replaced by another number.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/zodiac_order.py
"""

from __future__ import annotations

import re
import math
import random
import statistics
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from collections import Counter
from q_marker import PAGE_HEADER
from burst_structure import edit_distance

SHUFFLES = 1000
LATIN = "unus duo tres quattuor quinque sex septem octo novem decem undecim duodecim tredecim quattuordecim quindecim sedecim septendecim duodeviginti undeviginti viginti vigintiunus vigintiduo vigintitres vigintiquattuor vigintiquinque vigintisex vigintiseptem duodetriginta undetriginta triginta".split()
ROMAN = "i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx xxi xxii xxiii xxiv xxv xxvi xxvii xxviii xxix xxx".split()

Label = tuple[str, ...]
Page = list[list[Label]]


def main() -> None:
    pages = read()
    print(f"  {len(pages)} zodiac pages, {sum(len(r) for p in pages.values() for r in p)} labels; rings per page: " + ", ".join(f"{name} {'+'.join(str(len(r)) for r in p)}" for name, p in pages.items()))
    texts = {"Voynich labels": list(pages.values())}
    rng = random.Random(4)
    for name, series in (("Roman numerals", ROMAN), ("Latin number words", LATIN)):
        texts[f"{name}, count starts with the ring"] = [numbered(p, series, rng, False) for p in pages.values()]
        texts[f"{name}, random start and direction"] = [numbered(p, series, rng, True) for p in pages.values()]
    measures = {
        "labels standing twice on their page": (twice, deal),
        "share of label types found on 2+ pages": (shared, None),
        "likeness of neighbours on the ring": (neighbours, shuffle),
        "likeness at the same place of two pages": (same_place, shuffle),
        "the same, best shift and direction": (best_shift, shuffle),
        "place says about the first two glyphs (bits)": (lambda t: place_information(t, lambda w: w[:2]), shuffle),
        "place says about the last two glyphs (bits)": (lambda t: place_information(t, lambda w: w[-2:]), shuffle),
        "switches between the two commonest beginnings": (switches, shuffle),
    }
    for title, text in texts.items():
        print(f"\n  {title}")
        for name, (measure, null) in measures.items():
            value = measure(text)
            if null is None:
                print(f"     {name:<48}{value:8.3f}")
                continue
            mixed = [measure(null(text, random.Random(seed))) for seed in range(SHUFFLES if measure is not best_shift else 100)]
            mean, sd = statistics.mean(mixed), statistics.pstdev(mixed) or 1e-9
            print(f"     {name:<48}{value:8.3f}   shuffled {mean:7.3f} ± {sd:.3f}   {(value - mean) / sd:+6.1f} sd")


def numbered(page: Page, series: list[str], rng: random.Random, lost: bool) -> Page:
    total = sum(len(r) for r in page)
    order = list(range(total))
    if lost:
        start = rng.randrange(total)
        order = order[start:] + order[:start]
        if rng.random() < 0.5:
            order.reverse()
    words = [series[i % len(series)] if rng.random() > 0.2 else rng.choice(series) for i in order]
    out, at = [], 0
    for ring in page:
        out.append([tuple(w) for w in words[at : at + len(ring)]])
        at += len(ring)
    return out


def flat(page: Page) -> list[Label]:
    return [label for ring in page for label in ring]


def likeness(a: Label, b: Label) -> float:
    return 1 - edit_distance(a, b) / max(len(a), len(b))


def twice(text: list[Page]) -> float:
    return float(sum(n - 1 for page in text for n in Counter(flat(page)).values() if n > 1))


def shared(text: list[Page]) -> float:
    pages_of = Counter(label for page in text for label in set(flat(page)))
    return sum(n > 1 for n in pages_of.values()) / len(pages_of)


def neighbours(text: list[Page]) -> float:
    values = [likeness(a, b) for page in text for ring in page for a, b in zip(ring, ring[1:])]
    return statistics.mean(values)


def same_place(text: list[Page]) -> float:
    rows = [flat(page) for page in text]
    values = [likeness(a[k], b[k]) for i, a in enumerate(rows) for b in rows[i + 1 :] for k in range(min(len(a), len(b)))]
    return statistics.mean(values)


def best_shift(text: list[Page]) -> float:
    rows = [flat(page) for page in text]
    values = []
    for i, a in enumerate(rows):
        for b in rows[i + 1 :]:
            if len(a) < 25 or len(b) < 25:
                continue
            n = min(len(a), len(b))
            best = 0.0
            for other in (b[:n], b[:n][::-1]):
                for shift in range(n):
                    best = max(best, statistics.mean(likeness(a[k], other[(k + shift) % n]) for k in range(n)))
            values.append(best)
    return statistics.mean(values)


def place_information(text: list[Page], part) -> float:
    pairs = [(min(4, 5 * k // len(row)), part(label)) for row in (flat(page) for page in text) for k, label in enumerate(row)]
    joint = Counter(pairs)
    places = Counter(p for p, _ in pairs)
    parts = Counter(v for _, v in pairs)
    total = len(pairs)
    return sum(n / total * math.log2(n * total / (places[p] * parts[v])) for (p, v), n in joint.items())


def switches(text: list[Page]) -> float:
    heads = Counter(label[:2] for page in text for label in flat(page))
    first, second = (h for h, _ in heads.most_common(2))
    count = 0
    for page in text:
        marks = [label[:2] for label in flat(page) if label[:2] in (first, second)]
        count += sum(a != b for a, b in zip(marks, marks[1:]))
    return float(count)


def shuffle(text: list[Page], rng: random.Random) -> list[Page]:
    out = []
    for page in text:
        labels = flat(page)
        rng.shuffle(labels)
        rings, at = [], 0
        for ring in page:
            rings.append(labels[at : at + len(ring)])
            at += len(ring)
        out.append(rings)
    return out


def deal(text: list[Page], rng: random.Random) -> list[Page]:
    labels = [label for page in text for label in flat(page)]
    rng.shuffle(labels)
    out, at = [], 0
    for page in text:
        rings = []
        for ring in page:
            rings.append(labels[at : at + len(ring)])
            at += len(ring)
        out.append(rings)
    return out


def read() -> dict[str, Page]:
    pages: dict[str, Page] = {}
    section = None
    page = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            section = dict(PAGE_VAR.findall(header.group(2))).get("I")
            page = header.group(1)
            continue
        locus = LOCUS.match(raw)
        if not locus or section != "Z" or locus.group(4) + locus.group(5) != "Lz":
            continue
        words = [w for w in tokenize(re.sub(r"<![^>]*>", "", locus.group(6))) if w and "?" not in w]
        if not words:
            continue
        label = tuple(g for w in words for g in GLYPHS.findall(w))
        rings = pages.setdefault(page, [])
        if locus.group(3) == "@" or not rings:
            rings.append([])
        rings[-1].append(label)
    return pages


if __name__ == "__main__":
    main()
