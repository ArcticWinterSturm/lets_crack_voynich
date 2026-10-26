"""
Texts that must fail, written in the frame of the plant (I205: the negatives of the sieve passed against the
plants' own texts while they failed against the manuscript): the same plain text on the same lines, the same seam
start and the same local scribal errors as the plant, only the mechanism differs. And the nulls: a text with
something taken out by shuffling, measured by the same code.

Negatives (machine -> what it keeps)
    base           plant W itself (substitution + seam start + errors): the frame without the family's mechanism
    substitution   letter -> one unit, no seam start (sieve_pool's Substitution)
    garbled        letter -> a fixed random string of 1 or 2 units over o l d (sieve_pool's Garbled): no identity
    blind          letter -> o (sieve_pool's Blind): the number of letters only
    noise          (letter, place in the line) -> a fixed random string of 1 to 3 of the book's units (sieve_pool's
                   Noise): a polyalphabetic table with no wheel
    book words     no plain text: the book's words drawn by the last unit of the word before (the seam row)
    bigram words   no plain text: words from the unit bigram of the book, start and end marked
Nulls (null_text)
    words          the words dealt anew across the whole text, line lengths kept
    words in line  the words shuffled inside every line
    words in page  the words dealt anew inside every page
    units          the units of every line shuffled and cut again into the same word lengths
    units in text  the units of the whole text dealt anew and cut into the same word lengths
    pages          the lines dealt anew among the pages (each line keeps its words; page and paragraph move with it)
"""

from __future__ import annotations

import random
import dataclasses
from collections.abc import Callable

from box.control.plant import Book
from box.control.text import Units
from box.control.plant import Place
from box.control.plant import Plant
from box.control.plant import START
from box.control.plant import write
from box.control.plant import scribe
from box.control.text import Written
from box.control.plant import PlantSpec

GARBLE = ("o", "l", "d")
NULL_KINDS = ("words", "words in line", "words in page", "units", "units in text", "pages")

Negative = Callable[[Plant, Book, PlantSpec, random.Random], Written]


def negative(name: str, plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    """
    The negative machine `name` written in the frame of the plant.

    Raises:
        ValueError: An unknown negative.
    """
    if name not in NEGATIVES:
        raise ValueError(f"unknown negative {name!r}: one of {', '.join(NEGATIVES)}")
    return NEGATIVES[name](plant, book, spec, rng)


def base(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    return plant.base


def substitution(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    return write(plant.plain, plant.layout, plant.cipher.substitute, plant.cipher, book, dataclasses.replace(spec, phi=0.0), rng, "substitution")


def garbled(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    table = {c: tuple(rng.choice(GARBLE) for _ in range(rng.choice((1, 2)))) for c in plant.cipher.letters}
    return write(plant.plain, plant.layout, lambda word, place: tuple(u for c in word for u in table[c]), plant.cipher, book, spec, rng, "garbled")


def blind(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    return write(plant.plain, plant.layout, lambda word, place: ("o",) * len(word), plant.cipher, book, spec, rng, "blind")


def noise(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    table: dict[tuple[str, int], Units] = {}

    def encode(word: tuple[str, ...], place: Place) -> Units:
        out: list[str] = []
        for k, c in enumerate(word):
            key = (c, place.index * 16 + k)
            if key not in table:
                table[key] = tuple(rng.choice(book.units) for _ in range(rng.choice((1, 2, 2, 3))))
            out += table[key]
        return tuple(out)

    return write(plant.plain, plant.layout, encode, plant.cipher, book, spec, rng, "noise")


def book_words(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    lines = []
    for slot in plant.layout:
        previous, line = START, []
        for _ in range(slot.length):
            word = scribe((), book.draw_after(previous, rng), book, spec, rng)
            line.append(word)
            previous = word[-1]
        lines.append(line)
    return plant.base.with_words("book words", lines)


def bigram_words(plant: Plant, book: Book, spec: PlantSpec, rng: random.Random) -> Written:
    lines = []
    for slot in plant.layout:
        lines.append([scribe((), bigram_word(book, rng), book, spec, rng) for _ in range(slot.length)])
    return plant.base.with_words("bigram words", lines)


def bigram_word(book: Book, rng: random.Random) -> Units:
    while True:
        word, unit = [], START
        while True:
            options, weights = book.follow[unit]
            unit = rng.choices(options, weights)[0]
            if unit == ">":
                break

            word.append(unit)
        if word:
            return tuple(word)


NEGATIVES: dict[str, Negative] = {
    "base": base,
    "substitution": substitution,
    "garbled": garbled,
    "blind": blind,
    "noise": noise,
    "book words": book_words,
    "bigram words": bigram_words,
}
STANDARD_NEGATIVES = ("garbled", "blind", "noise", "book words")


def null_text(text: Written, kind: str, rng: random.Random) -> Written:
    """
    The text with something shuffled out (see the module), the same lines, pages and paragraphs unless the kind moves them.

    Raises:
        ValueError: An unknown kind.
    """
    if kind == "words":
        return cut_into(text, [w for line in text.lines for w in line], rng, f"{text.name}, words shuffled")
    if kind == "words in line":
        return text.with_words(f"{text.name}, words shuffled in the line", [rng.sample(line, len(line)) for line in text.lines])
    if kind == "words in page":
        return dealt_in_pages(text, rng)
    if kind == "units":
        return text.with_words(f"{text.name}, units shuffled in the line", [recut(line, [u for w in line for u in w], rng) for line in text.lines])
    if kind == "units in text":
        pool = [u for line in text.lines for w in line for u in w]
        rng.shuffle(pool)
        lines, at = [], 0
        for line in text.lines:
            out = []
            for w in line:
                out.append(tuple(pool[at : at + len(w)]))
                at += len(w)
            lines.append(out)
        return text.with_words(f"{text.name}, units dealt across the text", lines)
    if kind == "pages":
        order = rng.sample(range(len(text.lines)), len(text.lines))
        return text.with_words(f"{text.name}, lines dealt among the pages", [text.lines[i] for i in order])
    raise ValueError(f"unknown null {kind!r}: one of {', '.join(NULL_KINDS)}")


def cut_into(text: Written, pool: list[Units], rng: random.Random, name: str) -> Written:
    rng.shuffle(pool)
    lines, at = [], 0
    for line in text.lines:
        lines.append(pool[at : at + len(line)])
        at += len(line)
    return text.with_words(name, lines)


def dealt_in_pages(text: Written, rng: random.Random) -> Written:
    places: dict[str, list[tuple[int, int]]] = {}
    for i, (line, page) in enumerate(zip(text.lines, text.pages)):
        places.setdefault(page, []).extend((i, j) for j in range(len(line)))
    lines = [list(line) for line in text.lines]
    for spots in places.values():
        for (i, j), (a, b) in zip(spots, rng.sample(spots, len(spots))):
            lines[i][j] = text.lines[a][b]
    return text.with_words(f"{text.name}, words dealt in the page", lines)


def recut(line: list[Units], units: list[str], rng: random.Random) -> list[Units]:
    rng.shuffle(units)
    out, at = [], 0
    for w in line:
        out.append(tuple(units[at : at + len(w)]))
        at += len(w)
    return out
