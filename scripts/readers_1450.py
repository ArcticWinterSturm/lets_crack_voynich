"""
Six readers of the year 1450 over the bath pages: do they agree, and do their predictions hold? (RemoteFox, 5 Oct 2026)

Six subagents were each given a trade and a region of 1450 (bath-keeper, physician, apothecary, astrologer,
alchemist, midwife), twenty bath pages (f75r to f84v) under random names with the folio number covered, and
nothing from the project (readers_1450/zadani.txt). Each wrote down what is drawn in countable terms, what the
book is, the order of the pages and three things that would have to hold of the writing
(readers_1450/<reader>.json; readers_1450/key.json says which page is which).

agreement    The number of figures on every page by reader, and the colour of the water they give.
order        How many neighbours in a reader's order are neighbours in the binding. The readers put the order
             together from the strip of the facing page visible at the edge of every scan and from paint showing
             through, as they say themselves; it is not a reading of the drawings.
water        Four readers predicted a word that stands on every page with green water (list 07, 10, 11, 13, 14,
             15, 20) and is at least three times rarer on the pages with blue water only (03, 08, 18, 19).
             Counted on the text of paragraphs of the cleaned corpus; the control is the same pages split 7 to 4
             at random, SPLITS times. The sheets of the pages are printed, because a sheet has its own fashion.
labels       The predictions about the labels: those of list 10 are all different; at least two return among
             the labels of list 14; more than half of the labels begin with the same glyph.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/readers_1450.py > readers_1450_run.txt
"""

from __future__ import annotations

import json
import random
import corpus
import statistics
from pathlib import Path
from collections import Counter
from pages import voynich_pages

READINGS = Path("readers_1450")
LAYERS = ("noise", "letters", "merged")
GREEN = (7, 10, 11, 13, 14, 15, 20)
BLUE = (3, 8, 18, 19)
TIMES_RARER = 3
SPLITS = 2000


def main() -> None:
    key = json.loads((READINGS / "key.json").read_text())
    readers = {file.stem: json.loads(file.read_text()) for file in sorted(READINGS.glob("*.json")) if file.stem != "key"}
    pages = sorted(key, key=lambda page: (int(page[1:-1]), page[-1]))
    sheets = {page.name: f"{page.quire}.{page.sheet}" for page in voynich_pages()}
    text, labels = read_pages(set(key))

    print_agreement(readers, key, pages, sheets)
    print_order(readers, [key[page] for page in pages])
    print_water(key, sheets, text)
    print_labels(key, labels, text)


def read_pages(wanted: set[str]) -> tuple[dict[str, Counter], dict[str, list[str]]]:
    text = {page: Counter() for page in wanted}
    labels: dict[str, list[str]] = {page: [] for page in wanted}
    for token in corpus.tokens():
        if token.page not in wanted:
            continue

        words = ["".join(word) for word in corpus.words_of(token, LAYERS)]
        if token.kind == "P":
            text[token.page].update(words)
        elif token.kind == "L":
            labels[token.page] += words
    return text, labels


def print_agreement(readers: dict[str, dict], key: dict[str, str], pages: list[str], sheets: dict[str, str]) -> None:
    print("agreement: the number of figures by reader, and the colour of the water")
    print(f"  {'page':<7}{'list':<6}{'sheet':<7}" + "".join(f"{name[:10]:>12}" for name in readers) + "   colour")
    within_one = 0
    for page in pages:
        rows = [next(row for row in data["listy"] if row["list"] == key[page]) for data in readers.values()]
        figures = [row["postav"] for row in rows]
        within_one += max(figures) - min(figures) <= 1
        colours = Counter(row["barva_vody"] for row in rows)
        print(f"  {page:<7}{key[page][-2:]:<6}{sheets[page]:<7}" + "".join(f"{n:>12}" for n in figures) + "   " + ", ".join(f"{c} {n}" for c, n in colours.most_common()))
    print(f"  pages where all six agree within one figure: {within_one} of {len(pages)}")


def print_order(readers: dict[str, dict], bound: list[str]) -> None:
    print("\norder: neighbours in the reader's order that are neighbours in the binding (of 19)")
    for name, data in readers.items():
        order = data["poradi"]
        print(f"  {name:<14}{sum(1 for a, b in zip(order, order[1:]) if abs(bound.index(a) - bound.index(b)) == 1):>3}")


def print_water(key: dict[str, str], sheets: dict[str, str], text: dict[str, Counter]) -> None:
    back = {code: page for page, code in key.items()}
    green = [back[f"list_{n:02d}"] for n in GREEN]
    blue = [back[f"list_{n:02d}"] for n in BLUE]
    print("\nwater: a word on every page of one colour and at least three times rarer on the other")
    print("  green: " + ", ".join(f"{page} ({sheets[page]})" for page in green))
    print("  blue:  " + ", ".join(f"{page} ({sheets[page]})" for page in blue))
    rng = random.Random(1450)
    for label, inside, outside in (("green", green, blue), ("blue", blue, green)):
        real = marking_words(text, inside, outside)
        mixed = []
        for _ in range(SPLITS):
            shuffled = rng.sample(green + blue, len(green) + len(blue))
            mixed.append(len(marking_words(text, shuffled[: len(inside)], shuffled[len(inside) :])))
        print(f"  {label}: " + (", ".join(f"{word} {a:.1f} against {b:.1f} per 1000" for word, a, b in real) or "none"))
        print(f"    random split: mean {statistics.fmean(mixed):.2f} words, at least {len(real)} in {sum(n >= len(real) for n in mixed) / SPLITS:.1%} of the splits")


def marking_words(text: dict[str, Counter], inside: list[str], outside: list[str]) -> list[tuple[str, float, float]]:
    size_in = sum(sum(text[page].values()) for page in inside)
    size_out = sum(sum(text[page].values()) for page in outside)
    found = []
    for word in set.intersection(*(set(text[page]) for page in inside)):
        rate_in = 1000 * sum(text[page][word] for page in inside) / size_in
        rate_out = 1000 * sum(text[page][word] for page in outside) / size_out
        if rate_in >= TIMES_RARER * rate_out:
            found.append((word, rate_in, rate_out))
    return sorted(found, key=lambda row: -row[1])


def print_labels(key: dict[str, str], labels: dict[str, list[str]], text: dict[str, Counter]) -> None:
    back = {code: page for page, code in key.items()}
    ten, fourteen = back["list_10"], back["list_14"]
    print("\nlabels")
    repeated = {word: n for word, n in Counter(labels[ten]).items() if n > 1}
    print(f"  list 10 ({ten}): {len(labels[ten])} label words, repeated inside the page: {repeated}")
    print(f"  shared by list 10 and list 14 ({fourteen}): {sorted(set(labels[ten]) & set(labels[fourteen]))}")
    print(f"  labels of list 10 found in the text of the same page: {sum(1 for word in labels[ten] if text[ten][word])} of {len(labels[ten])}")
    firsts = Counter(word[0] for words in labels.values() for word in words)
    print(f"  first glyph of the {sum(firsts.values())} label words of the twenty pages: " + ", ".join(f"{glyph} {n}" for glyph, n in firsts.most_common(5)))
    on_pages = Counter(word for words in labels.values() for word in set(words))
    print("  label words on two or more of the pages: " + ", ".join(f"{word} {n}" for word, n in on_pages.most_common() if n > 1))


if __name__ == "__main__":
    main()
